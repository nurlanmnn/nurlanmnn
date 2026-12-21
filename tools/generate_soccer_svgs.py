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
# ---------- banner: card tifo in the stand ----------
T=16; SPD=0.7; NC,NR,CS=54,18,17; X0=(960-NC*CS)//2; Y0=36
G5={'N':['10001','11001','10101','10011','10001','10001','10001'],'U':['10001']*6+['01110'],
'R':['11110','10001','10001','11110','10100','10010','10001'],'L':['10000']*6+['11111'],
'A':['01110','10001','10001','11111','10001','10001','10001'],'M':['10001','11011','10101','10101','10001','10001','10001'],
'D':['11110','10001','10001','10001','10001','10001','11110'],'I':['01110']+['00100']*5+['01110'],
'H':['10001','10001','10001','11111','10001','10001','10001'],'O':['01110']+['10001']*5+['01110'],' ':['00000']*7,
'S':['01111','10000','10000','01110','00001','00001','11110'],'C':['01111','10000','10000','10000','10000','10000','01111'],
'E':['11111','10000','10000','11110','10000','10000','11111'],'G':['01111','10000','10000','10111','10001','10001','01111'],
'✨':['0001000','0001000','0011100','1111111','0011100','0001000','0001000'],
'♥':['0110110','1111111','1111111','1111111','0111110','0011100','0001000']}
def stamp(grid,word,row,col):
    for ch in word:
        g=G5[ch]
        for r,line in enumerate(g):
            for c,v in enumerate(line):
                if v=='1': grid[(row+r,col+c)]=1
        col+=len(g[0])+1
