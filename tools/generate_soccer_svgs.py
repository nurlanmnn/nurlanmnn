import random,math
F="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
M="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
T=12; R=random.Random(9)
def player(shirt,shorts,sock,num='',nc='#111',arms='',kick='',skin='#c98f63',hair='#1a1410'):
    leg=lambda s:f'<path d="M{7*s} -30L{8*s} -14" stroke="{skin}" stroke-width="8"/><path d="M{8*s} -15L{8*s} -3" stroke="{sock}" stroke-width="7.500"/><path d="M{8*s} -1h{3*s}" stroke="#f4f4f4" stroke-width="6"/>'
    arm=lambda s:f'<g class="{arms}{"L" if s<0 else "R"}"><path d="M{14*s} -74L{19*s} -62" stroke="{shirt}" stroke-width="8"/><path d="M{19*s} -62L{21*s} -47" stroke="{skin}" stroke-width="6"/></g>'
    return f'''<g stroke-linecap="round" fill="none">{leg(-1)}<g class="{kick}">{leg(1)}</g>{arm(-1)}{arm(1)}</g><path d="M-14 -45H14L15 -25H1.500L0 -32L-1.500 -25H-15z" fill="{shorts}"/><path d="M-16 -77Q0 -85 16 -77L13 -43H-13z" fill="{shirt}"/><rect x="-4" y="-87" width="8" height="8" fill="{skin}"/><circle cy="-93" r="9" fill="{skin}"/><path d="M-9.500 -92a9.500 9.500 0 0 1 19 0q-2 6-9.500 6t-9.500-6z" fill="{hair}"/>'''+(f'<text y="-54" text-anchor="middle" font-family="{F}" font-weight="800" font-size="19" fill="{nc}">{num}</text>' if num else '')
# ball flight
P=[(520,350),(540,120),(800,40),(861,160)]
def bz(t): return tuple(sum(c*p[k] for c,p in zip(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3),P)) for k in (0,1))
L=[0]; N=400
for i in range(N): a,b=bz(i/N),bz((i+1)/N); L.append(L[-1]+math.dist(a,b))
S0,S1=20,34
bk=dk=''
for i in range(15):
    u=i/14; t=1-(1-u)**1.45; x,y=bz(t); pc=S0+(S1-S0)*u; sc=1-.58*t
    bk+=f'{pc:.2f}%{{transform:translate({x:.1f}px,{y:.1f}px) scale({sc:.3f})}}'
    dk+=f'{pc:.2f}%{{stroke-dashoffset:{100-100*L[round(t*N)]/L[-1]:.2f}}}'
pth='M{} {}C{} {} {} {} {} {}'.format(*[v for p in P for v in p])
# crowd
cols=['#ffc904','#e8e8ec','#9aa3b5','#c8472f','#5c6f95','#d9b98c']; crowd=''
for row in range(7):
    y=66+row*17
    for x in range(-4,966,13):
        c=R.choice(cols); crowd+=f'<circle cx="{x+R.randint(-3,3)}" cy="{y+R.randint(-2,2)}" r="4.600" fill="{c}"'+(f' class="c{R.randint(1,3)}"' if R.random()<.5 else '')+'/>'
