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
# ---------- banner: penalty shootout, Bugs FC vs Nurlan in goal ----------
T=15; KS=5  # loop length and seconds per penalty
def P(k,t): return f'{(k*KS+t)/T*100:.2f}%'
def frames(rows):  # rows: (k, t, css) -> keyframe body
    return ''.join(f'{P(k,t)}{{{c}}}' for k,t,c in rows)
conf=''.join(f'<rect x="{R.randint(560,950)}" y="-12" width="{R.choice([6,8])}" height="{R.choice([10,13])}" rx="1" fill="{R.choice(["#ffc904","#fff","#ffc904","#111","#ffe48a"])}" class="cf" style="--x:{R.randint(-70,70)}px;--y:{R.randint(120,400)}px;--r:{R.randint(300,1100)}deg;animation-delay:{R.random()*.6:.2f}s"/>' for _ in range(44))
GX0,GX1,GY0,GY1=560,880,140,250
net=''.join(f'M{x} {GY0}V{GY1}' for x in range(GX0+12,GX1,12))+''.join(f'M{GX0} {y}H{GX1}' for y in range(GY0+11,GY1,11))
stripes=''.join(f'<path d="M{480+(x-480)*.55:.0f} 212L{480+(x+120-480)*.55:.0f} 212L{480+(x+120-480)*1.9:.0f} 400L{480+(x-480)*1.9:.0f} 400z" fill="#fff" opacity=".055"/>' for x in range(-480,1500,240))
PW=194
board=lambda t,bg,fg:''.join(f'<rect x="{x}" y="188" width="{PW-2}" height="22" fill="{bg[k%2]}"/><text x="{x+PW/2-1}" y="204" text-anchor="middle" fill="{fg}">{t[k%len(t)]}</text>' for k,x in enumerate(range(0,PW*10,PW)))
def bug():  # seen from behind: red kit, number 404, antennae, two spare arms
    leg=lambda s:f'<path d="M{9*s} -40L{11*s} -14" stroke="#2b1d1d" stroke-width="8"/><path d="M{11*s} -15L{11*s} -4" stroke="#b3261e" stroke-width="8"/><path d="M{11*s} -2h{4*s}" stroke="#111" stroke-width="7"/>'
    ant=lambda s:f'<g class="an{"L" if s<0 else "R"}"><path d="M{5*s} -110Q{14*s} -128 {22*s} -134" stroke="#2b1d1d" stroke-width="3.500" fill="none"/><circle cx="{22*s}" cy="-134" r="5" fill="#9be15d"/></g>'
    arms=''.join(f'<path d="M{s*22} {y}L{s*38} {y+d}" stroke="#2b1d1d" stroke-width="5"/>' for s in (-1,1) for y,d in ((-80,12),(-62,14)))
    return f'''<g stroke-linecap="round">{leg(-1)}<g class="bk">{leg(1)}</g>{arms}</g><path d="M-19 -50H19L20 -32H-20z" fill="#7d1712"/><ellipse cy="-70" rx="25" ry="27" fill="#b3261e"/><text y="-60" text-anchor="middle" font-family="{F}" font-weight="900" font-size="18" fill="#fff">404</text><g stroke-linecap="round">{ant(-1)}{ant(1)}</g><circle cy="-100" r="15" fill="#2b1d1d"/>'''
spot,mid='translate(660px,372px) scale(1)',None
def tr(x,y,s): return f'transform:translate({x}px,{y}px) scale({s})'
b0=tr(660,372,1)
ball_rows=[(0,0,b0+';opacity:1'),
 (0,1.4,b0+';opacity:1'),(0,1.95,tr(578,160,.45)+';opacity:1'),(0,2.45,tr(498,104,.38)+';opacity:1'),(0,2.6,tr(490,100,.38)+';opacity:0'),(0,4.6,b0+';opacity:0'),
 (1,0,b0+';opacity:1'),(1,1.4,b0+';opacity:1'),(1,1.95,tr(866,176,.45)+';opacity:1;animation-timing-function:ease-out'),(1,2.5,tr(946,296,.5)+';opacity:1'),(1,2.6,tr(950,300,.5)+';opacity:0'),(1,4.6,b0+';opacity:0'),
 (2,0,b0+';opacity:1'),(2,1.4,b0+';opacity:1;animation-timing-function:cubic-bezier(.1,.7,.3,1)'),(2,3.6,tr(708,300,.72)+';opacity:1'),(2,4.7,tr(708,300,.72)+';opacity:1'),(2,4.8,tr(708,300,.72)+';opacity:0'),(2,4.85,b0+';opacity:0')]