def width(word): return sum(len(G5[ch][0])+1 for ch in word)-1
A={}; stamp(A,'NURLAN',1,(NC-width('NURLAN'))//2); stamp(A,'MAMMADLI',10,(NC-width('MAMMADLI'))//2)
# AI-slop sign: a hand with six digits and garbled text, the way image generators get it wrong
C={}; TX=18; stamp(C,'SOCCRE',1,TX+(NC-TX-width('SOCCRE'))//2)
w2=width('GOLA')+2+7; c2=TX+(NC-TX-w2)//2; stamp(C,'GOLA',10,c2)
SPK={}; stamp(SPK,'✨',10,c2+width('GOLA')+2)
HAND=set()
for f,top in zip((5,7,9,11,13),(3,1,0,1,3)):
    HAND|={(r,f) for r in range(top,8)}
HAND|={(r,c) for r in range(8,16) for c in range(4,15) if not ((r==15) and c in (4,14))}
HAND|={(r,c) for r in (16,17) for c in range(6,13)}
HAND|={(9,3),(10,3),(8,2),(9,2),(7,1),(8,1),(6,1)}
def cfill(r,c):
    if (r,c) in HAND: return 'sk'
    if (r,c) in SPK: return 'sp'
    return 'wh' if (r,c) in C else 'pu'
def ballc(r,c):
    dx,dy=(c-26.5)*1.0,(r-8.5)*1.0; d=math.hypot(dx,dy)
    if d>7.7: return 'g1' if (c//6)%2 else 'g2'
    if d<2.3: return 'k'
    for i in range(5):
        a=math.radians(-90+72*i); px,py=26.5+5.9*math.cos(a),8.5+5.9*math.sin(a)
        if math.hypot(c-px,r-py)<1.5: return 'k'
    return 'w'
crowdcols=['#2a3350','#3d4a6b','#5c6f95','#c8472f','#e8e8ec','#9aa3b5','#ffc904','#1b2235','#7d1712','#d9b98c']
GAG=(3,(NC-width('NURLAN'))//2)  # a card in the first N
GAG=(4,GAG[1]+0)
ILATE={(r,c) for (r,c) in A if r>=10 and c>=(NC-width('MAMMADLI'))//2+42}
rows=''
for r in range(NR):
    cells=''
    for c in range(NC):
        x=X0+c*CS+R.randint(-1,1); y=Y0+r*CS+R.randint(-1,1); d=f'M{x} {y}h15v14h-15z'; dl=f'd{c*2+r}'
        cells+=f'<path d="{d}" fill="{R.choice(crowdcols)}"/>'
        cells+=f'<path d="{d}" class="B {dl} {ballc(r,c)}"/>'
        cells+=f'<path d="{d}" class="C {dl} {cfill(r,c)}"/>'
        cells+=f'<path d="{d}" class="{"AL" if (r,c) in ILATE else "A"} {dl} {"y" if (r,c) in A else "n"}"/>'
        if (r,c)==GAG: cells+=f'<path d="{d}" class="G {dl}"/>'
    rows+=f'<g class="bob{r%3}">{cells}</g>'
DL=''.join(f'.d{i}{{animation-delay:{i*.011*SPD:.4f}s}}' for i in range(NC*2+NR))
def flip(name,t_in,t_out,instant_out=True,default_hidden=True):
    p=lambda t:f'{t/T*100:.2f}%'
    out=f'{p(t_out)}{{transform:scaleY(1)}}{p(t_out+.01)},100%{{transform:scaleY(0)}}' if instant_out else f'{p(t_out)}{{transform:scaleY(1)}}{p(t_out+.28)},100%{{transform:scaleY(0)}}'
    hid='transform:scaleY(0);' if default_hidden else ''
    return f'.{name}{{{hid}transform-box:fill-box;transform-origin:center;animation:{name} {T*SPD:g}s infinite;animation-fill-mode:backwards}}@keyframes {name}{{0%,{p(t_in)}{{transform:scaleY(0)}}{p(t_in+.28)}{{transform:scaleY(1)}}{out}}}'
p=lambda t:f'{t/T*100:.2f}%'
gag=(f'.G{{transform:scaleY(0);transform-box:fill-box;transform-origin:center;fill:#ff5fa2;animation:G {T*SPD:g}s infinite;animation-fill-mode:backwards}}'
     f'@keyframes G{{0%,{p(1)}{{transform:scaleY(0)}}{p(1.28)},{p(2.2)}{{transform:scaleY(1)}}{p(2.35)}{{transform:rotate(14deg)}}{p(2.5)}{{transform:rotate(-14deg)}}{p(2.65)}{{transform:rotate(12deg)}}{p(2.8)}{{transform:rotate(-10deg)}}{p(3.2)}{{transform:rotate(0)}}{p(3.45)},100%{{transform:scaleY(0)}}}}')
# pitch invader: a dog chasing a ball, a steward who gives up
dog='''<g class="dogb"><path d="M-9 -7l-3 7M-5 -7l-2 7M5 -7l2 7M9 -7l3 7" stroke="#6b4423" stroke-width="2.600" stroke-linecap="round"/></g><ellipse cy="-10" rx="12" ry="5.500" fill="#8b5a2b"/><path d="M-11 -12q-6-4-8-9" stroke="#8b5a2b" stroke-width="2.600" fill="none" stroke-linecap="round" class="tail"/><circle cx="12" cy="-15" r="5" fill="#8b5a2b"/><path d="M14 -16l7 2-6 3z" fill="#8b5a2b"/><path d="M9 -20l-2 6 4-2z" fill="#4a2e14"/><circle cx="13.500" cy="-16" r="1" fill="#111"/>'''
stew='''<g class="legs"><path d="M-3 -12l-4 12M3 -12l4 12" stroke="#1b2235" stroke-width="3.200" stroke-linecap="round"/></g><rect x="-6" y="-27" width="12" height="16" rx="3" fill="#c6f03a"/><path d="M-6 -21h12" stroke="#e8e8ec" stroke-width="1.600"/><circle cy="-32" r="5" fill="#c98f63"/><path d="M-6 -24l-6 7M6 -24l6 7" stroke="#c6f03a" stroke-width="3" stroke-linecap="round"/>'''
a=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 400" role="img" aria-labelledby="t d"><title id="t">Nurlan Mammadli</title><desc id="d">A card tifo in a stadium stand. A wave of fans flips their cards to spell NURLAN MAMMADLI (one fan holds his card the wrong way round and fixes it late), then a giant soccer ball, then an AI-slop sign: a hand with six fingers, the garbled words SOCCRE GOLA and a sparkle. A dog runs onto the pitch after a ball and the steward gives up chasing it.</desc>
<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#05070d"/><stop offset="1" stop-color="#111a30"/></linearGradient>
<linearGradient id="grass" x2="0" y2="1"><stop stop-color="#1f7a3c"/><stop offset="1" stop-color="#145a2b"/></linearGradient>
<radialGradient id="lamp"><stop stop-color="#fffbe6" stop-opacity=".9"/><stop offset=".25" stop-color="#fff6cf" stop-opacity=".25"/><stop offset="1" stop-color="#fff6cf" stop-opacity="0"/></radialGradient>
<clipPath id="frame"><rect width="960" height="400" rx="14"/></clipPath></defs>
<style>
.y{{fill:#ffc904}}.n{{fill:#0d1530}}.w{{fill:#f4f6fb}}.k{{fill:#14161c}}.g1{{fill:#1f7a3c}}.g2{{fill:#17652f}}.wh{{fill:#fff}}.pu{{fill:#3a1888}}.sk{{fill:#f2c39a}}.sp{{fill:#ffd84d}}
{flip('A',1.0,7.9,default_hidden=False)}{flip('AL',3.3,7.9,default_hidden=False)}{flip('B',7.6,11.9)}{flip('C',11.6,14.75,instant_out=False)}{gag}{DL}
.bob0,.bob1,.bob2{{animation:bob 1.6s ease-in-out infinite alternate}}.bob1{{animation-delay:-.5s}}.bob2{{animation-delay:-1.1s}}@keyframes bob{{to{{transform:translateY(-1.500px)}}}}
.led{{animation:led 22s linear infinite}}@keyframes led{{to{{transform:translateX(-1300px)}}}}
.dog{{transform:translateX(-80px);animation:dog {T*SPD:g}s linear infinite}}@keyframes dog{{0%,{p(8.6)}{{transform:translateX(-80px)}}{p(12.6)},100%{{transform:translateX(1060px)}}}}
.pb{{transform:translateX(-50px);animation:pb {T*SPD:g}s linear infinite}}@keyframes pb{{0%,{p(8.3)}{{transform:translateX(-50px)}}{p(12.1)},100%{{transform:translateX(1080px)}}}}
.pbs{{animation:pbs .5s linear infinite}}@keyframes pbs{{to{{transform:rotate(360deg)}}}}
.st{{transform:translateX(-60px);animation:st {T*SPD:g}s infinite}}@keyframes st{{0%,{p(9.4)}{{transform:translateX(-60px)}}{p(11.6)}{{transform:translateX(420px);animation-timing-function:ease-out}}{p(12.2)},{p(14.6)}{{transform:translateX(470px)}}{p(14.61)},100%{{transform:translateX(-60px)}}}}
.stb{{animation:stb {T*SPD:g}s infinite}}@keyframes stb{{0%,{p(12.2)}{{transform:none}}{p(12.5)},{p(14.6)}{{transform:translateY(4px) rotate(24deg)}}{p(14.61)},100%{{transform:none}}}}
.legs,.dogb{{animation:lg .22s linear infinite alternate}}@keyframes lg{{to{{transform:scaleX(-1)}}}}
.tail{{transform-origin:-11px -12px;animation:tl .25s linear infinite alternate}}@keyframes tl{{to{{transform:rotate(-30deg)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<g clip-path="url(#frame)"><rect width="960" height="400" fill="url(#sky)"/>
{''.join(f'<circle cx="{x}" cy="-10" r="140" fill="url(#lamp)"/><rect x="{x-30}" y="2" width="60" height="16" rx="2" fill="#2a3350"/>'+''.join(f'<circle cx="{x-22+i*15}" cy="10" r="4" fill="#fffbe6"/>' for i in range(4)) for x in (120,360,600,840))}
<rect y="30" width="960" height="316" fill="#070b16"/>{rows}
<rect y="344" width="960" height="26" fill="#0b0d13"/><g class="led" font-family="{F}" font-weight="800" font-size="14" letter-spacing="1.600" fill="#ffc904">{''.join(f'<text x="{16+i*1300}" y="362" textLength="1284" lengthAdjust="spacing">NURLAN MAMMADLI   ★   AI TOOLS &amp; APPS   ★   PICKUP UCF   ★   OPEN SOURCE   ★   QAYCHI   ★   UCF &#8217;27   ★</text>' for i in range(2))}</g>
<rect y="370" width="960" height="30" fill="url(#grass)"/><path d="M0 371H960" stroke="#fff" stroke-opacity=".5" stroke-width="1.500"/>
<g class="pb"><g transform="translate(0 392)"><g class="pbs"><circle r="4.500" fill="#fff"/><circle r="1.800" fill="#14161c"/></g></g></g>
<g class="dog"><g transform="translate(0 396)">{dog}</g></g>
<g class="st"><g transform="translate(0 397)"><g class="stb">{stew}</g></g></g>
</g></svg>'''
open('assets/tifo.svg','w').write(a)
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
