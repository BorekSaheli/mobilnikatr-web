"""Improved variants of logo 6: bolder blade, fewer bigger teeth (Wood-Mizer profile traced from
the official drawing), stronger colour, readable subtitle; plus flat and icon versions."""
import math, json, re
OUT='/Users/borek/mobilnikatr-nahledy/'
TR=json.load(open('/private/tmp/claude-501/s/612349509576/scratchpad/profile.json'))
_raw=[(u,min(1.0,r*TR['H']/35.0)) for u,r in TR['prof']]
PROF=[]
for i in range(len(_raw)):
    lo,hi=max(0,i-2),min(len(_raw),i+3)
    PROF.append((_raw[i][0],sum(q[1] for q in _raw[lo:hi])/(hi-lo)))
PROF[0]=(0.0,_raw[0][1]); PROF.append((1.0,1.0))
H_P=35/123*1.05; F_P=186/123; HOOK=math.tan(math.radians(10)); FACE_R=PROF[0][1]
LEAN=HOOK*(1-FACE_R)*H_P
FONT='font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif"'
ORANGE=(217,102,30)

def edge_profile(L,n):
    P=L/(n+LEAN); H=H_P*P; W=F_P*P; B=W-H
    e=[]
    for k in range(n):
        xt=LEAN*P+k*P
        for u,r in PROF:
            e.append((xt+u*P-LEAN*P*(1-u), B+r*H))
    return e,P,H,W,B

def flat_blade(L,n,x0,y0,fill,stroke=None,sw=0):
    e,P,H,W,B=edge_profile(L,n)
    pts=[(0,0)]+e+[(L,e[-1][1]),(L,0)]
    s=" ".join(f"{x0+x:.2f},{y0+y:.2f}" for x,y in pts)
    st=f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ''
    return f'<polygon points="{s}" fill="{fill}"{st}/>', W

