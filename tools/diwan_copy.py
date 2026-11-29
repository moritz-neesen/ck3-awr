# AWR: copies a Diwan Workshop download into the mod with the AWR file names (docs/diwan_merge.md).
# Usage: python3 tools/diwan_copy.py dry   (plan only)   |   python3 tools/diwan_copy.py   (moves old files, copies new)
# Paths below are those of the cloud session of 2026-11-29; adapt D, B, M, TD before use.
import os,re,sys,shutil,subprocess
DRY=sys.argv[1:]==['dry']
D='/sessions/rcw-01bnekfhkgrvypyb1ry5kae4/mnt/3822970988'
B='/sessions/rcw-01bnekfhkgrvypyb1ry5kae4/mnt/ck3_reference/1.21/game'
M='/sessions/rcw-01bnekfhkgrvypyb1ry5kae4/mnt/Crusader Kings III/mod/alle_wege_nach_rom'
TD='/sessions/rcw-01bnekfhkgrvypyb1ry5kae4/mnt/Crusader Kings III/run/_to_delete/diwan_1.0.0'
TEXT=('.txt','.gui','.yml')
KEEP={'common/scripted_effects/awr_diwan_effects.txt','history/titles/awr_diwan_titles.txt','tools/gen_diwan.py'}
old=[f for f in subprocess.run(['git','-C',M,'ls-files'],capture_output=True,text=True).stdout.split('\n') if f and re.search(r'iqta|diwan',f,re.I) and not f.startswith('docs/') and f not in KEEP]
old.append('gui/interaction_modify_vassal_window.gui')
def strip(n): return n[4:] if n.startswith('zzz_') else n
def target(rel):
    if os.path.exists(os.path.join(B,rel)): return rel
    d,n=os.path.split(rel); top=rel.split('/')[0]
    if not n.endswith(TEXT) or top in('gfx',) : return rel
    if top=='localization': return os.path.join(d,'zz_awr_diwan_'+n)
    if top=='gui' and n.startswith('00_iqta_'): return os.path.join(d,'00_awr_diwan_'+n[len('00_iqta_'):])
    if top=='gui' and n!='iqta_texticons.gui': return rel # Fenster/Widget-Namen koennen per Dateiname referenziert sein
    return os.path.join(d,'zz_awr_diwan_'+strip(n))
plan=[]
for r,_,fs in os.walk(D):
    for f in fs:
        rel=os.path.relpath(os.path.join(r,f),D)
        if rel in('README.txt','descriptor.mod','thumbnail.png','common/buildings/00_nomad_buildings.txt'): continue
        plan.append((rel,target(rel)))
tg=[t for _,t in plan]; assert len(tg)==len(set(tg)),'dup targets'
bad=[t for t in tg if os.path.exists(os.path.join(M,t)) and t not in old]
print('new files',len(plan),'old files to move',len(old),'conflicts with non-Diwan files:',bad)
# old translations: key -> (english, german)
def lk(p):
    d={}
    if not os.path.exists(p): return d
    for m in re.finditer(r'^\s*([\w\.\-]+):\d*\s*"(.*)"\s*$',open(p,encoding='utf-8-sig').read(),re.M): d[m.group(1)]=m.group(2)
    return d
oe={};og={}
for f in old:
    if f.endswith('_l_english.yml'): oe.update(lk(os.path.join(M,f)))
    if f.endswith('_l_german.yml'): og.update(lk(os.path.join(M,f)))
print('old en keys',len(oe),'old de keys',len(og))
if DRY:
    for s,t in sorted(plan):
        if s!=t and not s.startswith(('gfx','music/iqta')): print('  ',s,'->',t)
    sys.exit()
for f in old:
    src=os.path.join(M,f)
    if not os.path.exists(src): continue
    dst=os.path.join(TD,f); os.makedirs(os.path.dirname(dst),exist_ok=True); shutil.move(src,dst)
reuse=0; tot=0
for s,t in plan:
    src=os.path.join(D,s); dst=os.path.join(M,t); os.makedirs(os.path.dirname(dst),exist_ok=True)
    if not s.endswith(TEXT): shutil.copyfile(src,dst); continue
    body=open(src,encoding='utf-8-sig').read()
    hdr='# AWR: Datei aus "Diwan: Realms of Governors and Clans" (Workshop 3822970988, für CK3 1.21.0.3), Original: %s\n'%s
    open(dst,'w',encoding='utf-8-sig').write(hdr+body)
    if s.endswith('_l_english.yml'):
        g=re.sub(r'^l_english:',"l_german:",body,count=1,flags=re.M)
        def rep(m):
            global reuse,tot
            k,txt=m.group(2),m.group(4); tot+=1
            if k in og and oe.get(k)==txt: reuse+=1; return m.group(1)+k+m.group(3)+'"'+og[k]+'"'
            return m.group(0)
        g=re.sub(r'^(\s*)([\w\.\-]+)(:\d*\s*)"(.*)"\s*$',rep,g,flags=re.M)
        gt=t.replace('english','german')
        gd=os.path.join(M,gt); os.makedirs(os.path.dirname(gd),exist_ok=True)
        open(gd,'w',encoding='utf-8-sig').write('# AWR: deutsche Fassung zu %s. Noch nicht übersetzte Zeilen stehen auf Englisch (Issue 010).\n'%t+g)
print('german lines',tot,'reused translations',reuse)
