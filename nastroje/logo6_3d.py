"""Real 3D model of a band-saw blade, rotated and rendered to SVG.
Blade: extruded tooth profile (Wood-Mizer proportions) with thickness; every tooth's
tip is bent sideways around a bend line (alternating set). The whole model is rotated
45 deg about the horizontal axis, projected with perspective and flat-shaded."""
import math, sys

# ---------- 2D profile traced from Wood-Mizer's official blade drawing ----------
import json
TR=json.load(open('/private/tmp/claude-501/s/612349509576/scratchpad/profile.json'))
# traced columns: rise above gullet bottom; drawing tip sits at y=126, gullet at y=161 -> H=35 px, pitch 123 px
_raw=[(u, min(1.0, r*TR['H']/35.0)) for u,r in TR['prof']]
# light smoothing of the pixel steps
PROF=[]
for i in range(len(_raw)):
    lo,hi=max(0,i-2),min(len(_raw),i+3)
    PROF.append((_raw[i][0], sum(q[1] for q in _raw[lo:hi])/(hi-lo)))
PROF[0]=(0.0,_raw[0][1])
PROF.append((1.0,1.0))
L=364.0; n=16
HOOK=math.tan(math.radians(10))          # 10 deg hook angle on the face
FACE_R=PROF[0][1]                          # face drops from tip down to this rise (~23 %)
H_P=35/123*1.05; F_P=186/123   # teeth deepened 5 % relative to the body (overall width unchanged)                    # tooth height and blade width as fractions of pitch (from drawing)
LEAN=HOOK*(1-FACE_R)*H_P                   # face root sits this many pitches behind the tip
P=L/(n+LEAN); H=H_P*P
W=F_P*P
B=W-H; T=W
THICK=1.6                     # blade thickness (real ~1/30 of width; exaggerated so it reads)
BEND=B+0.40*H                 # set bend line
SET_DEG=12                    # set angle

edge=[]
for k in range(n):
    xt=LEAN*P+k*P                          # tip at the start of this pitch (tooth k's face side)
    for u,r in PROF:
        x=xt+u*P-LEAN*P*(1-u)              # blend from the leaning face root to the next tip
        edge.append((x,B+r*H))
# split the edge at the bend line: body keeps everything above it, each tooth tip becomes its own piece
def cross(p,q,yc):
    t=(yc-p[1])/(q[1]-p[1]); return (p[0]+t*(q[0]-p[0]), yc)
body_edge=[]; tips=[]; cur=None
for i in range(len(edge)):
    p=edge[i]; q=edge[i+1] if i+1<len(edge) else None
    if p[1]<=BEND:
        body_edge.append(p)
        if q and q[1]>BEND:
            c=cross(p,q,BEND); body_edge.append(c); cur=[c]
    else:
        if cur is None:                      # blade starts inside a tooth (left end)
            cur=[(p[0],BEND)]; body_edge.append((p[0],BEND))
        cur.append(p)
        if q is None or q[1]<=BEND:
            if q is not None:
                c=cross(p,q,BEND); cur.append(c); body_edge.append(c)
            tips.append(cur); cur=None
body=[(0,0)]+body_edge+[(L,body_edge[-1][1]),(L,0)]

# ---------- 3D ----------
def prism(poly2d,thick):
    """front face at z=+thick/2, back at -thick/2; returns list of (vertices3d, outward_normal)"""
    area=sum(poly2d[i][0]*poly2d[(i+1)%len(poly2d)][1]-poly2d[(i+1)%len(poly2d)][0]*poly2d[i][1] for i in range(len(poly2d)))
    sign=1 if area>0 else -1
    zf,zb=thick/2,-thick/2
    faces=[([(x,y,zf) for x,y in poly2d],(0,0,1)), ([(x,y,zb) for x,y in poly2d],(0,0,-1))]
    for i in range(len(poly2d)):
        (x1,y1),(x2,y2)=poly2d[i],poly2d[(i+1)%len(poly2d)]
        if abs(y1-BEND)<1e-6 and abs(y2-BEND)<1e-6: continue   # internal face at the bend line
        dx,dy=x2-x1,y2-y1; l=math.hypot(dx,dy) or 1
        nx,ny=sign*dy/l,-sign*dx/l          # outward in-plane normal (y down)
        faces.append(([(x1,y1,zf),(x2,y2,zf),(x2,y2,zb),(x1,y1,zb)],(nx,ny,0)))
    return faces

