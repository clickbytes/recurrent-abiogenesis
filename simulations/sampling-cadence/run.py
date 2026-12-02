"""Enumerate the unknown onset phase of a recurring, perfectly visible signal."""

import argparse
import json
from pathlib import Path


def hit_counts(period, duration, times):
    if type(period) is not int or period <= 0:
        raise ValueError("period_hours must be a positive integer")
    if type(duration) is not int or not 0 <= duration <= period:
        raise ValueError("visible_hours must be an integer from zero through period_hours")
    if not isinstance(times, list) or not times or any(type(t) is not int or t < 0 for t in times):
        raise ValueError("Each schedule must contain non-negative whole observation hours")
    if times != sorted(set(times)):
        raise ValueError("Observation hours must increase strictly")
    return [sum((hour - onset) % period < duration for hour in times)
            for onset in range(period)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", type=Path, nargs="?", default=Path(__file__).with_name("scenario.json"))
    args = parser.parse_args()
    scenario = json.loads(args.scenario.read_text(encoding="utf-8"))
    period = scenario["period_hours"]
    duration = scenario["visible_hours"]
    print("schedule\tvisits\tphases\tseen at least once\tseen at least twice\ttotal hits across phases")
    for label, times in scenario["schedules_hours"].items():
        counts = hit_counts(period, duration, times)
        print(label, len(times), period, sum(n >= 1 for n in counts),
              sum(n >= 2 for n in counts), sum(counts), sep="\t")


if __name__ == "__main__":
    main()
