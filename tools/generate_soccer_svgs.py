import random,math
F="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
M="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
T=12; R=random.Random(9)
def player(shirt,shorts,sock,num='',nc='#111',arms='',kick='',skin='#c98f63',hair='#1a1410'):
    leg=lambda s:f'<path d="M{7*s} -30L{8*s} -14" stroke="{skin}" stroke-width="8"/><path d="M{8*s} -15L{8*s} -3" stroke="{sock}" stroke-width="7.500"/><path d="M{8*s} -1h{3*s}" stroke="#f4f4f4" stroke-width="6"/>'
    arm=lambda s:f'<g class="{arms}{"L" if s<0 else "R"}"><path d="M{14*s} -74L{19*s} -62" stroke="{shirt}" stroke-width="8"/><path d="M{19*s} -62L{21*s} -47" stroke="{skin}" stroke-width="6"/></g>'
    return f'''<g stroke-linecap="round" fill="none">{leg(-1)}<g class="{kick}">{leg(1)}</g>{arm(-1)}{arm(1)}</g><path d="M-14 -45H14L15 -25H1.500L0 -32L-1.500 -25H-15z" fill="{shorts}"/><path d="M-16 -77Q0 -85 16 -77L13 -43H-13z" fill="{shirt}"/><rect x="-4" y="-87" width="8" height="8" fill="{skin}"/><circle cy="-93" r="9" fill="{skin}"/><path d="M-9.500 -92a9.500 9.500 0 0 1 19 0q-2 6-9.500 6t-9.500-6z" fill="{hair}"/>'''+(f'<text y="-54" text-anchor="middle" font-family="{F}" font-weight="800" font-size="19" fill="{nc}">{num}</text>' if num else '')
# crowd
cols=['#ffc904','#e8e8ec','#9aa3b5','#c8472f','#5c6f95','#d9b98c']; crowd=''
for row in range(7):
    y=66+row*17
    for x in range(-4,966,13):
        c=R.choice(cols); crowd+=f'<circle cx="{x+R.randint(-3,3)}" cy="{y+R.randint(-2,2)}" r="4.600" fill="{c}"'+(f' class="c{R.randint(1,3)}"' if R.random()<.5 else '')+'/>'
flash=''.join(f'<circle cx="{R.randint(10,950)}" cy="{R.randint(62,170)}" r="{R.choice([2.5,3.5,5])}" class="fl f{i%4}"/>' for i in range(30))
def lamp(x): return f'<path d="M{x} 70V22" stroke="#2a3350" stroke-width="5"/><rect x="{x-34}" y="8" width="68" height="24" rx="3" fill="#2a3350"/>'+''.join(f'<circle cx="{x-24+i*16}" cy="{14+j*11}" r="4.200" fill="#fffbe6"/>' for i in range(4) for j in range(2))+f'<circle cx="{x}" cy="20" r="120" fill="url(#lamp)" class="glow"/>'
ball='<circle r="17" fill="#fff"/><g fill="#15181f"><path d="M0-6.500L6.200-2L3.800 5.300H-3.800L-6.200-2z"/><path d="M0-17a17 17 0 0 1 6 1.100L0-11.500L-6-15.900A17 17 0 0 1 0-17zM16.200-5.200a17 17 0 0 1 .3 8.700L11.500-1.500zM-16.200-5.200a17 17 0 0 0-.3 8.700L-11.500-1.500zM11.500 12.500A17 17 0 0 1 4.500 16.400L6.500 9.500zM-11.500 12.500A17 17 0 0 0-4.500 16.400L-6.500 9.500z"/></g><circle r="17" fill="url(#bs)"/>'
# ---------- banner: simple keepy-uppy ----------
def pent(cx,cy,r,rot=-90):
    return 'M'+' L'.join(f'{cx+r*math.cos(math.radians(rot+72*i)):.1f} {cy+r*math.sin(math.radians(rot+72*i)):.1f}' for i in range(5))+'Z'