ballk=frames(ball_rows)+'100%{'+b0+';opacity:1}'
spinr=frames([(0,1.4,'transform:rotate(0)'),(0,2.6,'transform:rotate(-900deg)'),(1,1.4,'transform:rotate(0)'),(1,2.6,'transform:rotate(800deg)'),(2,1.4,'transform:rotate(0)'),(2,3.6,'transform:rotate(300deg)')])+'100%{transform:rotate(300deg)}'
idle=lambda k:[(k,0,'transform:none'),(k,.8,'transform:translateX(5px)'),(k,1.1,'transform:translateX(-5px)'),(k,1.4,'transform:none')]
gk=idle(0)+[(0,1.5,'transform:none;animation-timing-function:ease-out'),(0,1.95,'transform:translate(-42px,-46px) rotate(-74deg);animation-timing-function:ease-in'),(0,2.5,'transform:translate(-56px,-4px) rotate(-90deg)'),(0,3.7,'transform:translate(-56px,-4px) rotate(-90deg)'),(0,4.3,'transform:none')]
gk+=idle(1)+[(1,1.6,'transform:translate(-14px,-8px)'),(1,1.85,'transform:none')]
gk+=idle(2)+[(2,3.6,'transform:none'),(2,3.8,'transform:translateY(-18px)'),(2,4,'transform:none'),(2,4.2,'transform:translateY(-18px)'),(2,4.4,'transform:none')]
gkk=frames(gk)+'100%{transform:none}'
arm=lambda a:frames([(0,0,f'transform:rotate({a*35}deg)'),(0,1.5,f'transform:rotate({a*35}deg)'),(0,1.9,f'transform:rotate({a*165}deg)'),(0,3.7,f'transform:rotate({a*165}deg)'),(0,4.3,f'transform:rotate({a*35}deg)'),
 (1,2.1,f'transform:rotate({a*35}deg)'),(1,2.4,f'transform:rotate({a*95}deg)'),(1,3.6,f'transform:rotate({a*95}deg)'),(1,4,f'transform:rotate({a*35}deg)'),
 (2,3.5,f'transform:rotate({a*35}deg)'),(2,3.7,f'transform:rotate({a*160}deg)'),(2,4.8,f'transform:rotate({a*160}deg)')])+f'100%{{transform:rotate({a*35}deg)}}'
