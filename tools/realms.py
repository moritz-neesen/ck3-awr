# AWR tool. Run from a folder that contains "mnt/game" (vanilla) and the mod path used below. Order: parse1066.py (writes h1066.json), then realms.py or gen_diwan.py.
import re,json,glob
D=json.load(open('h1066.json'));T=D['titles'];C=D['chars']
R='mnt/game/common/religion/'
rite2faith={};faith2rel={}
s=open(R+'rite_types/00_rite_types.txt',encoding='utf-8-sig').read()
for f in glob.glob(R+'rite_types/*.txt'):
    s=open(f,encoding='utf-8-sig').read()
    for m in re.finditer(r'^(\w+) = \{(.*?)^\}',s,re.M|re.S):
        fm=re.search(r'^\tfaith = (\w+)',m.group(2),re.M)
        if fm: rite2faith[m.group(1)]=fm.group(1)
s=open(R+'faith_types/00_faith_types.txt',encoding='utf-8-sig').read()
for m in re.finditer(r'^(\w+) = \{(.*?)^\}',s,re.M|re.S):
    rm=re.search(r'religion = (\w+)',m.group(2))
    if rm: faith2rel[m.group(1)]=rm.group(1)
def faith(c):
    ch=C.get(c,{})
    if 'rite' in ch: return ch['rite'],rite2faith.get(ch['rite'],'?')
    f=ch.get('faith') or ch.get('religion')
    return f,f
tier={'b':0,'c':1,'d':2,'k':3,'e':4,'h':5}
held={}
for t,st in T.items():
    h=st.get('holder')
    if h and h!='0' and t[0] in 'cdke': held.setdefault(h,[]).append(t)
def prim(h):
    ts=sorted(held[h],key=lambda t:-tier[t[0]]); return ts[0]
def liege(h):
    p=prim(h); l=T[p].get('liege')
    if not l or l=='0': return None
    lh=T.get(l,{}).get('holder')
    return lh if lh and lh!='0' and lh!=h else None
out=[]
for h in held:
    if liege(h): continue
    r,f=faith(h)
    rel=faith2rel.get(f,'?')
    if rel!='islam_religion': continue
    p=prim(h)
    # count counties in realm
    def sub(x,seen):
        n=0
        for y in held:
            if y not in seen and liege(y)==x:
                seen.add(y); n+=sum(1 for t in held[y] if t[0]=='c')+sub(y,seen)
        return n
    nc=sum(1 for t in held[h] if t[0]=='c')+sub(h,{h})
    gov=T[p].get('government','-')
    out.append((tier[p[0]],nc,h,C.get(h,{}).get('name'),C.get(h,{}).get('dynasty'),p,r,f,C.get(h,{}).get('culture'),gov,sorted([t for t in held[h] if t[0] in 'ke'])))
for o in sorted(out,reverse=True):
    if o[0]>=2: print(o)
print('---')
for o in sorted(out,reverse=True):
    if o[0]<3: continue
    h=o[2]
    govs={T[t].get('government','-') for t in held[h]}
    vass=[y for y in held if liege(y)==h]
    vg={}
    for y in vass:
        p=prim(y); g=T[p].get('government','-'); vg[(p[0],g)]=vg.get((p[0],g),0)+1
    print(o[3],o[5],'own govs',govs,'vassals',len(vass),vg)
