"""Variants of the 'tree with a peeking hare' corner illustration (viewBox 0 0 220 220, ground at y≈206)."""
import math, random
OUT = '/Users/borek/mobilnikatr-nahledy/'

def spruce_tier(cx, apex, base, hw, steps, rnd, jag=6, droop=4):
    """one jagged spruce tier: zig-zag branch tips down both edges"""
    right, left = [], []
    for i in range(1, steps + 1):
        t = i / steps
        x = hw * t; y = apex + (base - apex) * t
        j = jag * (0.6 + 0.4 * rnd.random())
        right += [(cx + x + j * 0.5, y + droop), (cx + x - j, y - 1 + droop * 0.2)]
        j = jag * (0.6 + 0.4 * rnd.random())
        left += [(cx - x - j * 0.5, y + droop), (cx - x + j, y - 1 + droop * 0.2)]
    right[-1] = (cx + hw + 3, base + droop); left[-1] = (cx - hw - 3, base + droop)
    pts = [(cx, apex)] + right + [(cx, base + 2)] + list(reversed(left))
    return pts

def poly(pts, fill, extra=''):
    return f'<path d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + f' Z" fill="{fill}"{extra}/>'

def spruce(cx=106, top=10, bottom=192, tiers=5, w=74, dark='#24521e', light='#3a7a2e', seed=3):
    rnd = random.Random(seed)
    out = []
    span = bottom - top
    for k in range(tiers):
        apex = top + span * (k / tiers) * 0.82
        base = top + span * ((k + 1) / tiers) * 0.95 + 4
        hw = w * (0.38 + 0.62 * (k + 1) / tiers)
        pts = spruce_tier(cx, apex, base, hw, 5 + k, rnd)
        out.append(poly(pts, dark))
        # lit left half
        half = [p for p in pts if p[0] <= cx + 0.1]
        out.append(poly([(cx, apex)] + half[1:] + [(cx, base + 2)], light))
    return '\n'.join(out)

def svg(body, label, vb='0 0 220 220'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{label}">\n{body}\n</svg>\n'

shadow = '<ellipse cx="108" cy="206" rx="80" ry="7" fill="#0b120a" opacity=".55"/>'

# ---- 2: silhouettes (green spruce, orange hare in the blade colour) ----------
hare_sil = '''<g class="zajic"><g fill="#e07a30">
  <g class="ucho-vzpr"><path d="M151 142 C143 119 142 96 148 83 C153 74 160 79 161 93 C163 111 161 127 158 142 Z"/></g>
  <g class="ucho-sklop"><path d="M165 143 C167 126 172 114 182 109 C194 104 204 111 202 121 C200 128 192 127 188 123 C182 119 177 127 175 144 Z"/></g>
  <ellipse cx="163" cy="161" rx="21" ry="18.5"/>
  <path d="M176 152 C186 153 190 160 186 166 C182 170 175 169 172 165 Z"/>
</g>
<circle cx="170" cy="154" r="2.6" fill="#1f2a1c"/></g>'''
trunk = '<rect x="99" y="184" width="14" height="22" rx="2" fill="#4b321d"/>'
v2 = shadow + '<g transform="translate(18,0)">' + hare_sil + '</g>' + trunk + spruce(dark='#2b5c24', light='#2b5c24', seed=5) + \
     '<ellipse cx="163" cy="184" rx="8" ry="5" fill="#e07a30"/>'
open(OUT + 'stromek-zajic-2.svg', 'w').write(svg(v2, 'Silueta smrku a zajíce', '0 0 234 220'))

# ---- 3: brown field hare behind a natural spruce ----------------------------
hare_real = '''<g class="zajic">
  <g class="ucho-vzpr"><!-- upright ear with black tip -->
  <path d="M149 140 C139 116 138 92 145 78 C150 68 159 73 160 88 C162 108 160 125 157 141 Z" fill="#9b7550"/>
  <path d="M145 78 C150 68 159 73 160 88 C156 84 150 82 145 84 Z" fill="#1d1712"/>
  <path d="M150 132 C145 114 145 97 149 87 C152 82 156 86 156 95 C157 109 156 121 154 133 Z" fill="#c9a27c"/>
  </g><g class="ucho-sklop"><!-- ear folded back -->
  <path d="M165 143 C168 128 176 118 188 116 C199 114 207 121 204 130 C201 136 194 133 189 130 C183 127 178 132 175 144 Z" fill="#8c6845"/>
  <path d="M199 117 C206 120 207 127 204 131 C201 128 199 124 196 121 Z" fill="#1d1712"/>
  </g><!-- head -->
  <path d="M142 162 C142 146 153 139 166 140 C180 141 188 151 187 162 C186 174 176 180 164 180 C151 180 142 173 142 162 Z" fill="#a37b53"/>
  <path d="M152 147 C160 141 172 141 180 148 C172 146 160 146 152 151 Z" fill="#7d5c3c"/>
  <ellipse cx="174" cy="168" rx="11" ry="8" fill="#d8bf9f"/>
  <!-- amber eye -->
  <ellipse cx="171" cy="155" rx="4.6" ry="5" fill="#c98a2e"/>
  <ellipse cx="171.6" cy="155" rx="2.4" ry="3.2" fill="#1a1410"/>
  <circle cx="172.6" cy="153.4" r="1.1" fill="#fff"/>
  <path d="M184 163 c2 -1 3 0 3 2 c-1 1 -2 2 -3 1 z" fill="#5a3f2a"/>
  <g stroke="#efe6d6" stroke-width=".8" stroke-linecap="round" opacity=".8">
    <path d="M186 165 l16 -4"/><path d="M186 167 l16 1"/><path d="M185 169 l14 6"/>
  </g>
</g>'''
v3 = shadow + '<g transform="translate(18,0)">' + hare_real + '</g>' + '<rect x="99" y="182" width="15" height="24" rx="2" fill="#4e3420"/>' + \
     spruce(dark='#1f4a1b', light='#2f6a28', seed=11, tiers=6) + \
     '<ellipse cx="163" cy="184" rx="8" ry="5" fill="#a37b53"/><path d="M159 185 l0 3 M163 186 l0 3" stroke="#6e5137" stroke-width="1"/>'
open(OUT + 'stromek-zajic-3.svg', 'w').write(svg(v3, 'Smrk a polní zajíc', '0 0 234 220'))

# ---- 4: line art ------------------------------------------------------------
L = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
v4 = f'''<g {L} stroke="#9fd48f" stroke-width="3.2">
  <path d="M106 14 L84 54 L96 52 L70 96 L86 94 L54 144 L74 142 L38 188 L174 188 L138 142 L158 144 L126 94 L142 96 L116 52 L128 54 Z"/>
  <path d="M106 188 L106 206"/>
</g>
<g class="zajic"><g {L} stroke="#e8873a" stroke-width="3">
  <path d="M152 166 C150 150 158 140 170 141 C182 142 188 152 186 162 C184 172 176 176 166 175"/>
  <path class="ucho-vzpr" d="M155 146 C147 124 147 100 153 88 C158 80 164 86 164 98 C165 114 163 130 161 143"/>
  <path class="ucho-sklop" d="M168 141 C171 127 178 118 189 116 C199 115 205 122 202 130 C199 135 193 133 189 129"/>
  <path d="M182 160 l2 1"/>
  <path d="M187 163 l12 -3 M187 166 l12 2"/>
</g>
<circle cx="172" cy="154" r="2.6" fill="#e8873a"/></g>'''
open(OUT + 'stromek-zajic-4.svg', 'w').write(svg(v4, 'Linková kresba smrku a zajíce'))

# ---- 5: deciduous tree, hare peeking from behind the trunk ------------------
crown = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in [
    (110, 92, 58, '#2a5a23'), (72, 104, 36, '#2f6427'), (146, 104, 38, '#24501e'),
    (96, 60, 34, '#3a7a2e'), (128, 62, 32, '#336f2a'), (84, 84, 26, '#4a8f3b'), (112, 52, 20, '#5aa148')])
