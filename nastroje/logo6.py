import math
F='font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif"'
X0,X1=20,384
n=12; HK=0.07
P=(X1-X0)/(n+HK); H=0.3*P
W=34.0                 # blade width (back edge -> tooth tip), before rotation
Bv=W-H; Tv=W           # gullet bottom / tip, measured across the blade
TILT=math.radians(45)  # rotation about the horizontal axis
C,S=math.cos(TILT),math.sin(TILT)
TOPY=88
THICK=2.6              # blade thickness (exaggerated so it reads)
SET=3.2                # tooth set: tips bent alternately toward / away from viewer
THR=Bv+0.18*H          # where the bent (set) part of the tooth starts

def cubic(p0,p1,p2,p3,steps=14):
    out=[]
    for i in range(1,steps+1):
        t=i/steps; a=(1-t)**3; b=3*(1-t)**2*t; c=3*(1-t)*t*t; d=t**3
        out.append((a*p0[0]+b*p1[0]+c*p2[0]+d*p3[0], a*p0[1]+b*p1[1]+c*p2[1]+d*p3[1]))
    return out

# blade edge profile in (x, v): same tooth as logo 5 (rounded gullet, hooked tip)
edge=[]; tips=[]
def body(x,start):
    r=x-HK*P
    pts=cubic(start,(r-0.01*P,Bv+0.15*H),(x+0.08*P,Bv),(x+0.245*P,Bv))
    pts+=cubic(pts[-1],(x+0.55*P,Bv),(x+0.92*P,Bv+0.35*H),(x+P,Tv))
    return pts
x=X0+HK*P
start=(X0,Bv+0.5*H); edge.append(start); edge+=body(x,start)
for k in range(1,n):
    x=X0+HK*P+k*P
    root=(x-HK*P,Bv+0.5*H); edge.append(root); edge+=body(x,root)
outline=[(X0,0)]+edge+[(X1,0)]

def proj(pts,z=0):
    return " ".join(f"{px:.2f},{TOPY+v*C+z*S:.2f}" for px,v in pts)

def tip_polys():
    polys=[]
    # split edge into teeth by tips (local maxima of v == Tv)
    idx=[i for i,(px,v) in enumerate(edge) if abs(v-Tv)<1e-6]
    for k,i in enumerate(idx):
        # walk back and forward from the tip while v >= THR
        a=i
        while a>0 and edge[a-1][1]>=THR: a-=1
        b=i
        while b<len(edge)-1 and edge[b+1][1]>=THR: b+=1
        seg=edge[a:b+1]
        poly=[(seg[0][0],THR)]+seg+[(seg[-1][0],THR)]
        polys.append((k,poly))
    return polys

face=[(px,min(v,THR)) for px,v in outline]
tp=tip_polys()
toward=[p for k,p in tp if k%2==0]
away=[p for k,p in tp if k%2==1]

def bend(poly,z0,z1):
    xa=poly[0][0]; xb=poly[-1][0]
    pts=[(xa,THR,z0),(xb,THR,z0),(xb,THR,z1),(xa,THR,z1)]
    return " ".join(f"{px:.2f},{TOPY+v*C+z*S:.2f}" for px,v,z in pts)

def blade_svg(face_col,rim_col,lit_col,dark_col):
    g=[]
    g.append(f'<polygon points="{proj(face,THICK)}" fill="{rim_col}"/>')
    for p in away:
        g.append(f'<polygon points="{bend(p,0,-SET)}" fill="{dark_col}"/>')
        g.append(f'<polygon points="{proj(p,-SET+THICK)}" fill="{rim_col}"/>')
        g.append(f'<polygon points="{proj(p,-SET)}" fill="{dark_col}"/>')
    g.append(f'<polygon points="{proj(face,0)}" fill="url(#steel)"/>')
    g.append(f'<line x1="{X0}" y1="{TOPY+0.4:.2f}" x2="{X1}" y2="{TOPY+0.4:.2f}" stroke="#fbd0a6" stroke-width="0.8"/>')
    for p in toward:
        g.append(f'<polygon points="{bend(p,THICK,SET+THICK)}" fill="{rim_col}"/>')
        g.append(f'<polygon points="{bend(p,0,SET)}" fill="{face_col}"/>')
        g.append(f'<polygon points="{proj(p,SET+THICK)}" fill="{rim_col}"/>')
        g.append(f'<polygon points="{proj(p,SET)}" fill="{lit_col}"/>')
    return "\n".join(g)

def svg(main,green,sub):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="14 8 376 120" role="img" aria-label="Mobilní katr – Zdeněk Novotný">
<defs><linearGradient id="steel" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#f3a35f"/><stop offset=".55" stop-color="#e8873a"/><stop offset="1" stop-color="#d4732a"/></linearGradient></defs>
<text x="20" y="56" {F} font-size="50" font-weight="900" fill="{main}" letter-spacing="-1.5">MOBILNÍ<tspan fill="{green}"> KATR</tspan></text>
<text x="384" y="79" {F} font-size="16" font-weight="600" fill="{sub}" text-anchor="end">Zdeněk Novotný</text>
{blade_svg('#e8873a','#9a4c14','#f6b577','#c9681f')}
</svg>
'''
open('logo-6.svg','w').write(svg('#26301f','#3f8a2a','#666'))
print('ok', round(TOPY+Tv*C+(SET+THICK)*S,1))
