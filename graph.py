"""Lineage graph as a plain SVG, so that it shows without scripts."""
from html import escape
def svg(D):
    W,H=1000,96*len(D)+30; m={'better than parent':('#7fd1b9','+ better'),'worse than parent':('#f0a58f','\u2212 worse'),'no clear change':('#9fb3c8','= unclear'),None:('#ffffff','start')}
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" font-family="Segoe UI,Helvetica,Arial,sans-serif"><title>Lineage of eight generations in four conditions</title><rect width="{W}" height="{H}" rx="10" fill="#0f1c2b"/>']
    for r,d in enumerate(D.values()):
        y=20+96*r; o.append(f'<text x="20" y="{y+10}" fill="#c3d0dd" font-size="14">{escape(d["name"])}</text>')
        for g in d['gens']:
            x=20+121*g['g']; c,t=m[g['verdict']]
            if g['g']: o.append(f'<path d="M{x-11} {y+45}H{x-2}" stroke="#9fb3c8" stroke-width="2"/>')
            o.append(f'<rect x="{x}" y="{y+18}" width="110" height="54" rx="6" fill="#17283a" stroke="{c}" stroke-width="1.5"/><text x="{x+55}" y="{y+41}" text-anchor="middle" fill="#fff" font-size="15" font-weight="600">G{g["g"]} \u00b7 {g["score"]:.1f}%</text><text x="{x+55}" y="{y+60}" text-anchor="middle" fill="{c}" font-size="12">{t}</text>')
    return '\n'.join(o+['</svg>'])
