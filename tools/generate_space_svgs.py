import random,math
F="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
M="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
def layer(n,h,rs,seed,op):
    R=random.Random(seed); a=''
    pts=[(R.randint(2,958),R.randint(4,h),R.choice(rs),R.random()) for _ in range(n)]
    for dx in (0,960):
        for x,y,r,k in pts:
            a+=f'<circle cx="{x+dx}" cy="{y}" r="{r}"'+(f' class="tw" style="animation-delay:-{k*5:.1f}s"' if k>.6 else '')+'/>'
    return f'<g fill="#fff" opacity="{op}">{a}</g>'
SKY='''<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#04060e"/><stop offset=".65" stop-color="#0c1630"/><stop offset="1" stop-color="#1b3261"/></linearGradient>'''
# ---------- launch banner ----------
W,H=960,400
CX,CY,RR=880,338,310            # arc circle: pad at its leftmost point
SW=74                           # sweep, degrees; ends behind the planet
ex,ey=CX-RR*math.cos(math.radians(SW)),CY-RR*math.sin(math.radians(SW))
PX,PY,PR=ex+6,ey+62,66
arc=f'M{CX-RR} {CY}A{RR} {RR} 0 0 1 {ex:.1f} {ey:.1f}'
PX,PY=ex+14,ey+34
R=random.Random(4)
smoke=''
for i in range(16):
    d=(-1 if i%2 else 1)*R.uniform(18,105); r=R.uniform(9,21)
    smoke+=f'<circle cx="570" cy="350" r="{r:.0f}" class="sm" style="--x:{d:.0f}px;--y:{R.uniform(-22,4):.0f}px;animation-delay:{i*.07:.2f}s"/>'
lights=''
for c in range(15):
    cx=R.uniform(10,950)
    if 525<cx<615: continue
    for _ in range(R.randint(5,15)):
        x=cx+R.gauss(0,17); top=1960-math.sqrt(1610**2-(x-480)**2)
        lights+=f'<circle cx="{x:.0f}" cy="{top+4+abs(R.gauss(0,15)):.0f}" r="{R.choice([.6,.8,1.1])}"/>'
