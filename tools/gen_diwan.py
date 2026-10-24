# AWR tool. Run from a folder that contains "mnt/game" (vanilla) and the mod path used below. Order: parse1066.py (writes h1066.json), then realms.py or gen_diwan.py.
import re,glob
exec(open('parse1066.py').read().split('titles={}')[0]); exec(open('realms.py').read().split('out=[]')[0])
REALMS=[
 ('3040','Große Seldschuken / Great Seljuks',['1229929','1229930','93319','20698']),
 ('3096','Fatimiden / Fatimids',['20768','3098','20766','3100','20799','41706','34980','20772','20819','20790','20788']),
 ('144133','Ghaznawiden / Ghaznavids',['20690','extra_ghaznavids_6','extra_ghaznavids_12','ghaznavid_vassal_3']),
]
# latest history date per title <= start
lat={}
for f in glob.glob(G+'/history/titles/*.txt'):
    for k,v in load(f):
        if not isinstance(v,list): continue
        for dk,dv in v:
            d=dkey(dk)
            if d and d<=START and isinstance(dv,list): lat[k]=max(lat.get(k,(0,)),d)
out=['# Alle Wege führen nach Rom – Diwan (iqta_government) zum Spielstart 1066.9.15 über die Titelgeschichte.',
     '# Erzeugt aus der Vanilla-Geschichte (docs/research_diwan_realms.md, Plan B). Am 1066.9.1 eingetragen, nach allen Vanilla-Einträgen.',
     '# Herrscher und ausgewählte Vasallen werden Diwan; alle anderen Vasallen bleiben Clan.','']
for top,label,govs in REALMS:
    out.append(f'### {label}')
    for ch in [top]+govs:
        c=C[ch]; ts=sorted([t for t in held[ch] if t not in('d_shiite','d_sunni')],key=lambda t:('ekdc'.index(t[0]),t))
        out.append(f'# {ch} {c.get("name")} ({", ".join(ts)})')
        for t in ts:
            assert lat.get(t,(0,))<(1066,9,1),(t,lat.get(t))
            assert T[t].get('holder')==ch,(t,ch)
            out.append(t+' = {\n\t1066.9.1 = {\n\t\tgovernment = iqta_government\n\t}\n}')
    out.append('')
p='mnt/Crusader Kings III/mod/alle_wege_nach_rom/history/titles/awr_diwan_titles.txt'
open(p,'w',encoding='utf-8-sig').write('\n'.join(out)+'\n')
print(sum(1 for l in out if l.endswith('= {')))
