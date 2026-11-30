"""Independent standard-library audit of Peng et al. (2022) abiotic supplements.

Counts are network topology, not rates, reachable concentrations, or viable SDASs.
Data are read-only. No dependency on the authors' source code for calculations.
"""
from collections import Counter
from pathlib import Path
import json
import re
import zipfile

ROOT = Path(__file__).resolve().parent
FOOD = {'H2','CH4','NO','FeS2','vVIS'}

def field(row, col):
    values = [v for k,v in row.items() if re.sub(r'\d+$','',k) == col]
    assert len(values) <= 1
    return values[0] if values else ''

def rows(name, sheet='Sheet1'):
    return json.loads((ROOT/f'{name}.json').read_text())[sheet]

def side(names, coeffs):
    result = Counter()
    nn,cc=names.split(','), coeffs.split(',')
    assert len(nn) == len(cc)
    for n,c in zip(nn,cc):
        result[n]+=int(c)
    return dict(result)

def parse_table():
    reactions = {}
    for row in rows('s006')[1:]:
        rid=field(row,'C')
        assert rid not in reactions
        reactions[rid]={'reactants':side(field(row,'D'),field(row,'E')),
                        'products':side(field(row,'F'),field(row,'G')),
                        'category':field(row,'B'),'note':field(row,'H')}
    return reactions

def closure(initial, reactions):
    species=set(initial)
    reached=set()
    rounds=0
    while True:
        found={r for r,v in reactions.items() if r not in reached and set(v['reactants']) <= species}
        if not found: return species,reached,rounds
        for r in found: species.update(reactions[r]['products'])
        reached.update(found)
        rounds+=1

def flux_balance(weights, reactions):
    balance=Counter()
    for rid,w in weights.items():
        for s,c in reactions[rid]['products'].items(): balance[s]+=w*c
        for s,c in reactions[rid]['reactants'].items(): balance[s]-=w*c
    return dict(sorted(balance.items()))

def simple_atoms(species):
    # Only an explicitly limited unambiguous chemical-formula subset.
    if species in {'vVIS','vIR','vUV','vX','vGamma'}: return {}
    species=species.removesuffix('keto')
    if not re.fullmatch(r'(?:[A-Z][a-z]?\d*)+',species): return None
    counts=Counter()
    for element,n in re.findall(r'([A-Z][a-z]?)(\d*)',species): counts[element]+=int(n or 1)
    return counts

def mass_residual(reaction):
    residual=Counter()
    for sign,side_ in [(1,'products'),(-1,'reactants')]:
        for s,c in reaction[side_].items():
            a=simple_atoms(s)
            if a is None: return None
            for e,n in a.items():residual[e]+=sign*c*n
    return {e:n for e,n in residual.items() if n}

def diluted_certificate(reactions, food, internal):
    """Rate-independent Jacobian block-column-sum certificate at zero.

    Only valid for mass action, fixed positive food concentrations, and no
    basal source. The variables are all non-food species in the chosen closure.
    """
    channels=[]
    nonlinear=[]
    basal=[]
    for rid,v in sorted(reactions.items()):
        reactants={s:c for s,c in v['reactants'].items() if s in internal}
        products={s:c for s,c in v['products'].items() if s in internal}
        order=sum(reactants.values())
        if order==0:basal.append(rid)
        elif order==1:channels.append({'id':rid,'reactant':next(iter(reactants)), 'products':products})
        else:nonlinear.append(rid)
    adjacency={s:set() for s in internal}
    for channel in channels:adjacency[channel['reactant']].update(channel['products'])
    reach={}
    for s in sorted(internal):
        seen={s};todo=[s]
        while todo:
            for y in adjacency[todo.pop()]:
                if y not in seen: seen.add(y);todo.append(y)
        reach[s]=seen
    components=[];remaining=set(internal)
    while remaining:
        s=min(remaining)
        component={y for y in reach[s] if s in reach[y]}
        components.append(component);remaining-=component
    amplifying=[]
    block_sums=[]
    for component in components:
        per_channel=[]
        for channel in channels:
            if channel['reactant'] in component:
                internal_product_count=sum(n for s,n in channel['products'].items() if s in component)
                increment=internal_product_count-1
                per_channel.append({'id':channel['id'],'column_sum_coefficient':increment})
                if increment>0:amplifying.append({'component':sorted(component), **channel})
        block_sums.append({'species':sorted(component),'column_sum_coefficients':per_channel})
    return {'first_order_channel_count':len(channels),'nonlinear_channel_count':len(nonlinear),
            'basal_channel_ids':basal,'scc_count':len(components),
            'nontrivial_sccs':[sorted(c) for c in components if len(c)>1],
            'amplifying_within_scc_channels':amplifying,
            'certificate_no_positive_linear_growth_without_loss':not amplifying and not basal,
            'certificate_negative_linear_growth_with_positive_loss':not amplifying and not basal,
            'first_order_channels':channels,'block_column_sum_certificates':block_sums}