run=''.join(frames([(k,0,'transform:translate(-36px,12px)'),(k,.4,'transform:translate(-36px,12px);animation-timing-function:ease-in'),(k,1.25,'transform:none'),(k,4.5,'transform:none'),(k,4.9,'transform:translate(-36px,12px)')]) for k in range(3))+'100%{transform:translate(-36px,12px)}'
kick=''.join(frames([(k,1.1,'transform:none'),(k,1.25,'transform:rotate(28deg)'),(k,1.4,'transform:rotate(-50deg)'),(k,1.75,'transform:none')]) for k in range(3))
droop=lambda a:''.join(frames([(k,2.1,'transform:none'),(k,2.5,f'transform:rotate({a*70}deg)'),(k,4.3,f'transform:rotate({a*70}deg)'),(k,4.7,'transform:none')]) for k in range(3))
post=frames([(1,1.94,'transform:none'),(1,2.0,'transform:translateX(5px)'),(1,2.08,'transform:translateX(-4px)'),(1,2.16,'transform:translateX(3px)'),(1,2.26,'transform:translateX(-2px)'),(1,2.36,'transform:none')])
lt=lambda k:f'.lt{k}{{transform:translateX(-480px);animation:lt{k} {T}s infinite}}@keyframes lt{k}{{0%,{P(k,2.1)}{{transform:translateX(-480px);animation-timing-function:cubic-bezier(.2,.8,.2,1)}}{P(k,2.5)},{P(k,4.3)}{{transform:none;animation-timing-function:ease-in}}{P(k,4.6)},100%{{transform:translateX(-480px)}}}}'
mk=lambda k:f'.mk{k}{{opacity:0;animation:mk{k} {T}s step-end infinite}}@keyframes mk{k}{{0%{{opacity:0}}{P(k,2.1)}{{opacity:1}}{P(2,4.85)},100%{{opacity:0}}}}'
END=float(P(2,2.2)[:-1])
caps=[('SAVED','NullPointerException','keeper got a glove to it'),('POST!','Off-by-one error','missed by exactly one'),('SHORT','Works on my machine',"never made it to production")]
cap=''.join(f'<g class="lt{k}"><rect x="48" y="306" width="104" height="46" fill="#ffc904"/><text x="100" y="338" text-anchor="middle" font-family="{F}" font-weight="900" font-size="23" fill="#15181f">{a}</text><rect x="152" y="306" width="262" height="46" fill="#0b0f1a" fill-opacity=".93"/><rect x="152" y="349" width="262" height="3" fill="#ffc904"/><text x="166" y="327" font-family="{F}" font-weight="800" font-size="17" fill="#fff">{b}</text><text x="166" y="343" font-family="{M}" font-weight="700" font-size="12" fill="#9aa3b5">{c}</text></g>' for k,(a,b,c) in enumerate(caps))
marks=''.join(f'<circle cx="{x}" cy="39" r="9" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="2"/><g class="mk{k}"><circle cx="{x}" cy="39" r="10" fill="#ff3b30"/><path d="M{x-4} 35l8 8m0-8l-8 8" stroke="#fff" stroke-width="2.600" stroke-linecap="round"/></g>' for k,x in enumerate((112,138,164)))
a=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 400" role="img" aria-labelledby="t d"><title id="t">Nurlan Mammadli</title><desc id="d">A penalty shootout against Bugs FC with Nurlan in goal. NullPointerException is saved, an off-by-one error hits the post, and works-on-my-machine rolls to a stop before the line. Clean sheet.</desc>
<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#060912"/><stop offset="1" stop-color="#16203a"/></linearGradient>
<linearGradient id="grass" x2="0" y2="1"><stop stop-color="#1d6b35"/><stop offset="1" stop-color="#0f4a24"/></linearGradient>
<linearGradient id="shade"><stop stop-color="#05080f" stop-opacity=".93"/><stop offset=".6" stop-color="#05080f" stop-opacity=".78"/><stop offset="1" stop-color="#05080f" stop-opacity="0"/></linearGradient>
<linearGradient id="dim" x2="0" y2="1"><stop stop-color="#05080f" stop-opacity=".72"/><stop offset="1" stop-color="#05080f" stop-opacity=".4"/></linearGradient>
<radialGradient id="lamp"><stop stop-color="#fffbe6" stop-opacity=".8"/><stop offset=".2" stop-color="#fff6cf" stop-opacity=".3"/><stop offset="1" stop-color="#fff6cf" stop-opacity="0"/></radialGradient>
<radialGradient id="bs" cx=".35" cy=".3" r=".8"><stop offset=".5" stop-opacity="0"/><stop offset="1" stop-opacity=".45"/></radialGradient>
<clipPath id="frame"><rect width="960" height="400" rx="14"/></clipPath></defs>
<style>
.glow{{opacity:.85}}
.c1{{animation:cr .42s ease-in-out infinite alternate}}.c2{{animation:cr .55s ease-in-out infinite alternate}}.c3{{animation:cr .7s ease-in-out infinite alternate}}@keyframes cr{{to{{transform:translateY(-4px)}}}}
.fl{{opacity:0;animation:fl0 {T}s step-end infinite}}.f1{{animation-name:fl1}}.f2{{animation-name:fl2}}.f3{{animation-name:fl3}}
@keyframes fl0{{0%{{opacity:0}}{P(0,2)}{{opacity:1}}{P(0,2.08)}{{opacity:0}}{P(2,3.8)}{{opacity:1}}{P(2,3.9)},100%{{opacity:0}}}}
@keyframes fl1{{0%{{opacity:0}}{P(1,2.1)}{{opacity:1}}{P(1,2.2)}{{opacity:0}}{P(2,4)}{{opacity:1}}{P(2,4.1)},100%{{opacity:0}}}}
@keyframes fl2{{0%{{opacity:0}}{P(0,2.3)}{{opacity:1}}{P(0,2.4)}{{opacity:0}}{P(2,4.3)}{{opacity:1}}{P(2,4.4)},100%{{opacity:0}}}}
@keyframes fl3{{0%{{opacity:0}}{P(1,2.4)}{{opacity:1}}{P(1,2.5)}{{opacity:0}}{P(2,4.5)}{{opacity:1}}{P(2,4.6)},100%{{opacity:0}}}}
.led{{animation:led 26s linear infinite}}@keyframes led{{to{{transform:translateX(-776px)}}}}
.b0{{animation:b0 {T}s step-end infinite}}@keyframes b0{{0%{{opacity:1}}{END:.2f}%{{opacity:0}}98%,100%{{opacity:1}}}}
.b1{{opacity:0;animation:b1 {T}s step-end infinite}}@keyframes b1{{0%{{opacity:0}}{END:.2f}%{{opacity:1}}98%,100%{{opacity:0}}}}
.ball{{transform:translate(660px,372px);animation:ball {T}s linear infinite}}@keyframes ball{{{ballk}}}
.spin{{animation:sp {T}s linear infinite}}@keyframes sp{{{spinr}}}
.gk{{animation:gk {T}s ease-in-out infinite}}@keyframes gk{{{gkk}}}
.gL{{transform-origin:-14px -74px;animation:gL {T}s infinite}}.gR{{transform-origin:14px -74px;animation:gR {T}s infinite}}@keyframes gL{{{arm(1)}}}@keyframes gR{{{arm(-1)}}}
.run{{animation:run {T}s infinite}}@keyframes run{{{run}}}
.bk{{transform-origin:9px -40px;animation:bk {T}s infinite}}@keyframes bk{{0%{{transform:none}}{kick}100%{{transform:none}}}}
.anL{{transform-origin:-5px -110px;animation:aL {T}s infinite}}.anR{{transform-origin:5px -110px;animation:aR {T}s infinite}}@keyframes aL{{0%{{transform:none}}{droop(-1)}100%{{transform:none}}}}@keyframes aR{{0%{{transform:none}}{droop(1)}100%{{transform:none}}}}
.post{{animation:po {T}s infinite}}@keyframes po{{0%{{transform:none}}{post}100%{{transform:none}}}}
{lt(0)}{lt(1)}{lt(2)}{mk(0)}{mk(1)}{mk(2)}
.cf{{opacity:0;transform-box:fill-box;transform-origin:center;animation:cf {T}s linear infinite}}@keyframes cf{{0%,{END:.2f}%{{opacity:0;transform:translate(0,0)}}{END+.4:.2f}%{{opacity:1}}95%{{opacity:1}}98%,100%{{opacity:0;transform:translate(var(--x),var(--y)) rotate(var(--r))}}}}
.cut{{opacity:0;animation:ct {T}s linear infinite}}@keyframes ct{{0%{{opacity:1}}3%,96%{{opacity:0}}99.500%,100%{{opacity:1}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<g clip-path="url(#frame)"><rect width="960" height="400" fill="url(#sky)"/>
<path d="M0 58Q480 34 960 58V190H0z" fill="#10172a"/>{crowd}<rect y="40" width="960" height="150" fill="url(#dim)"/><g fill="#fff">{flash}</g>
{lamp(545)}{lamp(905)}
<rect y="186" width="960" height="26" fill="#0b0d13"/><g font-family="{F}" font-weight="800" font-size="14" letter-spacing="1.600"><g class="led"><g class="b0">{board(['PICKUP UCF','OPEN SOURCE','QAYCHI','SCHEMA SENTINEL'],['#111827','#0d1220'],'#ffc904')}</g><g class="b1">{board(['CLEAN SHEET','BUGS: 0'],['#ffc904','#f2bb00'],'#111')}</g></g></g>
<rect y="212" width="960" height="188" fill="url(#grass)"/>{stripes}
<g stroke="#fff" stroke-opacity=".6" stroke-width="2.200" fill="none"><path d="M0 250H960M520 250L496 290H944L920 250"/></g><ellipse cx="660" cy="374" rx="9" ry="3" fill="#fff" opacity=".7"/>
<path d="{net}" stroke="#fff" stroke-opacity=".3" stroke-width=".9" fill="none"/>
<path d="M{GX0} {GY1}V{GY0}H{GX1}" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><g class="post"><path d="M{GX1} {GY0}V{GY1}" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>
<g fill="#000" opacity=".28"><ellipse cx="720" cy="252" rx="26" ry="4"/></g>
<g transform="translate(720 250) scale(.95)"><g class="gk">{player('#ffc904','#15181f','#ffc904','10','#15181f',arms='g')}</g></g>
<rect width="520" height="400" fill="url(#shade)"/>
<g class="ball"><g class="spin">{ball}</g></g>
<g transform="translate(612 396) scale(1.150)"><g class="run"><ellipse rx="26" ry="4" opacity=".28"/>{bug()}</g></g>
{conf}<rect class="cut" x="0" width="960" height="400" fill="#05080f"/>
<g font-family="{F}" font-weight="800" font-size="76" letter-spacing="-1.800" fill="#fff"><text x="48" y="144">Nurlan</text><text x="48" y="222">Mammadli</text></g>
<g font-family="{M}" font-weight="700" font-size="16" letter-spacing=".4" fill="#ffc904"><text x="52" y="268">#10 · KEEPING BUGS OUT OF PROD</text></g>
<g font-family="{F}" font-weight="800" font-size="16" text-anchor="middle"><rect x="24" y="22" width="294" height="34" rx="6" fill="#0b0f1a" fill-opacity=".9" stroke="#fff" stroke-opacity=".12"/><path d="M30 22h58v34H30a6 6 0 0 1-6-6V28a6 6 0 0 1 6-6z" fill="#b3261e"/><text x="56" y="45" fill="#fff">BUGS</text>{marks}<text x="205" y="44" font-family="{M}" font-size="11" fill="#9aa3b5" letter-spacing="1">PENS</text><path d="M238 22h74a6 6 0 0 1 6 6v22a6 6 0 0 1-6 6h-74z" fill="#ffc904"/><text x="278" y="45" fill="#15181f">NUR</text></g>
{cap}
</g></svg>'''
open('assets/penalty-shootout.svg','w').write(a)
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
