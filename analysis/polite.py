"""Give way to whoever is at the machine while a long calculation runs.

A calculation that starts a worker for every processor at normal priority leaves a desktop
unusable for as long as it runs. On 3 December 2026 one did: fourteen workers on sixteen
processors, in another checkout of this project. Lowering the priority alone was then seen
to put all fourteen on the four slow cores of a machine that has fast and slow ones, and to
leave the fast ones it was allowed standing idle; so each worker is also pinned to a
processor of its own.

    import polite
    with polite.pool(12) as pool:      # at most 12 workers, never more than half the processors
        results = pool.map(work, jobs)

The pool takes the upper half of the logical processors this process may use, one worker to
each, at low priority, and leaves the lower half alone. Nothing a worker computes depends on
any of it: a script whose result changed with the number of workers was wrong before.
Standard library only.

    python analysis/polite.py --self-test    a real pool, and two broken ones that must be caught
"""
import multiprocessing
import os
import sys
import time

BELOW_NORMAL = 0x4000  # the Windows priority classes that count as low here
IDLE = 0x40


def _kernel32():
    import ctypes
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.GetCurrentProcess.restype = ctypes.c_void_p
    k.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
    k.GetPriorityClass.argtypes = [ctypes.c_void_p]
    k.GetPriorityClass.restype = ctypes.c_uint32
    k.SetProcessAffinityMask.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
    k.GetProcessAffinityMask.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_size_t),
                                         ctypes.POINTER(ctypes.c_size_t)]
    return k


def allowed():
    """The logical processors this process may run on, in order."""
    try:
        if os.name == "nt":
            import ctypes
            k = _kernel32()
            mine, machine = ctypes.c_size_t(), ctypes.c_size_t()
            if k.GetProcessAffinityMask(k.GetCurrentProcess(), ctypes.byref(mine), ctypes.byref(machine)) and mine.value:
                return [i for i in range(64) if mine.value >> i & 1]
        elif hasattr(os, "sched_getaffinity"):
            return sorted(os.sched_getaffinity(0))
    except (OSError, AttributeError, ValueError):
        pass
    return list(range(os.cpu_count() or 1))


def processors():
    """The upper half of them, where a calculation runs; the lower half is left to the person."""
    cpus = allowed()
    return cpus[len(cpus) // 2:]


def can_pin():
    return os.name == "nt" or hasattr(os, "sched_setaffinity")


def lower_priority():
    """Put this process below interactive programs; processes it starts inherit that. True if done."""
    try:
        if os.name == "nt":
            k = _kernel32()
            return bool(k.SetPriorityClass(k.GetCurrentProcess(), BELOW_NORMAL))
        if os.getpriority(os.PRIO_PROCESS, 0) < 10:
            os.setpriority(os.PRIO_PROCESS, 0, 10)
        return True
    except (OSError, AttributeError, ValueError):
        return False


def is_low():
    try:
        if os.name == "nt":
            k = _kernel32()
            return k.GetPriorityClass(k.GetCurrentProcess()) in (BELOW_NORMAL, IDLE)
        return os.getpriority(os.PRIO_PROCESS, 0) >= 10
    except (OSError, AttributeError, ValueError):
        return False


def pin(cpus):
    """Restrict this process to the listed logical processors. True if done, False if refused."""
    try:
        if os.name == "nt":
            mask = sum(1 << c for c in set(cpus))
            if not 0 < mask < (1 << 64):
                return False
            k = _kernel32()
            return bool(k.SetProcessAffinityMask(k.GetCurrentProcess(), mask))
        os.sched_setaffinity(0, set(cpus))
        return True
    except (OSError, AttributeError, ValueError):
        return False


def _start(cpus, turn):
    """Run once in each worker: low priority, and one processor of the list, taken in turn."""
    lower_priority()
    with turn.get_lock():
        mine = turn.value
        turn.value += 1
    pin([cpus[mine % len(cpus)]])


def count(limit=None):
    """How many workers a pool gets: one for each processor of the upper half, at most `limit`."""
    n = len(processors())
    return n if limit is None else max(1, min(int(limit), n))


def pool(limit=None, start=_start):
    """A multiprocessing.Pool whose workers run at low priority, each on its own processor."""
    cpus = processors()
    return multiprocessing.Pool(count(limit), start, (cpus, multiprocessing.Value("i", 0)))


# ------------------------------------------------------------------ self-test

def _probe(_):
    time.sleep(0.3)  # long enough for every worker to take a share
    return os.getpid(), allowed(), is_low()


def _does_nothing(cpus, turn):
    pass


def _all_on_the_first(cpus, turn):
    lower_priority()
    pin([cpus[0]])


def _faults(start, want):
    """What is wrong with a pool started by `start`: an empty list for a pool that gives way."""
    cpus = processors()
    with pool(want, start) as p:
        rows = p.map(_probe, range(want * 4), 1)
    seen = dict((pid, (own, low)) for pid, own, low in rows)
    out = []
    if len(seen) != want:
        out.append("%d workers answered, %d were started" % (len(seen), want))
    for pid, (own, low) in sorted(seen.items()):
        if not low:
            out.append("worker %d is not at low priority" % pid)
        if can_pin() and (len(own) != 1 or own[0] not in cpus):
            out.append("worker %d may run on %s, not on one of %s" % (pid, own, cpus))
    taken = [own[0] for own, _ in seen.values() if len(own) == 1]
    if can_pin() and len(set(taken)) != len(taken):
        out.append("two workers share a processor")
    return out


def self_test():
    cpus, want = processors(), count(4)
    print("Self-test: a real pool of %d workers on processors %s of %s, and two broken ones." % (want, cpus, allowed()))
    checks = []
    f = _faults(_start, want)
    checks.append(("a pool gives way: low priority, one processor each" + ("" if can_pin() else " (this platform cannot pin: priority only)"),
                   not f, "; ".join(f)))
    if is_low() and len(allowed()) == 1:
        print("     this process is itself at low priority on one processor: a broken pool cannot be told apart here")
    else:
        f = _faults(_does_nothing, want)
        checks.append(("a pool whose workers do nothing about it is caught", bool(f), "it passed"))
        if can_pin() and want >= 2:
            f = _faults(_all_on_the_first, want)
            checks.append(("a pool with every worker on one processor is caught", bool(f), "it passed"))
    bad = 0
    for name, ok, why in checks:
        print("%-4s %s%s" % ("ok" if ok else "FAIL", name, "" if ok else ": analysis/polite.py: " + why))
        bad += not ok
    return 1 if bad else 0


if __name__ == "__main__":
    multiprocessing.freeze_support()
    if sys.argv[1:] == ["--self-test"]:
        sys.exit(self_test())
    print(__doc__)
    print("Here: %d processors allowed, a pool would take %s." % (len(allowed()), processors()))
