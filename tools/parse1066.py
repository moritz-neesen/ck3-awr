# AWR tool. Run from a folder that contains "mnt/game" (vanilla) and the mod path used below. Order: parse1066.py (writes h1066.json), then realms.py or gen_diwan.py.
import re,os,glob,json,sys
G='mnt/game'
def tok(s):
    s=re.sub(r'#[^\n]*','',s)
    return re.findall(r'"[^"]*"|[{}=<>]|[^\s{}=<>"]+',s)
def parse(ts,i=0):
    out=[]
    while i<len(ts):
        t=ts[i]
        if t=='}': return out,i+1
        if i+2<len(ts) and ts[i+1]=='=':
            if ts[i+2]=='{':
                v,i=parse(ts,i+3)
            else:
                v=ts[i+2].strip('"'); i+=3
            out.append((t,v))
        elif t=='{':
            v,i=parse(ts,i+1); out.append(('',v))
        else:
            out.append((t,None)); i+=1
    return out,i
def load(path):
    s=open(path,encoding='utf-8-sig',errors='ignore').read()
    return parse(tok(s))[0]
def dkey(d):
    try: return tuple(int(x) for x in d.split('.'))
    except: return None
START=(1066,9,15)
titles={}
for f in glob.glob(G+'/history/titles/*.txt'):
    for k,v in load(f):
        if not isinstance(v,list): continue
        st=titles.setdefault(k,{})
        ents=[(dkey(dk),dv) for dk,dv in v if isinstance(dv,list) and dkey(dk)]
        ents.sort(key=lambda x:x[0])
        for d,dv in ents:
            if d>START: break
            for a,b in dv:
                if a in('holder','liege','government'): st[a]=b
chars={}
for f in glob.glob(G+'/history/characters/*.txt'):
    for k,v in load(f):
        if not isinstance(v,list): continue
        c={}
        for a,b in v:
            if a in('religion','faith','rite','name','dynasty','culture','dynasty_house'): c[a]=b
        ents=sorted([(dkey(dk),dv) for dk,dv in v if isinstance(dv,list) and dkey(dk)],key=lambda x:x[0])
        for d,dv in ents:
            if d>START: break
            for a,b in dv:
                if a in('religion','faith','rite','culture'): c[a]=b
        chars[k]=c
json.dump({'titles':titles,'chars':chars},open('h1066.json','w'))
print(len(titles),len(chars))
