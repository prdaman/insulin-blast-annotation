import re,csv,json
d='/mnt/user-data/attachments/a6088ef0-a66c-5490-be38-6fd72e2b2746/'
t=open(d+'4ba4f164-KBVXTTHE014-Alignment.txt').read().replace('\r','')
blocks=re.split(r'\n(?=>)',t[t.index('\n>')+1:])
reg={'signal':(1,24),'B':(25,54),'C':(57,87),'A':(90,110)}
out={}
pend=''
for b in blocks:
    b=pend+b
    if '\nRange ' not in b: pend=b+'\n'; continue
    pend=''
    ids=re.findall(r'Sequence ID: (\S+)',b)
    names=re.findall(r'^>.*?\[([^\]]+)\]\s*$',b,re.M)
    hsp=b.split('\nRange ')
    q={}
    h=hsp[1]
    lines=h.split('\n')
    for i,l in enumerate(lines):
        if l.startswith('Query '):
            _,s,seq,e=l.split(); sb=lines[i+2].split()[2]; pos=int(s)
            for a,c in zip(seq,sb):
                if a!='-': q[pos]=(a,c); pos+=1
    r={k:(sum(1 for p in range(x,y+1) if p in q and q[p][0]==q[p][1]),sum(1 for p in range(x,y+1) if p in q and q[p][1]!='-'),y-x+1) for k,(x,y) in reg.items()}
    cys=sum(1 for p in (31,43,95,96,100,109) if p in q and q[p][1]=='C')
    out[ids[0]]=dict(ids=ids,org=names,r=r,cys=cys,nhsp=len(hsp)-1,stats=re.findall(r'Identities:(\S+)',h)[0],gaps=re.findall(r'Gaps:(\S+)',h)[0])
json.dump(out,open('o.json','w'))
print(len(out))
for k in "P01308.1 Q8HXV2.1 P30410.1 P30406.1 P30407.1 P01323.1 P01322.1 P01326.1 P01325.1 P01321.1 P01311.2 P01315.2 P67970.1 O73727.1 F8WCM5.1 P01344.1 P33712.2 P83770.1".split():
    print(k,out[k])
