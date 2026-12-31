import csv,json,re,collections
R='/home/claude/insulin-blast-annotation'
o=json.load(open('o.json'))
rows=[r for r in csv.DictReader(open(R+'/results/KBVXTTHE014-Descriptions.csv',encoding='utf-8-sig')) if r['Scientific Name']]
rows=[{k.strip():v for k,v in r.items() if k} for r in rows]
def acc(r): return re.findall(r'[A-Z0-9]+\.\d+',r['Accession'])[-1]
def fam(d):
    if 'growth factor 2' in d: return 'IGF-II'
    if 'growth factor 1' in d: return 'IGF-I'
    if 'growth factor' in d: return 'IGF (unclassified)'
    if 'isoform 2' in d: return 'Insulin isoform 2'
    if 'Insulin-like' in d: return 'Insulin-like protein'
    return 'Insulin'
def reg(a,k):
    i,al,n=o[a]['r'][k]; return f'{i}/{n}' if al else 'not aligned'
full=[]
for n,r in enumerate(rows,1):
    a=acc(r)
    full.append({'rank':n,'accession':a,'organism':r['Scientific Name'],'family':fam(r['Description']),'bit_score':r['Max Score'],'e_value':r['E value'],'query_cover':r['Query Cover'],'identity_pct':r['Per. ident'],'subject_length':r['Acc. Len'],'signal_identical':reg(a,'signal'),'B_identical':reg(a,'B'),'C_identical':reg(a,'C'),'A_identical':reg(a,'A'),'also_merged_under_this_hit':'; '.join(o[a]['org'][1:])})
def write(p,rs):
    with open(p,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rs[0])); w.writeheader(); w.writerows(rs)
write(R+'/results/all_hits_annotated.csv',full)
notes={'P01308.1':('Query itself; gorilla entry is merged into this record','Self-hit (positive control)'),
'Q8HXV2.1':('1 difference, in the signal peptide','Ortholog, high'),
'P30410.1':('2 differences, both in the signal peptide','Ortholog, high'),
'P30406.1':('B and A chains identical','Ortholog, high'),
'P30407.1':('B and A chains identical','Ortholog, high'),
'P01321.1':('A chain identical; most changes outside the A and B chains','Ortholog, high'),
'P01323.1':('Rat Ins2 (one of two rat insulin genes)','Ortholog with lineage duplication, high'),
'P01326.1':('Mouse Ins2','Ortholog with lineage duplication, high'),
'P01325.1':('Mouse Ins1','Ortholog with lineage duplication, high'),
'P01315.2':('A chain identical, one B chain difference','Ortholog, high'),
'P67970.1':('B and A chains far better conserved than C peptide','Ortholog, high'),
'O73727.1':('Signal peptide not aligned; C peptide very divergent','Probable ortholog, supported by six cysteines'),
'F8WCM5.1':('Matches only the first 62 residues (INS-IGF2 readthrough)','Alternative product of the INS locus, not an ortholog'),
'P33712.2':('Low identity with gaps; six cysteines kept','Paralog (IGF-I), not insulin'),
'P01344.1':('Low identity with gaps; six cysteines kept','Paralog (IGF-II), not insulin')}
by={x['accession']:x for x in full}
best=[{**{k:by[a][k] for k in ['rank','accession','organism','family','bit_score','e_value','query_cover','identity_pct','B_identical','C_identical','A_identical']},'observation':v[0],'annotation_and_confidence':v[1]} for a,v in notes.items()]
best.sort(key=lambda x:x['rank'])
write(R+'/annotation_table.csv',best)
c=collections.Counter(x['family'] for x in full); print(dict(c))
igf=[x for x in full if x['family'].startswith('IGF')]; print('first IGF',igf[0]['rank'],igf[0]['e_value'],min(float(x['identity_pct']) for x in igf),max(float(x['identity_pct']) for x in igf))
print('six cys',sum(o[x['accession']]['cys']==6 for x in full),[ (x['organism'],o[x['accession']]['cys']) for x in full if o[x['accession']]['cys']<6])
table='| Rank | Accession | Organism | Family | E value | Cover | Identity | B | C | A | Annotation |\n|---|---|---|---|---|---|---|---|---|---|---|\n'+''.join(f"| {x['rank']} | {x['accession']} | *{x['organism']}* | {x['family']} | {x['e_value']} | {x['query_cover']} | {x['identity_pct']}% | {x['B_identical']} | {x['C_identical']} | {x['A_identical']} | {x['annotation_and_confidence']} |\n" for x in best)
open('table.md','w').write(table)
