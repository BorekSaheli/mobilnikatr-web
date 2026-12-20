import re
F='font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif"'
X0,X1,TOP,B,P,DEP=20,384,92,98,15,9
def blade(n=18, W=None):
    # Proportions from Wood-Mizer's blade diagram, teeth enlarged ~1/3 + 1/10 for legibility.
    if W is None: W=1.5*(X1-X0)/27   # overall blade width (back edge to tooth tip)
    HK=0.07                   # hook: tip leans this many pitches ahead of the face root
    P=(X1-X0)/(n+HK)
    H=0.3*P
    TOPY=90
    B=TOPY+W-H                # gullet bottom
    T=TOPY+W                  # tooth tips
    def tooth_body(x):
        # from face root behind tip x: rounded gullet, then the back rising to the next tip
        # which bends forward into a small claw-like hook
        r=x-HK*P
        return (f"C{r-0.01*P:.2f},{B+0.15*H:.2f} {x+0.08*P:.2f},{B:.2f} {x+0.245*P:.2f},{B:.2f} "
                f"C{x+0.55*P:.2f},{B:.2f} {x+0.92*P:.2f},{B+0.35*H:.2f} {x+P:.2f},{T:.2f} ")
    x=X0+HK*P
    d=f"M{X0},{TOPY} L{X0:.2f},{B+0.5*H:.2f} "+tooth_body(x)
    for k in range(1,n):
        x=X0+HK*P+k*P
        # face: undercut going back from the tip, so the tip forms a hook
        d+=f"L{x-HK*P:.2f},{B+0.5*H:.2f} "+tooth_body(x)
    d+=f"L{X1},{TOPY} Z"
    return d
def svg(main,green,sub,n=18,W=None,vb='14 10 376 106'):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="Mobilní katr – Zdeněk Novotný">
<text x="20" y="60" {F} font-size="50" font-weight="900" fill="{main}" letter-spacing="-1.5">MOBILNÍ<tspan fill="{green}"> KATR</tspan></text>
<path d="{blade(n,W)}" fill="#e8873a"/>
<text x="384" y="83" {F} font-size="16" font-weight="600" fill="{sub}" text-anchor="end">Zdeněk Novotný</text></svg>
'''
open('logo-5.svg','w').write(svg('#26301f','#3f8a2a','#666'))
open('logo-5-svetle.svg','w').write(svg('#ffffff','#8fd27a','#e6e6e6'))
# small header version: fewer, bigger teeth so they stay visible at ~50 px height
open('logo-5-male.svg','w').write(svg('#26301f','#3f8a2a','#666',n=12,W=25,vb='14 10 376 110'))
open('logo-5-male-svetle.svg','w').write(svg('#ffffff','#8fd27a','#e6e6e6',n=12,W=25,vb='14 10 376 110'))
# loga.html: swap 5th logo's inline svgs for the file
h=open('loga.html').read()
i=h.index('<h2>Jen nápis</h2>')
head,tail=h[:i],h[i:]
tail=re.sub(r'<svg viewBox="0 0 420 110".*?</svg>','<img src="logo-5.svg" alt="" style="width:100%;max-width:560px;height:auto;display:block">',tail,count=1,flags=re.S)
tail=re.sub(r'<svg viewBox="0 0 420 110".*?</svg>','<img src="logo-5.svg" alt="" style="height:44px;width:auto;display:block">',tail,count=1,flags=re.S)
tail=tail.replace('linka se zuby pásové pily','skutečný pás pily se zuby',1)
open('loga.html','w').write(head+tail)
print('ok')