def rot_x(v,ang,yc=0,zc=0):
    x,y,z=v; c,s=math.cos(ang),math.sin(ang); y-=yc; z-=zc
    return (x, yc+y*c - z*s, zc+y*s + z*c)

def bend_piece(faces,ang):
    # rotate a tooth tip around the bend line (axis along x at y=BEND, z=0)
    out=[]
    for verts,nrm in faces:
        out.append(([rot_x(v,ang,BEND,0) for v in verts], rot_x(nrm,ang)))
    return out

pieces=[]   # (z-order key, faces)
body_faces=prism(body,THICK)
for k,tp in enumerate(tips):
    ang=math.radians(SET_DEG if k%2==0 else -SET_DEG)
    pieces.append(('tip',k%2==0,bend_piece(prism(tp,THICK),ang)))

# ---------- view: rotate 45 deg about horizontal axis, perspective, shading ----------
TILT=math.radians(45)
CY=W/2
def view(v):
    x,y,z=v
    x-=L/2
    y-=CY
    # rotate about x-axis: top edge goes away from viewer, the face looks up at us
    c,s=math.cos(TILT),math.sin(TILT)
    y2=y*c - z*s; z2=y*s + z*c
    return (x,y2,z2)
CAM=900.0
def project(v):
    x,y,z=v; f=CAM/(CAM - z)
    return (x*f, y*f)
LIGHT=(-0.35,-0.75,0.55); ln=math.sqrt(sum(a*a for a in LIGHT)); LIGHT=tuple(a/ln for a in LIGHT)
def shade(base,nrm):
    d=max(0,sum(a*b for a,b in zip(nrm,LIGHT)))
    k=0.42+0.68*d
    return '#%02x%02x%02x'%tuple(min(255,int(c*k)) for c in base)

def render(faces,base):
    out=[]
    fs=[]
    for verts,nrm in faces:
        vv=[view(v) for v in verts]; nn=view_n(nrm)
        if nn[2]<=0.02: continue                     # back-face culling
        depth=sum(v[2] for v in vv)/len(vv)
        fs.append((depth,vv,nn))
    fs.sort(key=lambda f:f[0])                        # painter: far first
    for depth,vv,nn in fs:
        pts=" ".join(f"{px:.2f},{py:.2f}" for px,py in (project(v) for v in vv))
        out.append(f'<polygon points="{pts}" fill="{shade(base,nn)}" stroke="{shade(base,nn)}" stroke-width="0.15" stroke-linejoin="round"/>')
    return out
def view_n(nrm):
    x,y,z=nrm; c,s=math.cos(TILT),math.sin(TILT)
    return (x, y*c - z*s, y*s + z*c)

def blade_svg(base=(232,135,58)):
    g=[]
    # tips bent away from the viewer are behind the body; the others in front of it
    for kind,toward,f in pieces:
        if not toward: g+=render(f,base)
    g+=render(body_faces,base)
    for kind,toward,f in pieces:
        if toward: g+=render(f,base)
    return g

if __name__=='__main__':
    parts=blade_svg()
    xs=[];ys=[]
    import re
    for p in parts:
        for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',p.split('points="')[1].split('"')[0]):
            xs.append(float(a)); ys.append(float(b))
    print(min(xs),max(xs),min(ys),max(ys),len(parts))

FONT='font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif"'
def logo(main='#26301f',green='#3f8a2a',sub='#666'):
    g="\n".join(blade_svg())
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="14 8 376 124" role="img" aria-label="Mobilní katr – Zdeněk Novotný">
<text x="20" y="56" {FONT} font-size="50" font-weight="900" fill="{main}" letter-spacing="-1.5">MOBILNÍ<tspan fill="{green}"> KATR</tspan></text>
<text x="384" y="79" {FONT} font-size="16" font-weight="600" fill="{sub}" text-anchor="end">Zdeněk Novotný</text>
<g transform="translate(202,104)">
{g}
</g></svg>
'''
open('/Users/borek/mobilnikatr-nahledy/logo-6.svg','w').write(logo())
print('written')
open('/Users/borek/mobilnikatr-nahledy/logo-6-svetle.svg','w').write(logo(main='#ffffff',green='#8fd27a',sub='#e6e6e6'))
print('light written')