def pt(a,r): return f'{r*math.cos(math.radians(a)):.1f} {r*math.sin(math.radians(a)):.1f}'
seams=''.join(f'<path d="M{pt(-90+72*i,11)}L{pt(-90+72*i,24)}M{pt(-90+72*i,24)}L{pt(-54+72*i,30)}M{pt(-90+72*i,24)}L{pt(-126+72*i,30)}" stroke="#15181f" stroke-width="1.800" fill="none"/>' for i in range(5))
outer=''.join(f'<path d="{pent(35*math.cos(math.radians(-54+72*i)),35*math.sin(math.radians(-54+72*i)),11,-54+72*i)}"/>' for i in range(5))
ball=f'<circle r="34" fill="#f7f8fa"/><g fill="#15181f"><path d="{pent(0,0,11)}"/></g><g clip-path="url(#bc)" fill="#15181f">{outer}</g>{seams}<circle r="34" fill="none" stroke="#15181f" stroke-opacity=".3" stroke-width="1.500"/><path d="M-21 -21a30 30 0 0 1 16-9" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".75" fill="none"/>'
s=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 260" role="img" aria-labelledby="t d"><title id="t">Nurlan Mammadli</title><desc id="d">Nurlan Mammadli, CS at UCF, building AI tools and apps. A soccer ball bounces in place, juggled on a dark green pitch.</desc>
<defs><linearGradient id="bg" x1="0" x2="1"><stop stop-color="#0b1f15"/><stop offset="1" stop-color="#12331f"/></linearGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop stop-color="#2f8f55" stop-opacity=".35"/><stop offset="1" stop-color="#2f8f55" stop-opacity="0"/></radialGradient>
<clipPath id="frame"><rect width="960" height="260" rx="14"/></clipPath><clipPath id="bc"><circle r="33"/></clipPath></defs>
<style>
.b{{animation:b 1.1s cubic-bezier(.33,0,.67,1) infinite alternate}}@keyframes b{{0%{{transform:translateY(0)}}100%{{transform:translateY(-92px)}}}}
.r{{animation:r 2.2s linear infinite}}@keyframes r{{to{{transform:rotate(360deg)}}}}
.sh{{transform-origin:770px 214px;animation:sh 1.1s cubic-bezier(.33,0,.67,1) infinite alternate}}@keyframes sh{{to{{transform:scale(.55);opacity:.35}}}}
.sq{{transform-origin:0 34px;animation:sq 2.2s infinite}}@keyframes sq{{0%,96%{{transform:none}}100%{{transform:scale(1.06,.92)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<g clip-path="url(#frame)"><rect width="960" height="260" fill="url(#bg)"/>
<g fill="none" stroke="#fff" stroke-opacity=".08" stroke-width="2"><path d="M770 0V260"/><circle cx="770" cy="130" r="90"/><rect x="40" y="-2" width="880" height="264"/></g>
<circle cx="770" cy="150" r="150" fill="url(#glow)"/>
<text x="64" y="118" font-family="{F}" font-weight="800" font-size="54" fill="#fff" letter-spacing="-1">Nurlan Mammadli</text>
<text x="66" y="156" font-family="{F}" font-weight="600" font-size="19" fill="#ffc904">CS @ UCF  ·  building AI tools &amp; apps</text>
<rect x="66" y="180" width="44" height="4" rx="2" fill="#ffc904"/>
<ellipse class="sh" cx="770" cy="214" rx="34" ry="7" fill="#000" opacity=".55"/>
<g transform="translate(770 178)"><g class="b"><g class="sq"><g class="r">{ball}</g></g></g></g>
</g></svg>'''
open('assets/keepy-uppy.svg','w').write(s)
# ---------- starting XI ----------
X=[('ruflo',80,190),('last30days-skill',270,58),('unsloth',250,146),('headroom',250,234),('daily_stock_analysis',270,314),('MoneyPrinterTurbo',480,90),('career-ops',450,190),('OmniRoute',480,290),('ui-ux-pro-max-skill',720,70),('claw-code',770,190),('dify',720,310)]
seq=[0,2,6,1,5,8,6,7,3,10,9]; T2=15; kb=''; css=''; pas=''
st=86/len(seq)
for k,i in enumerate(seq):
    n,x,y=X[i]; s=k*st; kb+=f'{s:.2f}%,{s+st*.42:.2f}%{{transform:translate({x+19}px,{y-13}px)}}'
    if k: css+=f'.p{k}{{animation:p{k} {T2}s linear infinite}}@keyframes p{k}{{0%,{s-st*.58:.2f}%{{opacity:0;stroke-dashoffset:100}}{s-st*.57:.2f}%{{opacity:.9;stroke-dashoffset:100}}{s:.2f}%{{opacity:.9;stroke-dashoffset:0}}{s+14:.2f}%,100%{{opacity:0;stroke-dashoffset:0}}}}\n'; px,py=X[seq[k-1]][1:]; pas+=f'<path class="ps p{k}" pathLength="100" d="M{px} {py}L{x} {y}"/>'
tch={}
for k,i in enumerate(seq): tch.setdefault(i,[]).append(k*st)
for i,ts in tch.items():
    fr=''.join((f'{t-1:.2f}%{{transform:scale(1)}}' if t else '')+f'{t+.8:.2f}%{{transform:scale(1.350)}}{t+4:.2f}%{{transform:scale(1)}}' for t in ts)
    css+=f'.m{i}{{animation:m{i} {T2}s infinite}}@keyframes m{i}{{{fr}}}\n'
e=(len(seq)-1)*st+st*.42
marks=''.join(f'<g transform="translate({x} {y})"><g class="m{i}"><circle r="17" fill="#ffc904" stroke="#15181f" stroke-width="2.500"/><text y="6" font-size="16" fill="#15181f">{[1,2,4,5,3,8,6,10,7,9,11][i]}</text></g><text y="38" font-size="20" class="nm">{n}</text></g>' for i,(n,x,y) in enumerate(X))
b=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 380" role="img" aria-labelledby="t"><title id="t">Starting XI: the most-starred open-source repos I have merged fixes into: {', '.join(x[0] for x in X)}</title>
<defs><clipPath id="frame"><rect width="960" height="380" rx="14"/></clipPath><radialGradient id="v" cx=".5" cy=".5" r=".75"><stop offset=".5" stop-opacity="0"/><stop offset="1" stop-opacity=".45"/></radialGradient></defs>
<style>.ps{{stroke-dasharray:100 200;opacity:0}}.nm{{paint-order:stroke;stroke:#0d3f20;stroke-width:5px;stroke-linejoin:round}}
.bl{{transform:translate(99px,177px);animation:bl {T2}s linear infinite}}@keyframes bl{{{kb}{e:.2f}%{{animation-timing-function:ease-in}}{e+3:.2f}%,93%{{transform:translate(938px,168px);opacity:1}}95%{{transform:translate(938px,168px);opacity:0}}95.100%{{transform:translate(99px,177px);opacity:0}}98%,100%{{transform:translate(99px,177px);opacity:1}}}}
.gn{{opacity:0;animation:gn {T2}s infinite}}@keyframes gn{{0%,{e+2.9:.2f}%{{opacity:0}}{e+3.2:.2f}%{{opacity:.8}}96%,100%{{opacity:0}}}}
{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<g clip-path="url(#frame)"><rect width="960" height="380" fill="#16592d"/>{''.join(f'<rect x="{i*120}" width="60" height="380" fill="#fff" opacity=".045"/>' for i in range(8))}<rect width="960" height="380" fill="url(#v)"/>
<rect class="gn" x="924" y="140" width="36" height="100" fill="#ffc904"/>
<g stroke="#fff" stroke-opacity=".5" stroke-width="2.200" fill="none"><rect x="24" y="16" width="900" height="348"/><path d="M590 16V364M24 90H150V290H24M924 90H798V290H924M24 140H70V240H24M924 140H878V240H924M924 150H946V230H924M24 150H2V230H24"/><circle cx="590" cy="190" r="58"/></g>
<g stroke="#ffe48a" stroke-width="3" fill="none">{pas}</g>
<g font-family="{F}" font-weight="700" fill="#fff" text-anchor="middle">{marks}</g>
<g class="bl"><g transform="scale(.58)">{ball.replace('url(#bs)','none')}</g></g></g></svg>'''
open('assets/starting-xi.svg','w').write(b)
