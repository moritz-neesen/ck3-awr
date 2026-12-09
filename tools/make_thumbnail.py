# Workshop preview image (thumbnail.png): CK3 flat map, six roads from the start capitals to Rome, title.
# Usage: python3 tools/make_thumbnail.py flatmap <game folder>   (e.g. ~/.local/share/Steam/steamapps/common/Crusader Kings III/game)
# Writes thumb_flatmap.png (1024 px); thumbnail.png in the mod is the 512 px version. Needs Pillow.
import re, math, sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
U=os.path.join(sys.argv[2] if len(sys.argv)>2 else '/mnt/user-data/uploads/game','gfx/map/')
SRC=sys.argv[1] if len(sys.argv)>1 else 'flatmap'
S=0.75  # flat map 6912 px / world map 9216 px
s=open(U+'map_object_data/building_locators.txt',encoding='utf-8-sig').read()
pos={int(a):(float(x),float(z)) for a,x,z in re.findall(r'id=(\d+)\s*position=\{ ([\d.-]+) [\d.-]+ ([\d.-]+) \}',s)}
P={'Rome':2575,'Mainz':2694,'Meissen':3027,'Canossa':2535,'Naples':2608,'Jerusalem':5965,'Constantinople':496}
X0,X1,Z0,Z1=1180,3180,1350,3350   # world crop (square 1840)
im=Image.open(U+('terrain/flat_maps/flatmap.dds' if SRC=='flatmap' else 'terrain/colormap.dds')).convert('RGB')
box=(int(X0*S),int((4608-Z1)*S),int(X1*S),int((4608-Z0)*S))
N=1024
m=im.crop(box).resize((N,N),Image.LANCZOS)
m=ImageEnhance.Color(m).enhance(0.9); m=ImageEnhance.Brightness(m).enhance(0.85)
def px(p):
    x,z=pos[P[p]]; return ((x-X0)/(X1-X0)*N, (Z1-z)/(Z1-Z0)*N)
# vignette
vig=Image.new('L',(N,N),0); d=ImageDraw.Draw(vig)
for i in range(60):
    r=i/60; d.ellipse([N*(-.25)+r*N*.3]*2+[N*1.25-r*N*.3]*2,fill=int(255*r))
vig=vig.filter(ImageFilter.GaussianBlur(60))
dark=Image.new('RGB',(N,N),(20,14,8)); m=Image.composite(m,dark,vig)
rome=px('Rome')
def curve(a,b,bend):
    (x0,y0),(x1,y1)=a,b; mx,my=(x0+x1)/2,(y0+y1)/2; dx,dy=x1-x0,y1-y0
    cx,cy=mx-dy*bend,my+dx*bend
    return [((1-t)**2*x0+2*(1-t)*t*cx+t*t*x1,(1-t)**2*y0+2*(1-t)*t*cy+t*t*y1) for t in [i/60 for i in range(61)]]
roads=[curve(px(n),rome,b) for n,b in [('Mainz',.18),('Meissen',-.12),('Canossa',-.30),('Naples',-.35),('Constantinople',.10),('Jerusalem',-.12)]]
glow=Image.new('RGBA',(N,N),(0,0,0,0)); g=ImageDraw.Draw(glow)
for r in roads: g.line(r,fill=(255,200,90,200),width=14,joint='curve')
glow=glow.filter(ImageFilter.GaussianBlur(9))
m=m.convert('RGBA'); m.alpha_composite(glow)
l=Image.new('RGBA',(N,N),(0,0,0,0)); g=ImageDraw.Draw(l)
for r in roads:
    g.line(r,fill=(70,40,10,255),width=7,joint='curve')
    g.line(r,fill=(240,198,96,255),width=4,joint='curve')
for n in ['Mainz','Meissen','Canossa','Naples','Constantinople','Jerusalem']:
    x,y=px(n); g.ellipse([x-9,y-9,x+9,y+9],fill=(240,198,96,255),outline=(60,35,10,255),width=3)
m.alpha_composite(l)
# Rome star
halo=Image.new('RGBA',(N,N),(0,0,0,0)); h=ImageDraw.Draw(halo); x,y=rome
h.ellipse([x-55,y-55,x+55,y+55],fill=(255,225,140,170)); halo=halo.filter(ImageFilter.GaussianBlur(22)); m.alpha_composite(halo)
st=ImageDraw.Draw(m)
pts=[(x+ (24 if i%2==0 else 10)*math.sin(i*math.pi/8), y-(24 if i%2==0 else 10)*math.cos(i*math.pi/8)) for i in range(16)]
st.polygon(pts,fill=(255,236,170),outline=(90,55,15))
# title band
band=Image.new('RGBA',(N,N),(0,0,0,0)); b=ImageDraw.Draw(band)
for i in range(260): b.line([(0,N-1-i),(N,N-1-i)],fill=(12,8,4,int(225*(1-i/260)**1.2)))
m.alpha_composite(band)
F='/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyrebonum-bold.otf'
t=ImageDraw.Draw(m)
def ctext(txt,y,size,fill):
    f=ImageFont.truetype(F,size); w=t.textlength(txt,font=f)
    t.text(((N-w)/2+3,y+3),txt,font=f,fill=(0,0,0,200)); t.text(((N-w)/2,y),txt,font=f,fill=fill)
ctext('ALLE WEGE',N-238,92,(244,206,110,255))
ctext('FÜHREN NACH ROM',N-142,64,(244,206,110,255))
f=ImageFont.truetype(F,30); lab='ROMA'; w=t.textlength(lab,font=f)
t.text((x-w/2+2,y+30+2),lab,font=f,fill=(0,0,0,220)); t.text((x-w/2,y+30),lab,font=f,fill=(255,236,170,255))
m.convert('RGB').save(f'thumb_{SRC}.png',optimize=True)
print('ok')