trunk5 = '''<path d="M98 206 C101 180 100 160 94 140 L104 138 C108 150 110 160 111 168 C113 156 118 146 126 138 L132 142 C122 156 118 178 120 206 Z" fill="#5b3c22"/>
<path d="M98 206 C101 180 100 160 94 140 L100 139 C104 156 106 180 106 206 Z" fill="#6e4a2b"/>'''
hare5 = '''<g class="zajic">
  <g class="ucho-vzpr"><path d="M128 168 C121 148 121 128 126 117 C130 109 137 113 137 126 C138 142 136 156 134 169 Z" fill="#b39876"/>
  <path d="M129 161 C125 146 125 132 128 124 C131 119 134 122 134 130 C135 142 134 152 132 162 Z" fill="#dcb3a4"/></g>
  <path class="ucho-sklop" d="M139 171 C142 157 149 148 159 147 C169 146 175 152 173 160 C171 165 164 163 160 160 C155 157 150 162 147 172 Z" fill="#a68a69"/>
  <ellipse cx="139" cy="188" rx="19" ry="17" fill="#bfa583"/>
  <ellipse cx="147" cy="194" rx="10" ry="7.5" fill="#e3d4bd"/>
  <ellipse cx="145" cy="182" rx="3.6" ry="4.2" fill="#1c1a17"/>
  <circle cx="146.3" cy="180.6" r="1.1" fill="#fff"/>
  <path d="M155 189 c2 -1 3 0 3 2 c-1 1 -2 2 -3 1 z" fill="#8a5d4c"/>
  <g stroke="#f4efe6" stroke-width=".8" stroke-linecap="round" opacity=".85"><path d="M158 191 l13 -3"/><path d="M158 193 l13 2"/></g>
</g>'''
v5 = shadow + hare5 + trunk5 + crown + '<ellipse cx="121" cy="200" rx="7" ry="4.5" fill="#bfa583"/>'
open(OUT + 'stromek-zajic-5.svg', 'w').write(svg(v5, 'Listnatý strom a zajíc'))

import shutil
shutil.copy(OUT + 'stromek-zajic.svg', OUT + 'stromek-zajic-1.svg')
print('ok')