rocket='''<path d="M-10 6L-20 24L-9 20zM10 6L20 24L9 20z" fill="#ffc904"/><path d="M0-32C13-18 13 6 8 22H-8C-13 6-13-18 0-32z" fill="#f4f7ff"/><path d="M0-32C5.5-26 8.700-20 10-13H-10C-8.700-20-5.500-26 0-32z" fill="#ffc904"/><circle cy="-2" r="5" fill="#14213d" stroke="#7cc4ff" stroke-width="2.200"/>'''
cap=f'''<g transform="translate({PX:.1f} {PY:.1f}) rotate(-16) scale(1 .3)"><g class="orb"><g transform="translate(118 0)"><g class="unorb"><g transform="scale(1 3.3333) rotate(16)"><path d="M-19-4.500h12v9h-12zM7-4.500h12v9H7z" fill="#7cc4ff"/><path d="M-7 0H7" stroke="#dfe7f5" stroke-width="2"/><rect x="-5.500" y="-7" width="11" height="14" rx="2.500" fill="#f4f7ff"/><circle cy="-11" r="2" fill="#ff5d5d" class="blink"/></g></g></g></g></g>'''
hud=''.join(f'<text class="h{i}">{t}</text>' for i,t in enumerate(['T-3','T-2','T-1','LIFTOFF','MAX Q','IN ORBIT']))
T=16
def win(i,a,b): return f'.h{i}{{opacity:0;animation:h{i} {T}s step-end infinite}}@keyframes h{i}{{0%{{opacity:{1 if a==0 else 0}}}'+(f'{a}%{{opacity:1}}' if a else '')+(f'{b}%,100%{{opacity:0}}' if b<100 else '')+'}\n'
hcss=''.join(win(i,a,b) for i,(a,b) in enumerate([(0,5),(5,10),(10,15),(15,31),(31,46),(46,100)]))
a=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Nurlan Mammadli</title><desc id="d">A rocket launches from the Florida coast at night and reaches orbit around a gold planet</desc>
<defs>{SKY}
<radialGradient id="pl" cx=".32" cy=".28" r=".85"><stop offset="0" stop-color="#ffe9a8"/><stop offset=".45" stop-color="#f2b705"/><stop offset="1" stop-color="#4a3000"/></radialGradient>
<radialGradient id="glow"><stop offset=".45" stop-color="#ffc904" stop-opacity=".32"/><stop offset="1" stop-color="#ffc904" stop-opacity="0"/></radialGradient>
<radialGradient id="fire"><stop offset="0" stop-color="#fff3cf"/><stop offset=".25" stop-color="#ffb13b" stop-opacity=".75"/><stop offset="1" stop-color="#ff7a1a" stop-opacity="0"/></radialGradient>
<radialGradient id="neb"><stop offset="0" stop-color="#2f6fd0" stop-opacity=".3"/><stop offset="1" stop-color="#2f6fd0" stop-opacity="0"/></radialGradient>
<radialGradient id="air" gradientUnits="userSpaceOnUse" cx="480" cy="1960" r="1680"><stop offset=".958" stop-color="#6db8ff" stop-opacity=".75"/><stop offset=".966" stop-color="#3d86e8" stop-opacity=".3"/><stop offset="1" stop-color="#3d86e8" stop-opacity="0"/></radialGradient>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1f42"/><stop offset="1" stop-color="#050a18"/></linearGradient>
<linearGradient id="tail"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>
<linearGradient id="tr" gradientUnits="userSpaceOnUse" x1="0" y1="{CY}" x2="0" y2="{ey:.0f}"><stop offset="0" stop-color="#ff8a1f"/><stop offset=".5" stop-color="#ffc904"/><stop offset="1" stop-color="#fff6dc"/></linearGradient>
<clipPath id="frame"><rect width="{W}" height="{H}" rx="14"/></clipPath><clipPath id="disc"><circle cx="{PX:.1f}" cy="{PY:.1f}" r="{PR}"/></clipPath></defs>
<style>
.tw{{animation:tw 4s ease-in-out infinite}}@keyframes tw{{50%{{opacity:.15}}}}
.l1{{animation:sl 160s linear infinite}}.l2{{animation:sl 80s linear infinite}}@keyframes sl{{to{{transform:translateX(-960px)}}}}
.bands{{animation:dr 24s linear infinite}}@keyframes dr{{to{{transform:translateX(-200px)}}}}
.blink{{animation:tw 1s step-end infinite}}
.fly{{animation:fly {T}s infinite}}
@keyframes fly{{0%,15%{{transform:rotate(0deg);animation-timing-function:cubic-bezier(.5,0,.7,.75)}}46%,100%{{transform:rotate({SW}deg)}}}}
.size{{animation:size {T}s infinite}}
@keyframes size{{0%,20%{{transform:scale(1);opacity:1}}45%{{transform:scale(.42);opacity:1}}46%,97%{{transform:scale(.42);opacity:0}}97.100%{{transform:scale(1);opacity:0}}100%{{transform:scale(1);opacity:1}}}}
.draw{{stroke-dasharray:100 200;stroke-dashoffset:100;animation:draw {T}s infinite}}
@keyframes draw{{0%,15%{{stroke-dashoffset:100;animation-timing-function:cubic-bezier(.5,0,.7,.75)}}46%,100%{{stroke-dashoffset:0}}}}
.trail{{animation:fade {T}s linear infinite}}@keyframes fade{{0%,14.900%{{opacity:0}}15%,56%{{opacity:1}}88%,100%{{opacity:0}}}}
.flame{{animation:fl .18s ease-in-out infinite alternate}}@keyframes fl{{from{{transform:scaleY(.8)}}to{{transform:scaleY(1.35)}}}}
.burn{{animation:burn {T}s step-end infinite}}@keyframes burn{{0%{{opacity:0}}12%{{opacity:1}}46%,100%{{opacity:0}}}}
.pad{{transform-origin:570px 350px;animation:pad {T}s ease-out infinite}}@keyframes pad{{0%,11%{{opacity:0;transform:scale(.3)}}15%{{opacity:1;transform:scale(1)}}22%{{opacity:.9;transform:scale(1.15)}}40%,100%{{opacity:0;transform:scale(.8)}}}}
.sm{{opacity:0;animation:sm {T}s ease-out infinite}}@keyframes sm{{0%,11%{{opacity:0;transform:translate(0,0)}}15%{{opacity:.6}}30%{{opacity:.42}}48%,100%{{opacity:0;transform:translate(var(--x),var(--y))}}}}
.lit{{opacity:0;animation:lit {T}s ease-out infinite}}@keyframes lit{{0%,11%{{opacity:0}}17%{{opacity:.6}}44%,100%{{opacity:0}}}}
.orb{{animation:orb {T}s linear infinite}}@keyframes orb{{0%,47%{{transform:rotate(-90deg)}}97%,100%{{transform:rotate(270deg)}}}}
.unorb{{animation:un {T}s linear infinite}}@keyframes un{{0%,47%{{transform:rotate(90deg)}}97%,100%{{transform:rotate(-270deg)}}}}
.front{{opacity:0;animation:fr {T}s step-end infinite}}@keyframes fr{{0%{{opacity:0}}59.500%{{opacity:1}}84.500%,100%{{opacity:0}}}}
.back{{opacity:0;animation:bk {T}s step-end infinite}}@keyframes bk{{0%{{opacity:0}}47%{{opacity:1}}59.500%{{opacity:0}}84.500%{{opacity:1}}97%,100%{{opacity:0}}}}
.ring{{opacity:0;transform-origin:{PX:.1f}px {PY:.1f}px;animation:ring {T}s ease-out infinite}}@keyframes ring{{0%,46%{{opacity:0;transform:scale(1)}}47%{{opacity:.9}}58%,100%{{opacity:0;transform:scale(2.300)}}}}
.shoot{{opacity:0;animation:sh {T}s ease-in infinite}}@keyframes sh{{0%,70%{{opacity:0;transform:translate(0,0)}}71%{{opacity:1}}75%,100%{{opacity:0;transform:translate(290px,105px)}}}}
{hcss}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.draw{{stroke-dashoffset:0}}.burn,.size{{opacity:0}}.h5{{opacity:1}}}}
</style>
<g clip-path="url(#frame)"><rect width="{W}" height="{H}" fill="url(#sky)"/>
<ellipse cx="330" cy="90" rx="430" ry="170" fill="url(#neb)"/>
<g class="l1">{layer(90,330,[.6,.7,.9],1,.6)}</g><g class="l2">{layer(34,310,[1,1.200,1.700],2,.95)}</g>
<g transform="translate(90 20)"><path class="shoot" d="M0 0l80 29" stroke="url(#tail)" stroke-width="2.400" stroke-linecap="round"/></g>
<rect width="{W}" height="{H}" fill="url(#air)"/>
<circle cx="{PX:.1f}" cy="{PY:.1f}" r="135" fill="url(#glow)"/>
<g class="trail" fill="none" stroke="url(#tr)" stroke-linecap="round"><path class="draw" pathLength="100" d="{arc}" stroke-width="16" opacity=".16"/><path class="draw" pathLength="100" d="{arc}" stroke-width="8" opacity=".35"/><path class="draw" pathLength="100" d="{arc}" stroke-width="3"/></g>
<circle cx="480" cy="1960" r="1610" fill="url(#sea)"/><g fill="#ffd27a">{lights}</g>
<path d="M546 352v-58M552 352v-58M546 294h6M546 306l6 10-6 10 6 10-6 10M552 306h9M552 326h9" stroke="#8fa6cf" stroke-width="1.600" fill="none"/><rect x="540" y="351" width="60" height="5" rx="1.500" fill="#8fa6cf"/>
<circle class="pad" cx="570" cy="350" r="150" fill="url(#fire)"/>
<g transform="translate({CX} {CY-14})"><g class="fly"><g transform="translate({-RR} 0)"><g class="size"><g class="burn"><g transform="translate(0 21)"><g class="flame"><path d="M-8 0Q-11 22 0 46Q11 22 8 0z" fill="#ff8a1f"/><path d="M-4 0Q-5 12 0 26Q5 12 4 0z" fill="#fff3cf"/></g></g></g>{rocket}</g></g></g></g>
<g fill="#dfe7f5">{smoke}</g>
<circle class="ring" cx="{PX:.1f}" cy="{PY:.1f}" r="{PR}" fill="none" stroke="#ffe08a" stroke-width="2"/>
<g class="back">{cap}</g>
<circle cx="{PX:.1f}" cy="{PY:.1f}" r="{PR}" fill="url(#pl)"/>
<g clip-path="url(#disc)"><g transform="translate({PX-725:.1f} {PY-150:.1f}) rotate(-16 725 150)"><g class="bands" fill="none" stroke="#8a5a00" stroke-opacity=".36" stroke-linecap="round"><path d="M600 122q50-12 100 0t100 0t100 0t100 0t100 0" stroke-width="8"/><path d="M600 152q50 10 100 0t100 0t100 0t100 0t100 0" stroke-width="12"/><path d="M600 184q50-9 100 0t100 0t100 0t100 0t100 0" stroke-width="6"/></g></g></g>
<g class="front">{cap}</g>
<g font-family="{F}" font-weight="800" font-size="80" letter-spacing="-1.800"><g fill="#fff"><text x="48" y="150">Nurlan</text><text x="48" y="232">Mammadli</text></g><g fill="#ffc46b" class="lit"><text x="48" y="150">Nurlan</text><text x="48" y="232">Mammadli</text></g></g>
<g transform="translate(52 284)" font-family="{M}" font-weight="600" font-size="25" fill="#ffc904">{hud}</g>
</g></svg>'''
open('assets/space-banner.svg','w').write(a)
# ---------- star map ----------
N=[('claw-code',70,86,0),('dify',178,200,1),('MoneyPrinterTurbo',290,92,0),('career-ops',396,236,1),('unsloth',500,120,0),('LlamaFactory',606,214,1),('docling',690,84,0),('AnythingLLM',800,186,1),('litellm',888,78,0),('crewAI',300,308,1),('LightRAG',520,318,1),('Fabric',720,312,1)]
E=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(3,9),(5,10),(7,11)]
T2=14; lines=stars=''; css=''
for k,(i,j) in enumerate(E):
    x1,y1,x2,y2=*N[i][1:3],*N[j][1:3]; order=k if k<8 else {8:3.5,9:5.5,10:7.5}[k]
    s=4+order*4.6
    css+=f'.e{k}{{animation:e{k} {T2}s infinite}}@keyframes e{k}{{0%,{s:.1f}%{{stroke-dashoffset:100}}{s+4.6:.1f}%,94%{{stroke-dashoffset:0;opacity:1}}99%{{stroke-dashoffset:0;opacity:0}}100%{{stroke-dashoffset:100;opacity:0}}}}\n.n{j}{{animation:n{j} {T2}s infinite}}@keyframes n{j}{{0%,{s+3.6:.1f}%{{opacity:.35;transform:scale(.7)}}{s+5.6:.1f}%{{opacity:1;transform:scale(1.7)}}{s+9:.1f}%,94%{{opacity:1;transform:scale(1)}}100%{{opacity:.35;transform:scale(.7)}}}}\n'
    lines+=f'<path class="ln e{k}" pathLength="100" d="M{x1} {y1}L{x2} {y2}"/>'
for k,(n,x,y,below) in enumerate(N):
    stars+=f'<g transform="translate({x} {y})"><g class="n{k}"><circle r="17" fill="url(#hg)"/><path d="M0-12L2.600-2.600L12 0L2.600 2.600L0 12L-2.600 2.600L-12 0L-2.600-2.600z" fill="#ffe9a8"/></g>{f'<text x="19" y="17" text-anchor="start">{n}</text>' if n in ('career-ops','LlamaFactory','AnythingLLM') else f'<text y="{34 if below else -21}">{n}</text>'}</g>'
b=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 380" role="img" aria-labelledby="t"><title id="t">Star map of open-source repos I have merged fixes into: {', '.join(n[0] for n in N)}</title>
<defs>{SKY}<radialGradient id="hg"><stop offset="0" stop-color="#ffc904" stop-opacity=".65"/><stop offset="1" stop-color="#ffc904" stop-opacity="0"/></radialGradient><clipPath id="frame"><rect width="960" height="380" rx="14"/></clipPath></defs>
<style>.tw{{animation:tw 4s ease-in-out infinite}}@keyframes tw{{50%{{opacity:.15}}}}.l1{{animation:sl 160s linear infinite}}@keyframes sl{{to{{transform:translateX(-960px)}}}}
.ln{{stroke-dasharray:100 200}}
{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<g clip-path="url(#frame)"><rect width="960" height="380" fill="url(#sky)"/><g class="l1">{layer(110,372,[.6,.8,1],7,.5)}</g>
<g stroke="#7cc4ff" stroke-width="1.800" stroke-opacity=".75" fill="none">{lines}</g>
<g font-family="{F}" font-weight="600" font-size="21" fill="#f4f7ff" text-anchor="middle">{stars}</g></g></svg>'''
open('assets/star-map.svg','w').write(b)