flash=''.join(f'<circle cx="{R.randint(10,950)}" cy="{R.randint(62,170)}" r="{R.choice([2.5,3.5,5])}" class="fl f{i%4}"/>' for i in range(30))
conf=''.join(f'<rect x="{R.randint(590,950)}" y="-12" width="{R.choice([6,8])}" height="{R.choice([10,13])}" rx="1" fill="{R.choice(["#ffc904","#fff","#ffc904","#111","#ffe48a"])}" class="cf" style="--x:{R.randint(-70,70)}px;--y:{R.randint(120,400)}px;--r:{R.randint(300,1100)}deg;animation-delay:{R.random()*.8:.2f}s"/>' for _ in range(44))
GX0,GX1,GY0,GY1=650,880,140,238
net=''.join(f'M{x} {GY0}L{GX0+14+(x-GX0)*(GX1-GX0-28)/(GX1-GX0):.0f} {GY1-10}' for x in range(GX0,GX1+1,12))+''.join(f'M{GX0} {y}H{GX1}' for y in range(GY0,GY1,11))
stripes=''.join(f'<path d="M{480+(x-480)*.55:.0f} 212L{480+(x+120-480)*.55:.0f} 212L{480+(x+120-480)*1.9:.0f} 400L{480+(x-480)*1.9:.0f} 400z" fill="#fff" opacity=".055"/>' for x in range(-480,1500,240))
wall=''.join(f'<g transform="translate({x} 290) scale(.66)"><g class="j{i%2}">{player("#b3261e","#7d1712","#b3261e",skin=s)}</g></g>' for i,(x,s) in enumerate([(612,'#8d5a3b'),(635,'#e0ac86'),(658,'#c98f63'),(681,'#6f452c')]))
PW=194
board=lambda t,bg,fg:''.join(f'<rect x="{x}" y="188" width="{PW-2}" height="22" fill="{bg[k%2]}"/><text x="{x+PW/2-1}" y="204" text-anchor="middle" fill="{fg}">{t[k%len(t)]}</text>' for k,x in enumerate(range(0,PW*10,PW)))
def lamp(x): return f'<path d="M{x} 70V22" stroke="#2a3350" stroke-width="5"/><rect x="{x-34}" y="8" width="68" height="24" rx="3" fill="#2a3350"/>'+''.join(f'<circle cx="{x-24+i*16}" cy="{14+j*11}" r="4.200" fill="#fffbe6"/>' for i in range(4) for j in range(2))+f'<circle cx="{x}" cy="20" r="120" fill="url(#lamp)" class="glow"/>'
ball='<circle r="17" fill="#fff"/><g fill="#15181f"><path d="M0-6.500L6.200-2L3.800 5.300H-3.800L-6.200-2z"/><path d="M0-17a17 17 0 0 1 6 1.100L0-11.500L-6-15.900A17 17 0 0 1 0-17zM16.200-5.200a17 17 0 0 1 .3 8.700L11.500-1.500zM-16.200-5.200a17 17 0 0 0-.3 8.700L-11.500-1.500zM11.500 12.500A17 17 0 0 1 4.500 16.400L6.500 9.500zM-11.500 12.500A17 17 0 0 0-4.500 16.400L-6.500 9.500z"/></g><circle r="17" fill="url(#bs)"/>'
a=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 400" role="img" aria-labelledby="t d"><title id="t">Nurlan Mammadli</title><desc id="d">A stoppage-time free kick curls over the wall into the top corner. Final score: Nurlan 3, Bugs 2</desc>
<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#060912"/><stop offset="1" stop-color="#16203a"/></linearGradient>
<linearGradient id="grass" x2="0" y2="1"><stop stop-color="#1d6b35"/><stop offset="1" stop-color="#0f4a24"/></linearGradient>
<linearGradient id="shade"><stop stop-color="#05080f" stop-opacity=".93"/><stop offset=".6" stop-color="#05080f" stop-opacity=".78"/><stop offset="1" stop-color="#05080f" stop-opacity="0"/></linearGradient>
<linearGradient id="dim" x2="0" y2="1"><stop stop-color="#05080f" stop-opacity=".72"/><stop offset="1" stop-color="#05080f" stop-opacity=".4"/></linearGradient>
<radialGradient id="lamp"><stop stop-color="#fffbe6" stop-opacity=".8"/><stop offset=".2" stop-color="#fff6cf" stop-opacity=".3"/><stop offset="1" stop-color="#fff6cf" stop-opacity="0"/></radialGradient>
<radialGradient id="bs" cx=".35" cy=".3" r=".8"><stop offset=".5" stop-opacity="0"/><stop offset="1" stop-opacity=".45"/></radialGradient>
<linearGradient id="tr" gradientUnits="userSpaceOnUse" x1="520" y1="0" x2="861" y2="0"><stop stop-color="#ffc904" stop-opacity=".1"/><stop offset="1" stop-color="#fff3c0"/></linearGradient>
<clipPath id="frame"><rect width="960" height="400" rx="14"/></clipPath></defs>
<style>
.glow{{animation:gl {T}s infinite}}@keyframes gl{{0%,34%{{opacity:.75}}36%{{opacity:1.400}}40%{{opacity:.6}}44%,70%{{opacity:1}}100%{{opacity:.75}}}}
.c1{{animation:cr .42s ease-in-out infinite alternate}}.c2{{animation:cr .55s ease-in-out infinite alternate}}.c3{{animation:cr .7s ease-in-out infinite alternate}}@keyframes cr{{to{{transform:translateY(-4px)}}}}
.fl{{opacity:0;animation:fl0 {T}s step-end infinite}}.f1{{animation-name:fl1}}.f2{{animation-name:fl2}}.f3{{animation-name:fl3}}
@keyframes fl0{{0%{{opacity:0}}17%{{opacity:1}}17.600%{{opacity:0}}35%{{opacity:1}}35.700%{{opacity:0}}43%{{opacity:1}}43.700%,100%{{opacity:0}}}}
@keyframes fl1{{0%{{opacity:0}}20%{{opacity:1}}20.600%{{opacity:0}}37%{{opacity:1}}37.700%{{opacity:0}}48%{{opacity:1}}48.700%,100%{{opacity:0}}}}
@keyframes fl2{{0%{{opacity:0}}22%{{opacity:1}}22.600%{{opacity:0}}39%{{opacity:1}}39.700%{{opacity:0}}54%{{opacity:1}}54.700%,100%{{opacity:0}}}}
@keyframes fl3{{0%{{opacity:0}}26%{{opacity:1}}26.600%{{opacity:0}}41%{{opacity:1}}41.700%{{opacity:0}}60%{{opacity:1}}60.700%,100%{{opacity:0}}}}
.led{{animation:led 26s linear infinite}}@keyframes led{{to{{transform:translateX(-776px)}}}}
.b0{{animation:b0 {T}s step-end infinite}}@keyframes b0{{0%{{opacity:1}}34%{{opacity:0}}78%,100%{{opacity:1}}}}
.b1{{opacity:0;animation:b1 {T}s step-end infinite}}@keyframes b1{{0%{{opacity:0}}34%{{opacity:1}}78%,100%{{opacity:0}}}}
.ball{{transform:translate(520px,350px);animation:ball {T}s linear infinite}}@keyframes ball{{0%{{transform:translate(520px,350px) scale(1)}}{bk}36%{{transform:translate(866px,163px) scale(.42);animation-timing-function:ease-in}}40%{{transform:translate(862px,230px) scale(.42);animation-timing-function:ease-out}}42.500%{{transform:translate(856px,214px) scale(.42);animation-timing-function:ease-in}}45%,100%{{transform:translate(850px,230px) scale(.42)}}}}
.bsh{{animation:bh {T}s step-end infinite}}@keyframes bh{{0%{{opacity:1}}20%,100%{{opacity:0}}}}
.spin{{animation:sp {T}s linear infinite}}@keyframes sp{{0%,20%{{transform:rotate(0)}}34%{{transform:rotate(1080deg)}}45%,100%{{transform:rotate(1170deg)}}}}
.draw{{stroke-dasharray:100 200;stroke-dashoffset:100;animation:dr {T}s linear infinite}}@keyframes dr{{0%{{stroke-dashoffset:100}}{dk}100%{{stroke-dashoffset:0}}}}
.trail{{animation:tf {T}s linear infinite}}@keyframes tf{{0%,19.900%{{opacity:0}}20%,42%{{opacity:1}}62%,100%{{opacity:0}}}}
.run{{animation:run {T}s infinite}}@keyframes run{{0%,9%{{transform:translate(-64px,22px);animation-timing-function:ease-in}}19%,38%{{transform:translate(0,0)}}41%{{transform:translate(0,-20px)}}44%{{transform:translate(0,0)}}47%{{transform:translate(0,-20px)}}50%{{transform:translate(0,0)}}53%{{transform:translate(0,-14px)}}56%,100%{{transform:translate(0,0)}}}}
.step{{animation:st {T}s infinite}}@keyframes st{{0%,9%,19%,100%{{transform:rotate(0)}}11%,15%{{transform:rotate(-4deg) translateY(-4px)}}13%,17%{{transform:rotate(4deg)}}}}
.kick{{transform-origin:7px -32px;animation:kk {T}s infinite}}@keyframes kk{{0%,15%{{transform:rotate(0)}}18%{{transform:rotate(24deg)}}20%{{transform:rotate(-38deg)}}22%{{transform:rotate(-58deg)}}27%,100%{{transform:rotate(0)}}}}
.aL{{transform-origin:-14px -74px;animation:aL {T}s infinite}}.aR{{transform-origin:14px -74px;animation:aR {T}s infinite}}
@keyframes aL{{0%,15%{{transform:rotate(0)}}20%{{transform:rotate(48deg)}}28%,34%{{transform:rotate(8deg)}}38%,88%{{transform:rotate(142deg)}}100%{{transform:rotate(0)}}}}
@keyframes aR{{0%,34%{{transform:rotate(0)}}38%,88%{{transform:rotate(-142deg)}}100%{{transform:rotate(0)}}}}
.j0,.j1{{animation:jp {T}s infinite}}.j1{{animation-name:jq}}@keyframes jp{{0%,21%{{transform:translateY(0);animation-timing-function:ease-out}}24.500%{{transform:translateY(-24px);animation-timing-function:ease-in}}28%,100%{{transform:translateY(0)}}}}@keyframes jq{{0%,21.500%{{transform:translateY(0);animation-timing-function:ease-out}}25%{{transform:translateY(-18px);animation-timing-function:ease-in}}28.500%,100%{{transform:translateY(0)}}}}
.gk{{animation:gk {T}s infinite}}@keyframes gk{{0%,12%{{transform:translate(0,0)}}16%{{transform:translate(6px,0)}}20%{{transform:translate(-4px,0)}}23%{{transform:translate(0,0);animation-timing-function:ease-out}}29%{{transform:translate(-30px,-24px) rotate(-52deg);animation-timing-function:ease-in}}34%,100%{{transform:translate(-58px,-6px) rotate(-86deg)}}}}
.gL{{transform-origin:-14px -74px;animation:gL {T}s infinite}}.gR{{transform-origin:14px -74px;animation:gR {T}s infinite}}@keyframes gL{{0%,23%{{transform:rotate(38deg)}}29%,100%{{transform:rotate(165deg)}}}}@keyframes gR{{0%,23%{{transform:rotate(-38deg)}}29%,100%{{transform:rotate(-165deg)}}}}
.net{{transform-origin:650px 238px;animation:nt {T}s ease-out infinite}}@keyframes nt{{0%,34%{{transform:none}}35.500%{{transform:scale(1.050,1.070) skewX(-2deg)}}38%{{transform:scale(.985,.980)}}40.500%{{transform:scale(1.018,1.020)}}44%,100%{{transform:none}}}}
.rip{{opacity:0;transform-origin:861px 160px;animation:rp {T}s ease-out infinite}}@keyframes rp{{0%,33.900%{{opacity:0;transform:scale(.2)}}34%{{opacity:1;transform:scale(.2)}}42%,100%{{opacity:0;transform:scale(3.500)}}}}
.cf{{opacity:0;transform-box:fill-box;transform-origin:center;animation:cf {T}s linear infinite}}@keyframes cf{{0%,34.500%{{opacity:0;transform:translate(0,0)}}35%{{opacity:1}}82%{{opacity:1}}90%,100%{{opacity:0;transform:translate(var(--x),var(--y)) rotate(var(--r))}}}}
.s3{{opacity:0;animation:b1x {T}s step-end infinite}}.s2{{animation:b0x {T}s step-end infinite}}@keyframes b1x{{0%{{opacity:0}}35%,97%{{opacity:1}}100%{{opacity:0}}}}@keyframes b0x{{0%{{opacity:1}}35%,97%{{opacity:0}}100%{{opacity:1}}}}
.pop{{transform-origin:176px 282px;animation:pp {T}s ease-out infinite}}@keyframes pp{{0%,34.500%{{transform:scale(1)}}37%{{transform:scale(1.120)}}41%,100%{{transform:scale(1)}}}}
.cam{{transform-origin:790px 200px;animation:cam {T}s ease-in-out infinite}}@keyframes cam{{0%,12%{{transform:scale(1)}}33%,66%{{transform:scale(1.09)}}80%,100%{{transform:scale(1)}}}}
.fls{{opacity:0;animation:fs {T}s ease-out infinite}}@keyframes fs{{0%,34.800%{{opacity:0}}35%{{opacity:.95}}39%,100%{{opacity:0}}}}
.lt{{transform:translateX(-480px);animation:lt {T}s infinite}}@keyframes lt{{0%,37%{{transform:translateX(-480px);animation-timing-function:cubic-bezier(.2,.8,.2,1)}}41%,85%{{transform:translateX(0);animation-timing-function:ease-in}}88%,100%{{transform:translateX(-480px)}}}}
.ltw{{transform:scaleX(0);transform-origin:152px 0;animation:lw {T}s infinite}}@keyframes lw{{0%,39%{{transform:scaleX(0);animation-timing-function:cubic-bezier(.2,.8,.2,1)}}43%,100%{{transform:scaleX(1)}}}}
.dot{{animation:dt 1.2s step-end infinite}}@keyframes dt{{50%{{opacity:.25}}}}
.cut{{opacity:0;animation:ct {T}s linear infinite}}@keyframes ct{{0%{{opacity:1}}4%,94%{{opacity:0}}99%,100%{{opacity:1}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<g clip-path="url(#frame)"><rect width="960" height="400" fill="url(#sky)"/>
<g class="cam"><path d="M0 58Q480 34 960 58V190H0z" fill="#10172a"/>{crowd}<rect y="40" width="960" height="150" fill="url(#dim)"/><g fill="#fff">{flash}</g>
{lamp(545)}{lamp(905)}
<rect y="186" width="960" height="26" fill="#0b0d13"/><g font-family="{F}" font-weight="800" font-size="14" letter-spacing="1.600"><g class="led"><g class="b0">{board(['PICKUP UCF','OPEN SOURCE','QAYCHI','SCHEMA SENTINEL'],['#111827','#0d1220'],'#ffc904')}</g><g class="b1">{board(['GOAL!','GOAL!'],['#ffc904','#f2bb00'],'#111')}</g></g></g>
<rect y="212" width="960" height="188" fill="url(#grass)"/>{stripes}
<g stroke="#fff" stroke-opacity=".6" stroke-width="2.200" fill="none"><path d="M0 238H960M560 238L528 312H1002L970 238M618 238L606 260H924L912 238"/></g>
<g class="net"><path d="{net}" stroke="#fff" stroke-opacity=".42" stroke-width=".9" fill="none"/></g>
<circle class="rip" cx="861" cy="160" r="15" fill="none" stroke="#fff" stroke-width="2.500"/>
<path d="M{GX0} {GY1}V{GY0}H{GX1}V{GY1}" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
<g transform="translate(765 240) scale(.7)"><g class="gk">{player('#19b5c9','#0c5f6b','#19b5c9',arms='g')}</g></g>
<g fill="#000" opacity=".28"><ellipse cx="647" cy="291" rx="52" ry="4"/><ellipse class="bsh" cx="522" cy="367" rx="16" ry="4"/></g>{wall}
</g><rect width="520" height="400" fill="url(#shade)"/><g class="cam">
<g class="trail" fill="none" stroke="url(#tr)" stroke-linecap="round"><path class="draw" pathLength="100" d="{pth}" stroke-width="13" opacity=".22"/><path class="draw" pathLength="100" d="{pth}" stroke-width="4"/></g>
<g class="ball"><g class="spin">{ball}</g></g>
<g transform="translate(484 366) scale(1.200)"><g class="run"><ellipse rx="22" ry="4" opacity=".28"/><g class="step">{player('#ffc904','#15181f','#ffc904','10','#15181f','a','kick')}</g></g></g>
{conf}</g><rect class="cut" x="0" width="960" height="400" fill="#05080f"/>
<g font-family="{F}" font-weight="800" font-size="76" letter-spacing="-1.800" fill="#fff"><text x="48" y="144">Nurlan</text><text x="48" y="222">Mammadli</text></g>
<g font-family="{M}" font-weight="700" font-size="17" letter-spacing=".5" fill="#ffc904"><text x="52" y="270">#10 · AI TOOLS &amp; APPS · UCF '27</text></g>
<g font-family="{F}" font-weight="800" font-size="17" text-anchor="middle"><rect x="24" y="22" width="318" height="34" rx="6" fill="#0b0f1a" fill-opacity=".9" stroke="#fff" stroke-opacity=".12"/><path d="M30 22h52v34H30a6 6 0 0 1-6-6V28a6 6 0 0 1 6-6z" fill="#ffc904"/><rect x="82" y="22" width="68" height="34" fill="#f4f6fb"/><rect x="150" y="22" width="68" height="34" fill="#b3261e"/><rect class="fls" x="82" y="22" width="68" height="34" fill="#ffc904"/><text x="53" y="45" fill="#15181f">NUR</text><text x="184" y="45" fill="#fff">BUGS</text><g fill="#15181f"><text class="s2" x="116" y="45">2 – 2</text><text class="s3" x="116" y="45">3 – 2</text></g><circle class="dot" cx="236" cy="39" r="4.500" fill="#ff3b30"/><text x="288" y="45" font-family="{M}" font-weight="700" fill="#fff">90+3'</text></g>
<g class="lt"><rect x="48" y="306" width="104" height="46" fill="#ffc904"/><text x="100" y="338" text-anchor="middle" font-family="{F}" font-weight="900" font-size="25" fill="#15181f">GOAL</text><g class="ltw"><rect x="152" y="306" width="246" height="46" fill="#0b0f1a" fill-opacity=".92"/><rect x="152" y="349" width="246" height="3" fill="#ffc904"/><text x="168" y="327" font-family="{F}" font-weight="800" font-size="17" fill="#fff">N. MAMMADLI  #10</text><text x="168" y="343" font-family="{M}" font-weight="700" font-size="12" fill="#9aa3b5">90+3' · FREE KICK · TOP CORNER</text></g></g>
</g></svg>'''
open('assets/free-kick.svg','w').write(a)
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