def blade3d(L,n,thick,set_deg,tilt_deg=45,cam=900.0,base=ORANGE,outline=None,yaw_deg=0,bend_r=0.40):
    e,P,H,W,B=edge_profile(L,n)
    BEND=B+bend_r*H
    def cross(p,q,yc):
        t=(yc-p[1])/(q[1]-p[1]); return (p[0]+t*(q[0]-p[0]),yc)
    body_edge=[];tips=[];cur=None
    for i in range(len(e)):
        p=e[i]; q=e[i+1] if i+1<len(e) else None
        if p[1]<=BEND:
            body_edge.append(p)
            if q and q[1]>BEND:
                c=cross(p,q,BEND); body_edge.append(c); cur=[c]
        else:
            if cur is None: cur=[(p[0],BEND)]; body_edge.append((p[0],BEND))
            cur.append(p)
            if q is None or q[1]<=BEND:
                if q is not None:
                    c=cross(p,q,BEND); cur.append(c); body_edge.append(c)
                tips.append(cur); cur=None
    body=[(0,0)]+body_edge+[(L,body_edge[-1][1]),(L,0)]
    def prism(poly,t):
        a=sum(poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1] for i in range(len(poly)))
        sg=1 if a>0 else -1; zf,zb=t/2,-t/2
        fs=[([(x,y,zf) for x,y in poly],(0,0,1)),([(x,y,zb) for x,y in poly],(0,0,-1))]
        for i in range(len(poly)):
            (x1,y1),(x2,y2)=poly[i],poly[(i+1)%len(poly)]
            if abs(y1-BEND)<1e-6 and abs(y2-BEND)<1e-6: continue
            dx,dy=x2-x1,y2-y1; l=math.hypot(dx,dy) or 1
            fs.append(([(x1,y1,zf),(x2,y2,zf),(x2,y2,zb),(x1,y1,zb)],(sg*dy/l,-sg*dx/l,0)))
        return fs
    def rx(v,ang,yc=0):
        x,y,z=v; c,s=math.cos(ang),math.sin(ang); y-=yc
        return (x,yc+y*c-z*s,y*s+z*c)
    TL=math.radians(tilt_deg); CY=W/2
    YW=math.radians(yaw_deg)
    def _yaw(x,y,z):
        c,s=math.cos(YW),math.sin(YW); return (x*c+z*s, y, -x*s+z*c)
    def view(v):
        x,y,z=v; x-=L/2; y-=CY; c,s=math.cos(TL),math.sin(TL)
        return _yaw(x,y*c-z*s,y*s+z*c)
    def vn(nr):
        x,y,z=nr; c,s=math.cos(TL),math.sin(TL); return _yaw(x,y*c-z*s,y*s+z*c)
    def proj(v):
        x,y,z=v; f=cam/(cam-z); return (x*f,y*f)
    LI=(-0.62,-0.55,0.56); ln=math.sqrt(sum(a*a for a in LI)); LI=tuple(a/ln for a in LI)
    def shade(nr):
        d=max(0,sum(a*b for a,b in zip(nr,LI))); k=0.38+0.72*d
        return '#%02x%02x%02x'%tuple(min(255,int(c*k)) for c in base)
    def render(faces):
        fs=[]
        for verts,nr in faces:
            vv=[view(v) for v in verts]; nn=vn(nr)
            if nn[2]<=0.02: continue
            fs.append((sum(v[2] for v in vv)/len(vv),vv,nn))
        fs.sort(key=lambda f:f[0]); out=[]
        for _,vv,nn in fs:
            pts=" ".join(f"{a:.2f},{b:.2f}" for a,b in (proj(v) for v in vv)); col=shade(nn)
            out.append(f'<polygon points="{pts}" fill="{col}" stroke="{col}" stroke-width="0.15" stroke-linejoin="round"/>')
        return out
    g=[]
    tp=[]
    for k,t in enumerate(tips):
        ang=math.radians(set_deg if k%2==0 else -set_deg)
        tp.append((k%2==0,[([rx(v,ang,BEND) for v in vs],rx(nr,ang)) for vs,nr in prism(t,thick)]))
    for tw,f in tp:
        if not tw: g+=render(f)
    g+=render(prism(body,thick))
    for tw,f in tp:
        if tw: g+=render(f)
    # projected bounds
    import re
    ys=[float(b) for p in g for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',p.split('points="')[1].split('"')[0])]
    return "\n".join(g),min(ys),max(ys)

def wordmark(y_main,y_sub,main,green,sub,x=20,right=384,size=50):
    return (f'<text x="{x}" y="{y_main}" {FONT} font-size="{size}" font-weight="900" fill="{main}" letter-spacing="-1.5">MOBILNÍ<tspan fill="{green}"> KATR</tspan></text>'
            f'<text x="{right}" y="{y_sub}" {FONT} font-size="17" font-weight="700" fill="{sub}" text-anchor="end" letter-spacing="2.5">ZDENĚK NOVOTNÝ</text>')

def logo_6a(main='#1f2a1a',green='#3a8a24',sub='#4a4a4a',fn='logo-6a.svg',tilt=45,cam=900.0,thick=3.2,setd=14):
    g,ymin,ymax=blade3d(364,9,thick,setd,tilt,cam,bend_r=0.18)
    xs=[float(a) for pp in g.split('\n') for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',pp.split('points="')[1].split('"')[0])]
    k=364/(max(xs)-min(xs)); cx=(max(xs)+min(xs))/2
    ymin,ymax=ymin*k,ymax*k
    ty=96-ymin
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="14 8 376 {ty+ymax-8+6:.0f}" role="img" aria-label="Mobilní katr – Zdeněk Novotný">
{wordmark(56,82,main,green,sub)}
<g transform="translate(202,{ty:.2f}) scale({k:.4f}) translate({-cx:.2f},0)">{g}</g></svg>'''
    open(OUT+fn,'w').write(svg)

def logo_6b(main='#1f2a1a',green='#3a8a24',sub='#4a4a4a',fn='logo-6b.svg'):
    poly,W=flat_blade(364,11,20,94,'#d9661e','#8a3c0c',1.4)
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="14 8 376 {94+W-8+6:.0f}" role="img" aria-label="Mobilní katr – Zdeněk Novotný">
{wordmark(56,82,main,green,sub)}
{poly}</svg>'''
    open(OUT+fn,'w').write(svg)

def icon(x,y,s,bg='#1f2a1a'):
    # square badge: short, centred piece of blade with 3 big teeth (no clipping)
    L=s*0.82
    poly,W=flat_blade(L,3,0,0,'#e8782a')
    return (f'<g transform="translate({x},{y})"><rect width="{s}" height="{s}" rx="{s*0.18:.1f}" fill="{bg}"/>'
            f'<g transform="translate({(s-L)/2:.2f},{(s-W)/2:.2f})">{poly}</g></g>')

def logo_6c(main='#1f2a1a',green='#3a8a24',sub='#4a4a4a',fn='logo-6c.svg'):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 330 110" role="img" aria-label="Mobilní katr – Zdeněk Novotný">
<defs><clipPath id="c"><rect x="5" y="5" width="100" height="100" rx="18"/></clipPath></defs>
<g clip-path="url(#c)">{icon(5,5,100)}</g>
<text x="122" y="50" {FONT} font-size="42" font-weight="900" fill="{main}" letter-spacing="-1">MOBILNÍ</text>
<text x="122" y="88" {FONT} font-size="42" font-weight="900" fill="{green}" letter-spacing="-1">KATR</text>
<text x="124" y="106" {FONT} font-size="13" font-weight="700" fill="{sub}" letter-spacing="2.2">ZDENĚK NOVOTNÝ</text>
</svg>'''
    open(OUT+fn,'w').write(svg)
    fav=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><clipPath id="c"><rect width="100" height="100" rx="18"/></clipPath></defs><g clip-path="url(#c)">{icon(0,0,100)}</g></svg>'''
    open(OUT+'ikona-6c.svg','w').write(fav)


# more tilted version of 6A for the intro page
logo_6a('#ffffff','#8fd27a','#e6e6e6','logo-6a62-svetle.svg',tilt=62,cam=520.0,thick=4.0,setd=24)
# big full-width blade, no text
g,ymin,ymax=blade3d(364,8,4.5,24,58,380.0,yaw_deg=-16,bend_r=0.18)
import re
xs=[float(a) for pp in g.split('\n') for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',pp.split('points="')[1].split('"')[0])]
pad=2
open(OUT+'pila-3d-velka.svg','w').write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{min(xs)-pad:.1f} {ymin-pad:.1f} {max(xs)-min(xs)+2*pad:.1f} {ymax-ymin+2*pad:.1f}" preserveAspectRatio="xMidYMid meet">{g}</svg>''')
print('ok', round(max(xs)-min(xs),1), round(ymax-ymin,1))
open(OUT+'nazev-svetly.svg','w').write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="14 8 376 82" role="img" aria-label="Mobilní katr – Zdeněk Novotný">{wordmark(56,82,'#ffffff','#8fd27a','#e6e6e6')}</svg>''')
print('nazev ok')
