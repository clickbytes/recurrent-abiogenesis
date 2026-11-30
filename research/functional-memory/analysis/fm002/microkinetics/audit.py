"""Audit a published formose input; no MD or full microkinetic rerun.

Data: DOI 10.1021/jacsau.5c01359; MillenniumDream/Microkinetics,
commit ef7a0950aadda73119715dacf45cad3d8aeada85. Standard library only.
The initial first-passage reduction is a new conditional calculation.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json
import math
import re

ROOT = Path(__file__).resolve().parent
EXPECTED_INPUT = '4e5b4b835a92bcb9c83f22f2327603b9a79623fb'

def parse(text):
    reactions, initial, parameters = [], {}, {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith('//'):
            continue
        if '->' in line:
            match = re.fullmatch(r'(.+?) -> (.+?) \(([0-9.]+), ([0-9.]+)\)', line)
            if not match:
                raise ValueError('Unparsed reaction: '+line)
            lhs, rhs, forward, reverse = match.groups()
            def side(s):
                out = Counter()
                for term in s.split(' + '):
                    m = re.fullmatch(r'(\d+)?([A-Za-z][A-Za-z0-9]*)', term)
                    if not m:
                        raise ValueError(term)
                    out[m.group(2)] += int(m.group(1) or '1')
                return dict(out)
            reactions.append({'id':'R'+str(len(reactions)+1), 'reactants':side(lhs),
                              'products':side(rhs), 'forward_kcal_mol':float(forward),
                              'reverse_kcal_mol':float(reverse)})
        elif '=' in line:
            key, value = line.split('=')
            parameters[key.strip()] = float(value)
        else:
            key,value = line.split()
            initial[key] = float(value)
    return reactions,initial,parameters

def rate(barrier, temperature):
    # Constants and conversion from the inspected Rust source.
    prefactor = 1.3806505e-23 * temperature / 6.62606896e-34
    rt = (8.31451/96485.3)*temperature
    return prefactor * math.exp(-barrier*0.0433641/rt)

def first_c2_flux(reactions, initial, temperature, cc_transition_state_shift=0):
    """Quasi-steady first passage F -> I2 -> I3 -> glycolaldehyde.

    F, OH and water fixed at source initial values; initially negligible C2.
    Reversible I2/I3 transitions are included in the hitting probability.
    Return from glycolaldehyde is excluded because this is FIRST arrival.
    This is neither a sustained net glycolaldehyde flux nor a fit to data.
    """
    a,b,c = reactions[:3]
    f,oh,water = (initial[k] for k in ['IM1','OH','H2O'])
    activation = rate(a['forward_kcal_mol'],temperature)*f*oh
    # Move the R2 transition state relative to BOTH wells by the same amount.
    # This preserves its forward/reverse ratio and reaction free energy.
    capture = rate(b['forward_kcal_mol']+cc_transition_state_shift,temperature)*f
    reset = rate(a['reverse_kcal_mol'],temperature)*water
    back = rate(b['reverse_kcal_mol']+cc_transition_state_shift,temperature)
    finish = rate(c['forward_kcal_mol'],temperature)*water
    # Solve p2=u/(u+v)*(z/(z+w)+w/(z+w)*p2) stably.
    success = 1/(1+(reset/capture)*(1+back/finish))
    return {'temperature_K':temperature, 'R2_transition_state_shift_kcal_mol':cc_transition_state_shift,
            'activation_M_per_s':activation, 'capture_per_s':capture,
            'reset_per_s':reset, 'I3_back_per_s':back, 'finish_per_s':finish,
            'first_C2_arrival_probability_per_activation':success,
            'formal_first_C2_flux_M_per_s':activation*success,
            'scope':'Initial quasi-steady first-passage approximation, with fixed substrate concentrations; model barriers, not measured kinetics.'}

def run():
    path = ROOT/'source/input'
    if not path.is_file():
        raise FileNotFoundError('Required published input missing: '+str(path))
    data = path.read_bytes()
    actual = hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    assert actual == EXPECTED_INPUT, 'Published input snapshot changed'
    reactions,initial,p = parse(data.decode())
    species=set().union(*(set(r['reactants'])|set(r['products']) for r in reactions))
    assert len(reactions)==28 and len(species)==28
    # Carbon assignments follow the named one-carbon feed and stoichiometry.
    carbon={'OH':0,'H2O':0,**{'IM'+str(i):1 for i in [1,2]},
            **{'IM'+str(i):2 for i in [3,4,5]},
            **{'IM'+str(i):3 for i in [6,7,12,13,14,15,16,17]},
            **{'IM'+str(i):4 for i in range(18,27)},
            **{'IM'+str(i):5 for i in [8,9,10,11]}}
    residuals={r['id']:sum(carbon[x]*n for x,n in r['products'].items())-
               sum(carbon[x]*n for x,n in r['reactants'].items()) for r in reactions}
    assert all(v==0 for v in residuals.values())
    broken=dict(reactions[0],products={'IM2':2,'H2O':1})
    assert sum(carbon[x]*n for x,n in broken['products'].items()) != sum(carbon[x]*n for x,n in broken['reactants'].items())
    rows=[first_c2_flux(reactions,initial,t,s) for t in [328.15,338.15] for s in [-2.,0.,2.]]
    return {'date':'2026-11-30','doi':'10.1021/jacsau.5c01359',
            'repository':'https://github.com/MillenniumDream/Microkinetics',
            'commit':'ef7a0950aadda73119715dacf45cad3d8aeada85',
            'tree':'017b36abb72960a5b51bba424eb9a2fc1395ef90',
            'input_git_blob':actual,'input_sha256':hashlib.sha256(data).hexdigest(),
            'source_code_git_blob':'3b1945c71ce7aa8b61861da9096f5e469a82eb27',
            'reaction_count':len(reactions),'directed_channels':2*len(reactions),
            'species_count':len(species),'initial_concentrations_M':initial,
            'parameters':p,'simulated_time_if_all_steps_run_s':p['dt']*p['max_step'],
            'source_input_temperature_C':p['T']-273.15,
            'paper_indexed_methods_temperature_C':65.,
            'carbon_balance_all_28':residuals,
            'initial_carbon_M':sum(carbon[x]*n for x,n in initial.items()),
            'reaction_ledger':reactions,'first_C2_reduction':rows,
            'interpretation':[
                'The archived input is a closed-batch concentration model; upstream code changes all species and contains no food clamp or dilution.',
                'A 0.05 M glycolaldehyde pool (IM4) is supplied initially in this input.',
                'R1-R3 nevertheless encode an explicit initiation route from formaldehyde, hydroxide and water; deleting initial IM4 alone does not delete that route.',
                'Full Rust Euler integration, 10^12 steps, molecular dynamics and quantum-chemical calculations were not rerun.',
                '55 C archived input versus 65 C in indexed main-methods text is a version/parameter distinction to resolve before figure reproduction; main energy-profile figure refers to 55 C.',
                'Barriers are computed and some fast barriers adjusted by authors; the first-passage sensitivity is not experimental uncertainty quantification.',
                'This supplies a concrete candidate kinetic module, not an established self-sustaining network, functional memory or heredity.'
            ]}

if __name__=='__main__':
    out=run()
    (ROOT/'results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:out[k] for k in ['reaction_count','species_count','input_git_blob','source_input_temperature_C','initial_carbon_M','first_C2_reduction']},indent=2))