def controls():
    # Hyperedges require every reactant. A one-reactant projection would fail.
    rr={'r':{'reactants':{'A':1,'B':1},'products':{'C':1}}}
    assert closure({'A'},rr)[0]=={'A'}
    assert closure({'A','B'},rr)[0]=={'A','B','C'}
    # Positive controls must invalidate the no-growth certificate.
    direct={'birth':{'reactants':{'X':1,'F':1},'products':{'X':2}}}
    assert not diluted_certificate(direct, {'F'}, {'X'})['certificate_no_positive_linear_growth_without_loss']
    cycle={'r1':{'reactants':{'X':1,'F':1},'products':{'Y':1}},
           'r2':{'reactants':{'Y':1},'products':{'X':2}}}
    assert not diluted_certificate(cycle, {'F'}, {'X','Y'})['certificate_no_positive_linear_growth_without_loss']
    no_fork={'r1':{'reactants':{'X':1},'products':{'Y':1}},
             'r2':{'reactants':{'Y':1},'products':{'X':1}}}
    assert diluted_certificate(no_fork, set(), {'X','Y'})['certificate_no_positive_linear_growth_without_loss']

def audit():
    controls()
    rxns=parse_table()
    species=set().union(*(set(v['reactants'])|set(v['products']) for v in rxns.values()))
    # Independent matching against the machine-readable table supplied with code.
    # This factual reaction table is extracted verbatim from S027. The
    # accompanying third-party Python programs are not needed for this audit.
    lines=(ROOT/'Abiotic_AdamFormose.txt').read_text().splitlines()
    text_rxns={}
    dummy_rates=[]
    for line in lines:
        if line.startswith('#') or not line:continue
        rid,r,rs,p,ps,k=line.split('\t')
        text_rxns[rid]={'reactants':side(r,rs),'products':side(p,ps)}
        dummy_rates.append(k)
    assert len(rxns)==717 and len(species)==277
    assert {r:{k:v[k] for k in ['reactants','products']} for r,v in rxns.items()}==text_rxns
    zero,zero_rxns,_=closure(FOOD,rxns)
    lower,lower_rxns,_=closure(FOOD|{'OH'},rxns)
    upper,upper_rxns,_=closure(lower|{'C2H4O2'},rxns)
    assert len(zero)==5 and len(zero_rxns)==0
    assert len(lower-zero)==91 and len(lower_rxns)==220
    assert len(upper-lower)==14 and len(upper_rxns-lower_rxns)==35
    published_upper={field(r,'C') for r in rows('s014')[1:]}
    assert upper_rxns-lower_rxns==published_upper
    verified_cliques=[]
    for data,food,target_species,target_rxns in [('s008',FOOD,lower,lower_rxns),('s013',lower,upper,upper_rxns)]:
        selected=[field(r,'B') for r in rows(data)[1:] if field(r,'I')=='Yes']
        for seed in selected:
            ss,rr,_=closure(food|{seed},rxns)
            assert ss==target_species and rr==target_rxns,seed
        verified_cliques.append(selected)
    assert [len(x) for x in verified_cliques]==[12,13]
    # Addition is a conditional sensitivity experiment, not a fitted reaction.
    basal={'reactants':{'H2CO':2},'products':{'C2H4O2':1},'category':'SENSITIVITY','note':'Absent in published network'}
    assert not any(v['reactants']==basal['reactants'] and v['products']==basal['products'] for v in rxns.values())
    expanded=dict(rxns, ADDED_formaldehyde_dimerization=basal)
    new,new_rxns,_=closure(lower,expanded)
    assert new==upper
    assert new_rxns-{'ADDED_formaldehyde_dimerization'}==upper_rxns
    ultraviolet,ultraviolet_rxns,_=closure(FOOD|{'vUV'},rxns)
    water_food,water_base_rxns,_=closure(FOOD|{'H2O'},rxns)
    water_seeded,water_seeded_rxns,_=closure(water_food|{'OH'},rxns)
    water_certificate=diluted_certificate({r:rxns[r] for r in water_seeded_rxns-water_base_rxns},water_food,water_seeded-water_food)
    assert len(water_food)==6 and len(water_base_rxns)==0
    assert water_seeded==lower and water_seeded_rxns==lower_rxns
    assert water_certificate['first_order_channel_count']==45
    assert water_certificate['scc_count']==85
    assert water_certificate['certificate_negative_linear_growth_with_positive_loss']
    # Exact signed integer balances for the 40 published motif witnesses.
    table=rows('s010','TableS5B')
    motif_cols=[re.sub(r'\d+$','',k) for k,v in table[2].items() if v.startswith('AC#')]
    witnesses=[]
    for col in motif_cols:
        weights={field(row,'B'):int(field(row,col)) for row in table[3:] if field(row,col) and int(field(row,col))>0}
        net=flux_balance(weights,rxns)
        involved=set().union(*(set(rxns[r]['reactants'])|set(rxns[r]['products']) for r in weights))
        internal=involved-FOOD
        assert all(net[s]>0 for s in internal),(col,{s:net[s] for s in internal if net[s]<=0})
        assert len(weights)==int(field(table[1],col))
        witnesses.append({'motif':field(table[2],col),'reaction_count':len(weights),'weights':weights,'net':net})
    assert Counter(w['reaction_count'] for w in witnesses)=={10:10,11:30}
    common=set.intersection(*(set(w['weights']) for w in witnesses))
    mass_checks={r:mass_residual(v) for r,v in rxns.items()}
    nonzero={r:v for r,v in mass_checks.items() if v}
    s5a_ids=set(witnesses[0]['weights'])
    s5a_mass={r:mass_checks[r] for r in sorted(s5a_ids)}
    assert all(v=={} for v in s5a_mass.values())
    certificate=diluted_certificate({r:rxns[r] for r in lower_rxns}, FOOD, lower-FOOD)
    assert certificate['first_order_channel_count']==36
    assert certificate['nonlinear_channel_count']==184
    assert certificate['scc_count']==88
    assert certificate['certificate_no_positive_linear_growth_without_loss']
    assert certificate['certificate_negative_linear_growth_with_positive_loss']
    conditions_cols=list(rows('s006')[0].values())
    results={
        'source_date':'2026-11-30','reaction_count':len(rxns),'species_count':len(species),
        's1_columns':conditions_cols,'dummy_rate_values':dict(Counter(dummy_rates)),
        's1_s027_stoichiometric_match':True,
        'network_closures':{'food_only':{'species':len(zero),'reactions':len(zero_rxns)},
            'food_plus_OH':{'species':len(lower),'new_species':len(lower-zero),'reactions':len(lower_rxns)},
            'lower_plus_glycolaldehyde':{'species':len(upper),'new_species':len(upper-lower),'new_reactions':len(upper_rxns-lower_rxns)},
            'food_plus_UV':{'species':len(ultraviolet),'reactions':len(ultraviolet_rxns),'contains_published_tier1':lower<=ultraviolet,'contains_published_tier2':upper<=ultraviolet}},
        'published_supported_seed_lists_with_verified_closures':verified_cliques,
        'all_40_published_motif_flux_vectors_verified':True,
        'minimality_not_recomputed':True,'published_motifs_common_reaction_ids':sorted(common),
        's5a_mass_checks':s5a_mass,
        'tier1_dilute_mass_action_certificate':certificate,
        'water_chemostat_sensitivity':{'baseline_species':sorted(water_food),'baseline_reactions':sorted(water_base_rxns),
              'seeded_total_species':len(water_seeded),'seeded_internal_species':len(water_seeded-water_food),
              'seeded_reactions':len(water_seeded_rxns),'certificate':water_certificate},
        'simple_formula_screen':{'fully_parsed_reactions':sum(v is not None for v in mass_checks.values()),
              'omitted_reactions':sum(v is None for v in mass_checks.values()),'nonzero_atom_residuals':nonzero,
              'warning':'Flags require checking source chemical naming and original reaction; no charge check, isotope/nuclear syntax excluded.'},
        'sensitivity_added_dimerization':{'reaction':basal,'new_species':len(new-lower),'new_reactions_including_added':len(new_rxns-lower_rxns),
              'exactly_recovers_published_tier2_species':new==upper,'tier2_exogenous_seed_requirement_disappears_in_graph':True,
              'physical_rate_not_assumed':'No rate, feasibility, timescale or viable concentration inferred.'},
        'personal_communication_updates':[r for r,v in rxns.items() if v['note']],
        'witnesses':witnesses}
    return results

if __name__=='__main__':
    result=audit()
    (ROOT/'results.json').write_text(json.dumps(result,indent=2))
    summary={k:v for k,v in result.items() if k not in {'witnesses','tier1_dilute_mass_action_certificate','water_chemostat_sensitivity'}}
    summary['tier1_dilute_mass_action_certificate']={k:v for k,v in result['tier1_dilute_mass_action_certificate'].items() if k not in {'first_order_channels','block_column_sum_certificates'}}
    print(json.dumps(summary,indent=2))
