"""Fabel Bisnis #08 Kartu stempel ekor tikus: animasi penuh Motion Kit dari timing.json vo_prep.
Pakai: python3 scratch/gen_metrik.py out/reel17/timing.json -> animatic/mk-fabel03b.html + out/reel17/events.json"""
import json, sys, re, os
O_PERSON = open('/home/user/content-studio/scratch/gen_owner.py', encoding='utf-8').read()
O_PERSON = O_PERSON[O_PERSON.index('def person('):O_PERSON.index('def card(')]
A = '/home/user/content-studio/animatic/'
TIMING = sys.argv[1]; OUT = os.path.dirname(TIMING)
tl = json.load(open(TIMING, encoding='utf-8'))
nrm = lambda s: ''.join(c for c in s.lower() if c.isalnum())
words, beat_of = [], []
for bi, b in enumerate(tl['beats']):
    for w in b['words']: words.append(w); beat_of.append(bi)
SC = [('cara',0,0),('mas',0,0),('dia',0,0),('sebulan',0,0),('mas',0,1),('bedanya',0,0),('hitungannya',0,0),
      ('di',1,0),('dua',1,0),('kartu',1,0),
      ('pelanggan',2,0),('saya',2,0),
      ('jadi',3,0),('lalu',3,0),('lewat',3,0),
      ('jadi',4,0),('kirim',4,0)]
starts, k = [], 0
for st, bi, skip in SC:
    n = skip
    while True:
        while k < len(words) and not (beat_of[k] == bi and nrm(words[k]['w']).startswith(st)): k += 1
        if k >= len(words): raise SystemExit('kata pembuka tidak ditemukan: ' + st)
        if n == 0: break
        n -= 1; k += 1
    starts.append(k); k += 1
T0 = [0.0 if i == 0 else round(words[a]['t'] - 0.2, 3) for i, a in enumerate(starts)]
DUR = [round((T0[i + 1] if i + 1 < len(T0) else tl['duration']) - T0[i], 3) for i in range(len(T0))]
KEY = {'diskon','stempel','kosong','nyerah','bonus','penuh','endowed','progress','effect','dimulai','persen','lipat','balik','kejauhan','nol','progres','jalan','sisanya','totalnya','beneran','dikerjain','pertamanya','lagi'}
def chunks(i):
    a = starts[i]; b = starts[i + 1] if i + 1 < len(starts) else len(words)
    out, cur, t0 = [], [], None
    for j in range(a, b):
        w = words[j]['w']
        if t0 is None: t0 = words[j]['t'] - T0[i] + .03
        clean = w.rstrip('.,:;?')
        cur.append('*%s*' % clean if nrm(w) in KEY else clean)
        if len(cur) == 1 or re.search(r'[.,?!:]$', w) or j == b - 1:
            out.append([round(max(0, t0), 2), ' '.join(cur)]); cur, t0 = [], None
    return out
def W(i, word, d):
    a = starts[i]; b = starts[i + 1] if i + 1 < len(starts) else len(words)
    for j in range(a, b):
        if nrm(words[j]['w']).startswith(word): return round(words[j]['t'] - T0[i], 2)
    return d
EV = []
def ev(i, local, kind):
    if i in globals().get('DROP', ()): return
    EV.append([round(T0[i] + local, 3), kind])
def chunks_all(i):
    out = list(chunks(i)); j = i + 1
    while j in globals().get('DROP', ()):
        out += [[round(t + T0[j] - T0[i], 2), w] for t, w in chunks(j)]; j += 1
    return out
sub = lambda i, c='#FBF8F3', y=1420: 'MK.Subtitle(L,%s,{y:%d,color:"%s",dark:true});' % (json.dumps(chunks_all(i), ensure_ascii=False), y, c)
def kam(name, mean, y, at, x=96, w=888, rot=-1, color='#0F0E0C'):
    h = ('<div class="mk-fr" style="font-size:58px;line-height:1;color:%s">%s</div>'
         '<div class="mk-ou" style="font-size:36px;color:#6B6560;margin-top:12px">%s</div>') % (color, name, mean)
    return "MK.PaperCard(L,{x:%d,y:%d,w:%d,at:%s,from:'right',rot:%s,html:'%s'});" % (x, y, w, at, rot, h.replace("'", "\\'"))
def chip(txt, y=250, at=.05):
    return ("var ch=MK.el('div','left:96px;top:%dpx;padding:12px 26px;border-radius:999px;background:#0F0E0C;color:#FBF8F3;font-size:28px;letter-spacing:.08em','%s',L.root);ch.className='mk-a mk-mono';"
            "L.on(function(t){var k=MK.pr(t,%s,.3);ch.style.opacity=k;ch.style.transform='translateY('+((1-MK.E.out(k))*16)+'px)'});") % (y, txt, at)

HELP = r"""
function PIPE(L,o){
 var n=5,x0=110,sw=172,cy=330,H=120,nh=34,id=o.id;
 var box=MK.el('div','left:0;top:'+(o.y-330)+'px;width:1080px;height:700px','',L.root);box.className='mk-a';
 var s='<svg viewBox="0 0 1080 700" width="1080" height="700" style="overflow:visible"><defs><pattern id="'+id+'pt" width="64" height="24" patternUnits="userSpaceOnUse"><rect width="64" height="24" fill="#7FA9BC"/><path d="M4 12 h26" stroke="#CFE3EA" stroke-width="5" stroke-linecap="round"/></pattern></defs>';
 s+='<path d="M30 120 h92 v46" fill="none" stroke="#0F0E0C" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/><rect x="70" y="96" width="30" height="16" rx="4" fill="#B84A2E"/><rect id="'+id+'pour" x="112" y="176" width="20" height="0" fill="#7FA9BC"/>';
 for(var i=0;i<n;i++)s+='<rect id="'+id+'s'+i+'" x="'+(x0+i*sw)+'" y="0" width="'+sw+'" height="0" rx="6" fill="#E8E1D5" stroke="#0F0E0C" stroke-width="6"/><rect id="'+id+'w'+i+'" x="'+(x0+i*sw+4)+'" y="0" width="'+(sw-8)+'" height="0" fill="url(#'+id+'pt)"/>';
 for(var i=1;i<n;i++)s+='<rect id="'+id+'f'+i+'" x="'+(x0+i*sw-9)+'" y="0" width="18" height="0" rx="4" fill="#6B6560" stroke="#0F0E0C" stroke-width="4"/>';
 for(var k=0;k<4;k++)s+='<circle id="'+id+'d'+k+'" cx="'+(x0+n*sw+14)+'" cy="0" r="11" fill="#7FA9BC" stroke="#0F0E0C" stroke-width="3"/>';
 s+='<path id="'+id+'out" d="" fill="#7FA9BC" stroke="#0F0E0C" stroke-width="4"/>';
 s+='<ellipse id="'+id+'pd" cx="0" cy="'+(cy+H/2+112)+'" rx="0" ry="16" fill="#7FA9BC" stroke="#0F0E0C" stroke-width="4"/>';
 for(var k=0;k<6;k++)s+='<circle id="'+id+'sp'+k+'" cx="0" cy="0" r="9" fill="#7FA9BC" stroke="#0F0E0C" stroke-width="3"/>';
 if(o.labels)for(var i=0;i<n;i++)s+='<text id="'+id+'lb'+i+'" x="'+(x0+i*sw+sw/2)+'" y="'+(cy+H/2+58)+'" text-anchor="middle" font-family="JetBrains Mono,monospace" font-size="28" fill="#0F0E0C">'+o.labels[i]+'</text>';
 var PL=o.piles||[];
 for(var p=0;p<PL.length;p++)for(var j=0;j<PL[p].cnt;j++)s+='<g id="'+id+'pl'+p+'_'+j+'" opacity="0"><rect x="'+(x0+PL[p].idx*sw+sw/2-40)+'" y="'+(cy-H/2-16-(j+1)*36)+'" width="80" height="30" rx="6" fill="'+(PL[p].col||'#FBF8F3')+'" stroke="#0F0E0C" stroke-width="4"/>'+(PL[p].chat?'<path d="M'+(x0+PL[p].idx*sw+sw/2-24)+' '+(cy-H/2-16-(j+1)*36+15)+' h48" stroke="#6B6560" stroke-width="4"/>':'')+'</g>';
 s+='</svg>';box.innerHTML=s;
 var g=function(x){return document.getElementById(id+x)};
 L.on(function(t){
  var ap=MK.E.over(MK.pr(t,o.at||0,.45));box.style.opacity=ap>0?1:0;box.style.transform='translateY('+((1-ap)*120)+'px)';
  var nar=o.nar,hn=nh;
  if(o.narrowAt!=null)hn=H-(H-nh)*MK.E.io(MK.pr(t,o.narrowAt,.7));
  if(o.widenAt!=null)hn=nh+(H-nh)*MK.E.io(MK.pr(t,o.widenAt,.9));
  var flow=MK.pr(t,o.flowAt==null?0:o.flowAt,.6),heavy=o.heavyAt!=null?MK.pr(t,o.heavyAt,.6):0;
  var hs=[];for(var i=0;i<n;i++){var h=(i===nar?hn:H);if(o.preWide!=null&&i===o.preWide)h=H;hs.push(h);var r=g('s'+i);r.setAttribute('y',cy-h/2);r.setAttribute('height',h);
   var wh=(i<=nar?h-8:Math.min(hn,h)-8)*flow;if(nar==null)wh=(h-8)*flow;var w=g('w'+i);w.setAttribute('y',cy-wh/2);w.setAttribute('height',Math.max(0,wh));}
  for(var i=1;i<n;i++){var fh=Math.max(hs[i-1],hs[i])+26;var f=g('f'+i);f.setAttribute('y',cy-fh/2);f.setAttribute('height',fh);}
  var pt=document.getElementById(id+'pt');if(pt)pt.setAttribute('patternTransform','translate('+((t*(140+220*heavy))%64)+',0)');
  var pw=14+30*heavy,po=g('pour');po.setAttribute('x',122-pw/2);po.setAttribute('width',pw);po.setAttribute('height',flow>0?(cy-H/2-176+8):0);
  var full=(nar==null)||hn>H*.8, xo=x0+n*sw;
  for(var k=0;k<4;k++){var d=g('d'+k);if(full||flow<=0){d.setAttribute('opacity',0)}else{d.setAttribute('opacity',1);d.setAttribute('cy',cy+((t*1.1+k/4)%1)*300)}}
  g('out').setAttribute('d',full&&flow>0?'M'+xo+' '+(cy-50)+' q60 0 70 60 l0 '+(240*flow)+' h-60 l0 -'+(200*flow)+' q-4 -20 -10 -20z':'');
  var over=(!full&&o.overAt!=null)?MK.pr(t,o.overAt,.8):0,pd=g('pd');pd.setAttribute('cx',x0+(nar||0)*sw-40);pd.setAttribute('rx',110*over);
  for(var k=0;k<6;k++){var c=g('sp'+k);if(over>0){var ph=(t*2.2+k/6)%1;c.setAttribute('cx',x0+(nar||0)*sw-20-k*10+ph*30);c.setAttribute('cy',cy-H/2-ph*(1-ph)*360);c.setAttribute('opacity',1)}else c.setAttribute('opacity',0)}
  for(var p=0;p<PL.length;p++)for(var j=0;j<PL[p].cnt;j++){var e=g('pl'+p+'_'+j);var on=t>=PL[p].at+j*.1&&(PL[p].out==null||t<PL[p].out+(PL[p].cnt-j)*.06);e.setAttribute('opacity',on?1:0)}
  if(o.labels&&o.hi!=null)for(var i=0;i<n;i++){var lb=g('lb'+i);lb.setAttribute('fill',i===o.hi&&t>=(o.hiAt||0)?'#B84A2E':'#0F0E0C');lb.setAttribute('font-weight',i===o.hi&&t>=(o.hiAt||0)?'800':'400')}
 });
}

function P(L,x,y,w,h,html,at){var e=MK.el('div','left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+h+'px',html,L.root);e.className='mk-a';L.on(function(t){var k=MK.pr(t,at,.35),v=MK.E.over(k);e.style.opacity=k>0?1:0;e.style.transform='scale('+(.55+.45*v)+')'});return e;}
function DOTS(L,x,y,c,r,at,dur,sz){var d=[];for(var i=0;i<c*r;i++){var e=MK.el('div','left:'+(x+(i%c)*(sz+12))+'px;top:'+(y+Math.floor(i/c)*(sz+12))+'px;width:'+sz+'px;height:'+sz+'px;border-radius:50%;border:4px solid #0F0E0C;background:#FBF8F3',' ',L.root);e.className='mk-a';d.push(e)}
 L.on(function(t){var n=Math.floor(MK.pr(t,at,dur)*d.length+.001);for(var i=0;i<d.length;i++){d[i].style.background=i<n?(i%7==3?'#B84A2E':'#C8944A'):'#FBF8F3';d[i].style.opacity=t>=at-.4?1:0}});}
function PANEL(L,x,y,ti,su,at){var e=MK.el('div','left:'+x+'px;top:'+y+'px;width:430px;height:430px;border-radius:18px;background:#FBF8F3;border:5px solid #0F0E0C;box-shadow:0 14px 30px -18px rgba(15,14,12,.5);padding:22px 26px;box-sizing:border-box','<div class="mk-fr" style="font-size:46px;line-height:1">'+ti+'</div><div class="mk-ou" style="font-size:26px;color:#6B6560;margin-top:6px">'+su+'</div>',L.root);e.className='mk-a';L.on(function(t){var k=MK.pr(t,at,.3);e.style.opacity=k>0?1:0;e.style.transform='scale('+(.7+.3*MK.E.over(k))+')'});}
function TREE(s){var h='<svg viewBox="0 0 220 240" width="220" height="240"><path d="M80 236 h60" stroke="#0F0E0C" stroke-width="6"/>';
 if(s==0)h+='<path d="M110 236 V190" stroke="#3d6b3a" stroke-width="8"/><path d="M110 200 Q84 186 90 166 Q112 176 110 200Z M110 192 Q134 174 132 154 Q112 166 110 192Z" fill="#6f9a5a" stroke="#0F0E0C" stroke-width="4"/>';
 else if(s==1)h+='<path d="M110 236 V140" stroke="#7a5230" stroke-width="12"/><circle cx="110" cy="120" r="52" fill="#6f9a5a" stroke="#0F0E0C" stroke-width="5"/>';
 else h+='<path d="M110 236 V120" stroke="#7a5230" stroke-width="16"/><circle cx="110" cy="92" r="84" fill="#5e8a4b" stroke="#0F0E0C" stroke-width="5"/><g fill="#C8944A" stroke="#0F0E0C" stroke-width="4"><ellipse cx="70" cy="110" rx="14" ry="18"/><ellipse cx="140" cy="70" rx="14" ry="18"/><ellipse cx="150" cy="125" rx="14" ry="18"/><ellipse cx="96" cy="58" rx="14" ry="18"/></g>';
 return h+'</svg>';}
"""
TREEC = lambda st: "P(L,880,190,110,120,'<div style=\"transform:scale(.5);transform-origin:0 0\">'+TREE(%d)+'</div>',.1);" % st
exec(O_PERSON)
fig = lambda u, shirt, dark, flip=False: person(u, shirt, dark, '#2a1d14', flip).replace('"', '\\"').replace('\n', '')
S = []
DROP = set()
for d_ in sorted(DROP): DUR[d_ - 1] = round(DUR[d_ - 1] + DUR[d_], 3)
def scene(i, body, tr=False, dolly=0, paper=None):
    if i in DROP: return
    S.append("{dur:%s,%s%s%s build:function(L){\n%s\n}}" % (DUR[i], " tr:'fade'," if i else '', " dolly:%s," % (dolly * .7) if dolly else '', " paper:'%s'," % paper if paper else '', body))

FAB = r"""
function DARK(L,o){o=o||{};var d=MK.el('div','left:0;top:0;width:1080px;height:1920px;background:'+(o.bg||'radial-gradient(120% 80% at 50% 30%,#2a231c 0%,#14110e 55%,#0b0a08 100%)'),' ',L.root);d.className='mk-a';
 if(o.moon){var m=MK.el('div','left:780px;top:230px;width:110px;height:110px;border-radius:50%;background:#F4EBD9;box-shadow:0 0 80px 20px rgba(244,235,217,.18)',' ',L.root);m.className='mk-a';}
 if(o.stars){for(var i=0;i<26;i++){var s=MK.el('div','left:'+((i*137)%1040+20)+'px;top:'+((i*89)%560+120)+'px;width:4px;height:4px;border-radius:50%;background:#F4EBD9;opacity:'+(.25+(i%4)*.15),' ',L.root);s.className='mk-a';}}
 return d;}
function RAT(c,tail){c=c||'#8a827a';return '<svg viewBox="0 0 160 90" width="160" height="90" style="overflow:visible"><path d="M30 60 Q30 24 80 24 Q120 24 128 52 L150 60 Q120 72 90 70 L44 70 Q30 70 30 60Z" fill="'+c+'" stroke="#0F0E0C" stroke-width="4"/><circle cx="112" cy="30" r="11" fill="'+c+'" stroke="#0F0E0C" stroke-width="4"/><circle cx="130" cy="50" r="3.5" fill="#0F0E0C"/><circle cx="150" cy="60" r="4" fill="#B84A2E"/>'+(tail===false?'':'<path d="M32 62 Q4 60 8 36 Q12 18 -6 10" fill="none" stroke="#D98C7A" stroke-width="5" stroke-linecap="round"/>')+'</svg>';}
function TAIL(){return '<svg viewBox="0 0 80 40" width="80" height="40"><path d="M4 30 Q30 34 44 18 Q56 4 76 10" fill="none" stroke="#D98C7A" stroke-width="6" stroke-linecap="round"/></svg>';}
function COIN(sz){sz=sz||70;return '<div style="width:'+sz+'px;height:'+sz+'px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#F0C77E,#C8944A 60%,#8a6326);border:4px solid #0F0E0C;box-shadow:inset 0 0 0 6px rgba(15,14,12,.25)"></div>';}
function LINE(w,h,inner){return '<svg viewBox="0 0 '+w+' '+h+'" width="'+w+'" height="'+h+'" style="overflow:visible"><g fill="none" stroke="#F4EBD9" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">'+inner+'</g></svg>';}
function LFIG(){return '<circle cx="50" cy="26" r="20"/><path d="M50 46 V130 M50 70 L18 104 M50 70 L82 100 M50 130 L28 190 M50 130 L72 190"/>';}
function GLOW(L,x,y,r,at){var g=MK.el('div','left:'+(x-r)+'px;top:'+(y-r)+'px;width:'+(2*r)+'px;height:'+(2*r)+'px;border-radius:50%;background:radial-gradient(circle,rgba(200,148,74,.45),rgba(200,148,74,0) 70%)',' ',L.root);g.className='mk-a';L.on(function(t){g.style.opacity=MK.pr(t,at||0,.6)*(.85+Math.sin(t*7)*.08+Math.sin(t*13)*.05)});return g;}
"""
GOOD = ('<svg viewBox="0 0 260 360" width="300" height="415"><rect x="40" y="200" width="180" height="170" rx="60" fill="#2A2824"/>'
        '<path d="M110 200 L130 250 L150 200Z" fill="#FBF8F3"/><path d="M122 206 h16 l-4 40 h-8z" fill="#C8944A"/>'
        '<rect x="112" y="160" width="36" height="40" fill="#F1C9A3"/><circle cx="130" cy="118" r="58" fill="#F1C9A3"/>'
        '<path d="M74 110 Q72 60 130 58 Q188 60 186 110 Q176 84 150 80 Q120 92 96 86 Q80 92 74 110Z" fill="#E8E1D5"/>'
        '<g fill="none" stroke="#0F0E0C" stroke-width="4"><rect x="92" y="108" width="30" height="22" rx="6"/><rect x="138" y="108" width="30" height="22" rx="6"/><path d="M122 118 h16"/></g>'
        '<path d="M112 150 Q130 160 148 150" fill="none" stroke="#0F0E0C" stroke-width="4" stroke-linecap="round"/>'
        '<g transform="rotate(8 70 300)"><rect x="10" y="250" width="110" height="80" rx="6" fill="#FBF8F3" stroke="#0F0E0C" stroke-width="5"/><path d="M24 312 L50 290 L72 298 L104 266" fill="none" stroke="#B84A2E" stroke-width="5"/></g></svg>')

def R(js, **kw):
    for k_, v_ in kw.items(): js = js.replace('@' + k_ + '@', str(v_))
    return js
PAL = {'lord': ('#2f4a3a', '#22362a', '#e8e1d5'), 'v1': ('#B84A2E', '#8f3a24', '#2a1d14'), 'v2': ('#C8944A', '#a57a35', '#2a1d14'), 'v3': ('#6B6560', '#4a4540', '#2a1d14'),
       'v4': ('#8a5a3a', '#6a442c', '#2a1d14'), 'v5': ('#3e5a6b', '#2d4350', '#2a1d14'), 'own': ('#B84A2E', '#8f3a24', '#2a1d14')}
FIGS = {}
def F(u, kind, flip=False):
    c = PAL[kind]; FIGS[u] = person(u, c[0], c[1], c[2], flip).replace('\n', ''); return u
FAB2 = r"""
function $(i){return document.getElementById(i)}
function RT(id,a,cx,cy){var e=$(id);if(e)e.setAttribute('transform','rotate('+a.toFixed(2)+' '+cx+' '+cy+')')}
function BOB(u,t,amp){var e=$(u+'_b');if(e)e.setAttribute('transform','translate(0,'+(Math.sin(t*3.2)*amp).toFixed(2)+')')}
function LEGS(u,ph,amp){RT(u+'_ll',Math.sin(ph)*amp,86,216);RT(u+'_lr',-Math.sin(ph)*amp,114,216)}
function ARM(u,side,a){RT(u+'_'+side,a,side==='la'?73:127,134)}
function HEAD(u,a){RT(u+'_h',a,100,104)}
function SMILE(u,k){var m=$(u+'_m');if(m)m.setAttribute('d',k>0?'M86 90 Q101 '+(96+k*10)+' 116 90':'M91 94 Q101 '+(94+k*6)+' 111 94')}
function WALK(u,t,on){LEGS(u,t*14,on?24:0);ARM(u,'la',on?Math.sin(t*14+3)*22:4);ARM(u,'ra',on?-Math.sin(t*14+3)*22:-4);BOB(u,t*4,on?3:1.5)}
function FIG(L,u,x,y,w,flip){var e=MK.el('div','left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+(w*1.9)+'px',FG[u],L.root);e.className='mk-a';if(flip)e.style.transform='scaleX(-1)';return e}
function VILLAGE(L,o){o=o||{};DARK(L,{moon:true,stars:true});
 var ly=[];function lay(html,k,top){var e=MK.el('div','left:-60px;top:'+top+'px;width:1200px;height:900px',html,L.root);e.className='mk-a';ly.push([e,k]);return e}
 lay('<svg viewBox="0 0 1200 900" width="1200" height="900"><path d="M0 300 Q200 140 420 260 T860 220 T1200 260 V900 H0Z" fill="#1d1915"/></svg>',8,(o.y||560)-80);
 lay('<svg viewBox="0 0 1200 900" width="1200" height="900"><path d="M0 360 Q300 250 600 330 T1200 300 V900 H0Z" fill="#171310"/></svg>',16,(o.y||560));
 var hs='';for(var i=0;i<6;i++){var x=40+i*200,h=120+(i%3)*30;hs+='<path d="M'+x+' '+(400-h)+' l70 -60 l70 60 v'+h+' h-140z" fill="#2a1f17" stroke="#0F0E0C" stroke-width="4"/><rect id="win'+i+(o.id||'')+'" x="'+(x+52)+'" y="'+(420-h)+'" width="36" height="34" fill="#F0C77E"/>';}
 var tr='';for(var i=0;i<7;i++){var x=100+i*170;tr+='<path d="M'+x+' 400 l-40 0 l40 -150 l40 150z" fill="#120f0c"/>'}
 lay('<svg viewBox="0 0 1200 900" width="1200" height="900">'+tr+hs+'<rect x="0" y="400" width="1200" height="500" fill="#14100c"/><g stroke="#3d2817" stroke-width="8">'+[0,1,2,3,4,5,6,7,8,9,10,11].map(function(i){return '<path d="M'+(i*100+20)+' 400 v60"/>'}).join('')+'<path d="M0 420 H1200 M0 445 H1200"/></g></svg>',30,(o.y||560)+60);
 L.on(function(t){ly.forEach(function(p){p[0].style.transform='translateX('+(Math.sin(t*.25)*p[1]-t*p[1]*.4)+'px)'});if(o.off!=null)for(var i=0;i<6;i++){var w=$('win'+i+(o.id||''));if(w)w.setAttribute('opacity',t>o.off+i*.35?0:1)}});
 return ly}
function RATS(L,n,o){var a=[];for(var i=0;i<n;i++){var e=MK.el('div','left:0;top:0;width:160px;height:90px','<div style="transform:scale('+(o.s||.7)+');transform-origin:0 0">'+RAT(o.c||'#8a827a',o.tail)+'</div>',L.root);e.className='mk-a';a.push(e)}
 L.on(function(t){for(var i=0;i<n;i++){var k=MK.pr(t,(o.at||0)+i*(o.gap||.12),.2);var p=(t-(o.at||0)-i*(o.gap||.12))*(o.v||260);var x=(o.x||0)+((i*97)%(o.sx||400))+p*(o.dir||1),y=(o.y||0)+((i*53)%(o.sy||200))-Math.abs(Math.sin(t*14+i))*10;a[i].style.transform='translate('+x+'px,'+y+'px) scaleX('+((o.dir||1)>0?1:-1)+')';a[i].style.opacity=k>0?1:0}});return a}
"""
PAL.update({'raka': ('#3e5a6b', '#2d4350', '#2a1d14'), 'dita': ('#B84A2E', '#8f3a24', '#2a1d14'), 'wt': ('#2A2824', '#1a1816', '#2a1d14'),
            'ow': ('#8a5a3a', '#6a442c', '#5a5550'), 'f1': ('#C8944A', '#a57a35', '#2a1d14'), 'f2': ('#6B6560', '#4a4540', '#2a1d14'), 'f3': ('#2f4a3a', '#22362a', '#2a1d14')})
HIRS = ('<svg viewBox="0 0 260 360" width="300" height="415"><rect x="40" y="200" width="180" height="170" rx="60" fill="#3d3a36"/>'
        '<path d="M110 200 L130 250 L150 200Z" fill="#FBF8F3"/><path d="M124 206 h12 l-3 40 h-6z" fill="#B84A2E"/>'
        '<rect x="112" y="160" width="36" height="40" fill="#F1C9A3"/><circle cx="130" cy="118" r="58" fill="#F1C9A3"/>'
        '<path d="M72 112 Q70 62 130 56 Q190 62 188 112 Q180 90 160 86 L100 86 Q80 90 72 112Z" fill="#9a9590"/>'
        '<g fill="none" stroke="#0F0E0C" stroke-width="4"><circle cx="108" cy="120" r="16"/><circle cx="152" cy="120" r="16"/><path d="M124 120 h12"/></g>'
        '<path d="M112 152 Q130 162 148 152" fill="none" stroke="#0F0E0C" stroke-width="4" stroke-linecap="round"/>'
        '<g transform="rotate(-8 200 300)"><rect x="150" y="250" width="100" height="120" rx="6" fill="#C8944A" stroke="#0F0E0C" stroke-width="5"/>'
        '<text x="200" y="300" text-anchor="middle" font-family="Fraunces,serif" font-weight="800" font-size="17" fill="#0F0E0C">EXIT</text>'
        '<text x="200" y="322" text-anchor="middle" font-family="Fraunces,serif" font-weight="800" font-size="17" fill="#0F0E0C">VOICE</text>'
        '<text x="200" y="344" text-anchor="middle" font-family="Fraunces,serif" font-weight="800" font-size="13" fill="#0F0E0C">LOYALTY</text></g></svg>')
CAFE_JS = r"""
function CAFE(L,o){o=o||{};var dim=o.dim||0;
 var w=MK.el('div','left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#3a2a1e,#2a1f17 60%,#1b140f)',' ',L.root);w.className='mk-a';
 var win=MK.el('div','left:620px;top:360px;width:380px;height:420px;border:12px solid #5a3b24;background:linear-gradient(#2a3a40,#1c2a33);overflow:hidden','<svg viewBox="0 0 380 420" width="380" height="420"><g fill="#14110e"><rect x="20" y="240" width="80" height="180"/><rect x="120" y="200" width="90" height="220"/><rect x="230" y="260" width="120" height="160"/></g><g fill="#F0C77E" opacity=".8"><rect x="140" y="230" width="14" height="14"/><rect x="250" y="290" width="14" height="14"/></g></svg>',L.root);win.className='mk-a';
 var ct=MK.el('div','left:60px;top:880px;width:520px;height:260px;background:#5a3b24;border:6px solid #0F0E0C;border-radius:8px','<div style="position:absolute;left:30px;top:-110px;width:90px;height:110px;background:#2A2824;border:5px solid #0F0E0C;border-radius:8px"></div><div style="position:absolute;left:150px;top:-60px;width:60px;height:60px;border-radius:50%;background:#C8944A;border:5px solid #0F0E0C"></div>',L.root);ct.className='mk-a';
 var lp=[];for(var i=0;i<3;i++){var e=MK.el('div','left:'+(160+i*300)+'px;top:0;width:80px;height:330px','<svg viewBox="0 0 80 330" width="80" height="330"><path d="M40 0 V250" stroke="#0F0E0C" stroke-width="4"/><path d="M10 290 Q40 230 70 290Z" fill="#C8944A" stroke="#0F0E0C" stroke-width="4"/></svg>',L.root);e.className='mk-a';lp.push(e);GLOW(L,200+i*300,330,150,0)}
 var lb=MK.el('div','left:96px;top:250px;padding:12px 26px;border-radius:999px;background:'+(o.type==2?'#C8944A':'#6B6560')+';color:#0F0E0C;font-size:30px;letter-spacing:.06em','TIPE '+o.type+' · KOMPLAIN = '+(o.type==2?'MASUKAN':'GANGGUAN'),L.root);lb.className='mk-a mk-mono';
 var sh=MK.el('div','left:0;top:0;width:1080px;height:1920px;background:#000;pointer-events:none',' ',L.root);sh.className='mk-a';
 L.on(function(t){lp.forEach(function(e,i){e.style.transform='rotate('+(Math.sin(t*1.2+i)*2)+'deg)'});var d=typeof dim=='function'?dim(t):dim;sh.style.opacity=d});
 return {lb:lb}}
function TABLE(L,x,y){var e=MK.el('div','left:'+x+'px;top:'+y+'px;width:260px;height:200px','<svg viewBox="0 0 260 200" width="260" height="200"><rect x="10" y="20" width="240" height="22" rx="6" fill="#8a5a3a" stroke="#0F0E0C" stroke-width="5"/><path d="M60 42 V200 M200 42 V200" stroke="#0F0E0C" stroke-width="8"/></svg>',L.root);e.className='mk-a';return e}
function CUP(L,x,y,c){var e=MK.el('div','left:'+x+'px;top:'+y+'px;width:50px;height:60px','<svg viewBox="0 0 50 60" width="50" height="60"><path d="M6 10 h38 l-4 46 h-30z" fill="'+(c||'#F4EBD9')+'" stroke="#0F0E0C" stroke-width="4"/><path d="M10 22 h30" stroke="#8a5a3a" stroke-width="10"/></svg>',L.root);e.className='mk-a';return e}
function BUB(L,x,y,w,html,at,c,dur){var e=MK.el('div','left:'+x+'px;top:'+y+'px;width:'+w+'px;padding:18px 24px;border-radius:24px;background:'+(c||'#F4EBD9')+';border:4px solid #0F0E0C;font-size:38px;line-height:1.15',html,L.root);e.className='mk-a mk-ou';L.on(function(t){var k=MK.pr(t,at,.3);var o=dur?Math.min(k,1-MK.pr(t,at+dur,.3)):k;e.style.opacity=o;e.style.transform='scale('+(.6+.4*MK.E.over(k))+')'});return e}
function FACADE(L,x,o){var c=MK.el('div','left:'+x+'px;top:560px;width:520px;height:760px',' ',L.root);c.className='mk-a';
 c.innerHTML='<svg viewBox="0 0 520 760" width="520" height="760"><rect x="20" y="140" width="480" height="620" fill="#3d2817" stroke="#0F0E0C" stroke-width="6"/><path d="M0 140 L520 140 L490 230 L30 230Z" fill="'+(o.type==2?'#C8944A':'#6B6560')+'" stroke="#0F0E0C" stroke-width="6"/>'+[0,1,2,3,4,5].map(function(i){return '<path d="M'+(30+i*80)+' 230 l40 -90 l40 90" fill="none" stroke="#0F0E0C" stroke-width="3" opacity=".4"/>'}).join('')+'<rect x="60" y="280" width="240" height="220" fill="#F0C77E" stroke="#0F0E0C" stroke-width="6" id="fw'+o.id+'"/><rect x="340" y="320" width="120" height="440" fill="#2a1f17" stroke="#0F0E0C" stroke-width="6"/><text x="260" y="110" text-anchor="middle" font-family="Fraunces,serif" font-weight="800" font-size="56" fill="#F4EBD9">CAFE</text></svg>';
 var pp=[];for(var i=0;i<4;i++){var e=MK.el('div','left:'+(x+80+i*55)+'px;top:880px;width:40px;height:90px','<svg viewBox="0 0 40 90" width="40" height="90"><circle cx="20" cy="18" r="14" fill="#2a1f17"/><rect x="6" y="34" width="28" height="56" rx="12" fill="#2a1f17"/></svg>',L.root);e.className='mk-a';pp.push(e)}
 L.on(function(t){var n=typeof o.n=='function'?o.n(t):o.n;for(var i=0;i<4;i++){pp[i].style.opacity=i<n?1:0;pp[i].style.transform='translateY('+(Math.sin(t*3+i)*3)+'px)'}var w=document.getElementById('fw'+o.id);if(w)w.setAttribute('fill',(typeof o.lit=='function'?o.lit(t):o.lit)?'#F0C77E':'#2b241d')});return c}
"""
BP = "DARK(L,{bg:'#101317'});var grid=MK.el('div','left:0;top:0;width:1080px;height:1920px;background-image:linear-gradient(rgba(244,235,217,.06) 2px,transparent 2px),linear-gradient(90deg,rgba(244,235,217,.06) 2px,transparent 2px);background-size:60px 60px',' ',L.root);grid.className='mk-a';"
def LF(x, y, sc=1, extra=''):
    return "MK.el('div','left:%dpx;top:%dpx;width:%dpx;height:%dpx',LINE(100,200,LFIG()%s),L.root)" % (x, y, 100 * sc, 200 * sc, extra)

PAL.update({'t1': ('#6B6560', '#4a4540', '#2a1d14'), 't2': ('#C8944A', '#a57a35', '#2a1d14'), 'ref': ('#0F0E0C', '#2a2622', '#2a1d14')})
FIELD_JS = r"""
function FIELD(L,o){o=o||{};
 var sk=MK.el('div','left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#f2d9a6 0%,#e7b878 35%,#c98f52 62%,#5e7a3c 62.2%,#4a6230 100%)',' ',L.root);sk.className='mk-a';
 var sun=MK.el('div','left:760px;top:250px;width:160px;height:160px;border-radius:50%;background:#fbe7b8;box-shadow:0 0 120px 40px rgba(251,231,184,.5)',' ',L.root);sun.className='mk-a';
 var cr=MK.el('div','left:-40px;top:1050px;width:1160px;height:160px',' ',L.root);cr.className='mk-a';var ch='';for(var i=0;i<26;i++)ch+='<div class="cw" style="position:absolute;left:'+(i*45)+'px;top:'+(20+(i%3)*14)+'px;width:40px;height:90px"><svg viewBox="0 0 40 90" width="40" height="90"><circle cx="20" cy="16" r="13" fill="'+['#3d2817','#5a3b24','#2a1f17'][i%3]+'"/><rect x="6" y="30" width="28" height="60" rx="12" fill="'+['#8f3a24','#3e5a6b','#6B6560','#2f4a3a'][i%4]+'"/></svg></div>';cr.innerHTML=ch;
 var bt=MK.el('div','left:0;top:0;width:1080px;height:300px',' ',L.root);bt.className='mk-a';var bh='<svg viewBox="0 0 1080 300" width="1080" height="300"><path d="M-20 140 Q540 260 1100 140" fill="none" stroke="#3d2817" stroke-width="4"/>';for(var i=0;i<16;i++){var x=i*70,y=140+Math.sin(i/15*Math.PI)*118*.9;bh+='<path d="M'+x+' '+y+' l30 0 l-15 40z" fill="'+(i%2?'#F4EBD9':'#B84A2E')+'" stroke="#3d2817" stroke-width="2"/>'}bt.innerHTML=bh+'</svg>';
 for(var k=0;k<2;k++){var p=MK.el('div','left:'+(k?960:60)+'px;top:500px;width:60px;height:620px','<svg viewBox="0 0 60 620" width="60" height="620"><path d="M10 0 V620" stroke="#3d2817" stroke-width="8"/><path class="uf" d="M14 10 Q40 120 20 260 L50 250 Q70 120 40 10z" fill="#B84A2E"/><path d="M14 260 Q40 360 20 480 L50 470 Q70 360 40 260z" fill="#F4EBD9"/></svg>',L.root);p.className='mk-a'}
 L.on(function(t){var c=cr.querySelectorAll('.cw');for(var i=0;i<c.length;i++)c[i].style.transform='translateY('+(-Math.abs(Math.sin(t*(o.cheer||5)+i*.7))*(o.jump||10))+'px)';bt.style.transform='translateY('+(Math.sin(t*2)*3)+'px)'});}
function ROPE(L,y,getx){var r=MK.el('div','left:-40px;top:'+y+'px;width:1160px;height:24px;border-radius:12px;background:repeating-linear-gradient(60deg,#d9b27a 0 14px,#b98d55 14px 28px);border:3px solid #5a3b24',' ',L.root);r.className='mk-a';
 var rb=MK.el('div','left:0;top:'+(y-30)+'px;width:30px;height:84px;background:#B84A2E;border:3px solid #0F0E0C',' ',L.root);rb.className='mk-a';
 var ln=MK.el('div','left:538px;top:'+(y-80)+'px;width:4px;height:180px;background:#F4EBD9;opacity:.8',' ',L.root);ln.className='mk-a';
 L.on(function(t){var x=getx?getx(t):0;rb.style.transform='translateX('+(525+x)+'px)';r.style.transform='translateX('+x+'px)'});}
function TEAM(L,us,x0,dx,y,w,flip,lean){var vv=us.map(function(u,i){var e=FIG(L,u,x0+i*dx,y,w,flip);return e});
 L.on(function(t){for(var i=0;i<us.length;i++){var l=lean?lean(t,i):0;vv[i].style.transform=(flip?'scaleX(-1) ':'')+'rotate('+l+'deg)';ARM(us[i],'la',-70);ARM(us[i],'ra',-75)}});return vv}
"""
LT_ = "L.headline=true;"
T1 = [F('a%d' % i, 't1') for i in range(10)]
T2 = [F('b%d' % i, 't2', True) for i in range(6)]
def team1(prefix, n=10, y=880, w=130, x0=20, dx=48):
    us = [F('%s%d' % (prefix, i), 't1') for i in range(n)]
    return us

PAL.update({'kardi': ('#6B6560', '#4a4540', '#2a1d14'), 'jono': ('#B84A2E', '#8f3a24', '#2a1d14'), 'cs': ('#2f4a3a', '#22362a', '#2a1d14'),
            'p1': ('#3e5a6b', '#2d4350', '#2a1d14'), 'p2': ('#C8944A', '#a57a35', '#5a4a40'), 'p3': ('#8a5a3a', '#6a442c', '#2a1d14')})
KRISHNA = ('<svg viewBox="0 0 260 360" width="300" height="415"><rect x="40" y="200" width="180" height="170" rx="60" fill="#2f4a3a"/>'
           '<path d="M104 200 L130 246 L156 200Z" fill="#F4EBD9"/>'
           '<path d="M70 120 Q64 60 130 54 Q196 60 190 120 L196 196 Q170 176 172 130 L88 130 Q90 176 64 196Z" fill="#1e1a16"/>'
           '<rect x="112" y="160" width="36" height="40" fill="#C99A74"/><circle cx="130" cy="118" r="56" fill="#C99A74"/>'
           '<path d="M76 104 Q86 62 130 62 Q176 62 184 104 Q160 80 130 84 Q100 80 76 104Z" fill="#1e1a16"/>'
           '<circle cx="110" cy="122" r="5" fill="#0F0E0C"/><circle cx="150" cy="122" r="5" fill="#0F0E0C"/>'
           '<path d="M112 150 Q130 162 148 150" fill="none" stroke="#0F0E0C" stroke-width="4" stroke-linecap="round"/>'
           '<g transform="rotate(-8 200 300)"><rect x="150" y="256" width="96" height="116" rx="6" fill="#C8944A" stroke="#0F0E0C" stroke-width="5"/>'
           '<g fill="none" stroke="#0F0E0C" stroke-width="4"><circle cx="198" cy="292" r="9"/><path d="M180 320 q18 -14 36 0"/><path d="M176 340 h44"/></g></g></svg>')
SATE_JS = r"""
function STREET(L,o){o=o||{};var d=MK.el('div','left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#0d1420 0%,#1a1f2b 45%,#231d18 66%)',' ',L.root);d.className='mk-a';
 for(var i=0;i<24;i++){var s=MK.el('div','left:'+((i*137)%1040+20)+'px;top:'+((i*71)%380+120)+'px;width:4px;height:4px;border-radius:50%;background:#F4EBD9;opacity:'+(.2+(i%4)*.15),' ',L.root);s.className='mk-a';}
 var bh='<svg viewBox="0 0 1200 520" width="1200" height="520">';for(var i=0;i<9;i++){var x=i*140-20,h=220+((i*53)%160);bh+='<rect x="'+x+'" y="'+(520-h)+'" width="128" height="'+h+'" fill="'+(i%2?'#151a24':'#121722')+'"/>';for(var r=0;r<4;r++)for(var c=0;c<3;c++)if((i+r*3+c)%4!=0)bh+='<rect x="'+(x+16+c*38)+'" y="'+(520-h+24+r*48)+'" width="22" height="28" fill="'+((i+r+c)%3?'#2a2f3a':'#C8944A')+'" opacity=".7"/>'}
 bh+='</svg>';var b=MK.el('div','left:-60px;top:'+((o.gy||1100)-520)+'px;width:1200px;height:520px',bh,L.root);b.className='mk-a';
 var sw=MK.el('div','left:0;top:'+(o.gy||1100)+'px;width:1080px;height:90px;background:#3a332c;border-top:6px solid #0F0E0C',' ',L.root);sw.className='mk-a';
 var rd=MK.el('div','left:0;top:'+((o.gy||1100)+90)+'px;width:1080px;height:400px;background:#1c1c1e',' ',L.root);rd.className='mk-a';
 var ds=MK.el('div','left:-200px;top:'+((o.gy||1100)+230)+'px;width:1600px;height:10px;background:repeating-linear-gradient(90deg,#F4EBD9 0 80px,transparent 80px 160px);opacity:.6',' ',L.root);ds.className='mk-a';
 var lm=[];(o.lamps||[160,920]).forEach(function(x){var e=MK.el('div','left:'+(x-140)+'px;top:'+((o.gy||1100)-560)+'px;width:280px;height:560px','<svg viewBox="0 0 280 560" width="280" height="560"><path d="M140 560 V40 q0 -20 30 -20 h30" fill="none" stroke="#0F0E0C" stroke-width="10"/><rect x="186" y="14" width="40" height="18" rx="6" fill="#2A2824"/></svg>',L.root);e.className='mk-a';
  var g=MK.el('div','left:'+(x-60)+'px;top:'+((o.gy||1100)-560)+'px;width:280px;height:280px;border-radius:50%;background:radial-gradient(circle,rgba(251,231,184,.35),rgba(251,231,184,0) 65%)',' ',L.root);g.className='mk-a';lm.push(g)});
 L.on(function(t){ds.style.transform='translateX('+(-(t*(o.speed||0))%160)+'px)';lm.forEach(function(g,i){g.style.opacity=.85+.15*Math.sin(t*7+i*2)})});}
function CART(L,x,y,o){o=o||{};var front=o.front;
 var h='<svg viewBox="0 0 400 330" width="400" height="330" style="overflow:visible">';
 h+='<path d="M20 40 L380 40 L360 0 L40 0Z" fill="'+(o.roof||'#B84A2E')+'" stroke="#0F0E0C" stroke-width="5"/><path d="M60 40 V120 M340 40 V120" stroke="#5a3b24" stroke-width="8"/>';
 h+='<rect x="30" y="120" width="340" height="150" rx="8" fill="#E8D7B5" stroke="#0F0E0C" stroke-width="6"/><rect x="50" y="140" width="300" height="56" fill="'+(o.roof||'#B84A2E')+'"/>';
 h+='<text x="200" y="180" text-anchor="middle" font-family="Fraunces,serif" font-weight="800" font-size="34" fill="#F4EBD9">'+(o.name||'SATE')+'</text>';
 h+='<rect x="60" y="210" width="70" height="44" fill="#F4EBD9" stroke="#0F0E0C" stroke-width="4"/><rect x="150" y="210" width="70" height="44" fill="#F4EBD9" stroke="#0F0E0C" stroke-width="4"/>';
 h+='<circle cx="90" cy="290" r="36" fill="#2A2824" stroke="#0F0E0C" stroke-width="6"/><circle cx="90" cy="290" r="10" fill="#9a9590"/><circle cx="310" cy="290" r="36" fill="#2A2824" stroke="#0F0E0C" stroke-width="6"/><circle cx="310" cy="290" r="10" fill="#9a9590"/></svg>';
 var c=MK.el('div','left:'+x+'px;top:'+y+'px;width:400px;height:330px',h,L.root);c.className='mk-a';
 var gx=front?x+(o.side=='l'?-150:330):x+150, gy=front?y+150:y+40;
 var gl=MK.el('div','left:'+(gx-110)+'px;top:'+(gy-150)+'px;width:440px;height:300px;border-radius:50%;background:radial-gradient(circle,rgba(255,150,60,.55),rgba(255,150,60,0) 65%)',' ',L.root);gl.className='mk-a';
 var gr=MK.el('div','left:'+gx+'px;top:'+gy+'px;width:220px;height:90px','<svg viewBox="0 0 220 90" width="220" height="90" style="overflow:visible"><g class="fl">'+[0,1,2,3,4,5].map(function(i){return '<path d="M'+(20+i*34)+' 30 q10 -40 0 -60 q24 30 12 60z" fill="'+(i%2?'#F0C77E':'#E0703A')+'"/>'}).join('')+'</g><rect x="0" y="30" width="220" height="40" rx="6" fill="#2A2824" stroke="#0F0E0C" stroke-width="5"/>'+[0,1,2,3,4,5,6].map(function(i){return '<path d="M'+(14+i*30)+' 20 v34" stroke="#8a5a3a" stroke-width="4"/><rect x="'+(8+i*30)+'" y="14" width="14" height="22" rx="5" fill="#9a4a22"/>'}).join('')+'<path d="M30 70 L20 90 M190 70 L200 90" stroke="#0F0E0C" stroke-width="6"/></svg>',L.root);gr.className='mk-a';
 if(!front){gr.style.opacity=.0;gl.style.opacity=.15}
 var sm=[];for(var i=0;i<(o.n||16);i++){var e=MK.el('div','left:0;top:0;width:90px;height:90px;border-radius:50%;background:radial-gradient(circle,rgba(220,214,204,.55),rgba(220,214,204,0) 70%)',' ',L.root);e.className='mk-a';sm.push(e)}
 L.on(function(t){var fl=gr.querySelector('.fl');if(fl)fl.setAttribute('transform','translate(0,'+(Math.sin(t*20)*3)+') scale(1,'+(1+.15*Math.sin(t*13))+')');if(front)gl.style.opacity=.75+.25*Math.sin(t*11);
  var on=o.smokeAt==null||t>o.smokeAt;
  for(var i=0;i<sm.length;i++){var p=((t*.45+i/sm.length)%1),e=sm[i];if(!on){e.style.opacity=0;continue}
   if(o.smoke=='in'){var sx=gx+80-p*120,sy=gy-20-p*160;e.style.transform='translate('+(sx)+'px,'+sy+'px) scale('+(.5+p*.6)+')';e.style.opacity=(1-p)*.5}
   else{var dir=o.side=='l'?-1:1;var sx=gx+90+dir*p*(o.reach||520)+Math.sin(i)*40,sy=gy-30-p*120+Math.sin(p*6+i)*30;e.style.transform='translate('+sx+'px,'+sy+'px) scale('+(.7+p*2.2)+')';e.style.opacity=(1-p)*.75}}});
 return {c:c,gr:gr,gl:gl,gx:gx,gy:gy}}
function MOTOR(L,y,o){var h='<svg viewBox="0 0 220 150" width="220" height="150" style="overflow:visible"><circle cx="44" cy="120" r="26" fill="#2A2824" stroke="#0F0E0C" stroke-width="6"/><circle cx="176" cy="120" r="26" fill="#2A2824" stroke="#0F0E0C" stroke-width="6"/><path d="M40 112 L80 70 H150 L186 112 Z" fill="'+(o.c||'#3e5a6b')+'" stroke="#0F0E0C" stroke-width="5"/><path d="M150 70 L170 30 h20" stroke="#0F0E0C" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M90 70 Q96 20 120 10 Q140 20 130 70Z" fill="'+(o.r||'#8a5a3a')+'" stroke="#0F0E0C" stroke-width="4"/><circle cx="118" cy="0" r="18" fill="'+(o.hm||'#F4EBD9')+'" stroke="#0F0E0C" stroke-width="4"/><circle cx="196" cy="96" r="7" fill="#fbe7b8"/></svg>';
 var e=MK.el('div','left:0;top:'+y+'px;width:220px;height:150px',h,L.root);e.className='mk-a';
 L.on(function(t){var k=MK.pr(t,o.at||0,o.d||1.4),x=o.x0+(o.x1-o.x0)*(o.stop?MK.E.out(k):k);e.style.transform='translateX('+x+'px)'+(o.flip?' scaleX(-1)':'');e.style.opacity=t<(o.at||0)?0:1});return e}
function IC(n,s,c){c=c||'#F4EBD9';var P={eye:'<path d="M8 50 Q50 10 92 50 Q50 90 8 50Z"/><circle cx="50" cy="50" r="14" fill="'+c+'"/>',
 nose:'<path d="M50 12 C44 40 30 58 32 70 Q36 82 50 78 Q64 82 68 70 C70 58 56 40 50 12Z"/><path d="M38 72 q4 6 8 2 M62 72 q-4 6 -8 2"/>',
 ear:'<path d="M66 70 Q58 92 42 86 Q34 82 38 70 Q22 60 26 38 Q32 12 58 14 Q80 18 78 42 Q76 58 66 70Z"/><path d="M48 42 Q54 30 62 40 Q64 50 54 54"/>',
 hand:'<path d="M30 92 V48 Q30 40 38 40 Q46 40 46 48 V20 Q46 12 54 12 Q62 12 62 20 V46 Q62 38 70 38 Q78 38 78 46 V70 Q78 92 56 92Z"/>',
 tongue:'<path d="M16 34 Q50 56 84 34"/><path d="M30 42 Q30 86 50 86 Q70 86 70 42"/><path d="M50 50 V72"/>',
 music:'<path d="M36 76 V22 L76 14 V66"/><circle cx="28" cy="78" r="10" fill="'+c+'"/><circle cx="68" cy="68" r="10" fill="'+c+'"/>',
 spark:'<path d="M50 10 L58 42 L90 50 L58 58 L50 90 L42 58 L10 50 L42 42Z"/>',
 clock:'<circle cx="50" cy="50" r="38"/><path d="M50 26 V50 L66 60"/>',
 bag:'<path d="M18 36 H82 L76 90 H24Z"/><path d="M36 36 Q36 12 50 12 Q64 12 64 36"/>',
 pin:'<path d="M50 92 Q20 56 20 38 Q20 10 50 10 Q80 10 80 38 Q80 56 50 92Z"/><circle cx="50" cy="38" r="10"/>',
 scent:'<path d="M22 80 Q34 64 22 48 Q10 32 22 16 M50 80 Q62 64 50 48 Q38 32 50 16 M78 80 Q90 64 78 48 Q66 32 78 16"/>',
 shirt:'<path d="M34 12 L18 22 L8 44 L22 50 L26 40 V90 H74 V40 L78 50 L92 44 L82 22 L66 12 Q50 28 34 12Z"/>'};
 return '<svg viewBox="0 0 100 100" width="'+s+'" height="'+s+'"><g fill="none" stroke="'+c+'" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">'+P[n]+'</g></svg>'}
function ICO(L,n,x,y,s,c,at,o){o=o||{};var e=MK.el('div','left:'+x+'px;top:'+y+'px;width:'+s+'px;height:'+s+'px',IC(n,s,c),L.root);e.className='mk-a';
 L.on(function(t){var k=MK.pr(t,at,.35);e.style.opacity=k>0?(o.out!=null&&t>o.out?Math.max(0,1-(t-o.out)*3):1):0;e.style.transform='scale('+(.4+.6*MK.E.over(k))+') translateY('+(o.float?Math.sin(t*2.4)*6:0)+'px)'});return e}
function LBL(L,x,y,txt,at,o){o=o||{};var e=MK.el('div','left:'+x+'px;top:'+y+'px;padding:10px 22px;border-radius:999px;background:'+(o.bg||'#0F0E0C')+';color:'+(o.c||'#F4EBD9')+';font-size:'+(o.fs||30)+'px;letter-spacing:.05em;white-space:nowrap',txt,L.root);e.className='mk-a mk-mono';
 L.on(function(t){var k=MK.pr(t,at,.3);e.style.opacity=k*(o.out!=null&&t>o.out?Math.max(0,1-(t-o.out)*3):1);e.style.transform='translateY('+((1-MK.E.out(k))*16)+'px)'});return e}
function HL(L,html,at,o){o=o||{};var e=MK.el('div','left:96px;top:'+(o.y||290)+'px;width:888px;font-size:'+(o.fs||92)+'px;line-height:1.02;color:'+(o.c||'#F4EBD9'),html,L.root);e.className='mk-a mk-fr';L.headline=true;
 L.on(function(t){var k=at<=0?1:MK.pr(t,at,.35);e.style.opacity=k*(o.out!=null&&t>o.out?Math.max(0,1-(t-o.out)*3):1);e.style.transform='translateY('+((1-MK.E.out(k))*20)+'px)'});return e}
"""
PAL.update({'dad': ('#2f4a3a', '#22362a', '#2a1d14'), 'own': ('#B84A2E', '#8f3a24', '#2a1d14')})
SELIG = ('<svg viewBox="0 0 260 360" width="300" height="415"><rect x="40" y="200" width="180" height="170" rx="60" fill="#3e5a6b"/>'
         '<path d="M108 200 L130 248 L152 200Z" fill="#FBF8F3"/><path d="M124 206 h12 l-3 40 h-6z" fill="#C8944A"/>'
         '<rect x="112" y="160" width="36" height="40" fill="#F1C9A3"/><circle cx="130" cy="116" r="58" fill="#F1C9A3"/>'
         '<path d="M72 118 Q70 92 84 82 L92 110Z M188 118 Q190 92 176 82 L168 110Z" fill="#E8E1D5"/>'
         '<g fill="none" stroke="#0F0E0C" stroke-width="4"><rect x="94" y="108" width="30" height="22" rx="10"/><rect x="136" y="108" width="30" height="22" rx="10"/><path d="M124 118 h12"/></g>'
         '<path d="M106 150 Q130 168 154 150" fill="none" stroke="#0F0E0C" stroke-width="4" stroke-linecap="round"/>'
         '<g transform="rotate(-8 200 300)"><rect x="150" y="252" width="100" height="118" rx="6" fill="#C8944A" stroke="#0F0E0C" stroke-width="5"/>'
         '<circle cx="200" cy="300" r="24" fill="none" stroke="#0F0E0C" stroke-width="4"/><path d="M190 296 v2 M210 296 v2 M188 308 q12 10 24 0" stroke="#0F0E0C" stroke-width="4" fill="none" stroke-linecap="round"/></g></svg>')
SETANG_JS = r"""
function GANG(L,o){o=o||{};var dusk=o.dusk||0;
 var sk=MK.el('div','left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#f3c98c 0%,#e9a06a 32%,#c9765a 52%,#8a5a4a 62%)',' ',L.root);sk.className='mk-a';
 var sun=MK.el('div','left:620px;top:620px;width:220px;height:220px;border-radius:50%;background:#fbe0a8;box-shadow:0 0 140px 60px rgba(251,224,168,.55)',' ',L.root);sun.className='mk-a';
 var cols=['#E8D7B5','#d9a273','#C8944A','#b9a48c','#d8c3a0','#c88a6a'];
 function row(w,y0,sc,dark){var h='<svg viewBox="0 0 '+w+' 700" width="'+w+'" height="700">';for(var i=0;i*230<w;i++){var x=i*230,hh=260+((i*67)%90),c=cols[(i+(dark?3:0))%cols.length];
  h+='<rect x="'+(x+10)+'" y="'+(560-hh)+'" width="210" height="'+hh+'" fill="'+c+'" stroke="#0F0E0C" stroke-width="5"/><path d="M'+(x-6)+' '+(564-hh)+' L'+(x+115)+' '+(470-hh)+' L'+(x+236)+' '+(564-hh)+'Z" fill="'+(i%2?'#8f3a24':'#5a3b24')+'" stroke="#0F0E0C" stroke-width="5"/>';
  h+='<rect x="'+(x+36)+'" y="'+(600-hh)+'" width="60" height="60" fill="#3a2f26" stroke="#0F0E0C" stroke-width="4"/><rect class="wl" x="'+(x+40)+'" y="'+(604-hh)+'" width="52" height="52" fill="#F0C77E" opacity="'+(dusk?.9:.25)+'"/><rect x="'+(x+130)+'" y="'+(560-150)+'" width="64" height="150" fill="#5a3b24" stroke="#0F0E0C" stroke-width="4"/>';
  h+='<g stroke="#0F0E0C" stroke-width="4" fill="#E8D7B5">'+[0,1,2,3,4,5].map(function(k){return '<rect x="'+(x+8+k*38)+'" y="490" width="14" height="80" rx="3"/>'}).join('')+'<rect x="'+x+'" y="510" width="230" height="10"/></g>';
  if(i%3==1)h+='<path d="M'+(x+115)+' 570 V60" stroke="#3d2817" stroke-width="10"/><path d="M'+(x+75)+' 90 h80" stroke="#3d2817" stroke-width="8"/><path d="M'+(x+115)+' 80 Q'+(x+460)+' 200 '+(x+805)+' 80" fill="none" stroke="#0F0E0C" stroke-width="3"/>';
  if(i%3==0)h+='<path d="M'+(x+20)+' 430 Q'+(x+115)+' 460 '+(x+210)+' 430" fill="none" stroke="#0F0E0C" stroke-width="3"/><g class="jm">'+[0,1,2].map(function(k){return '<rect x="'+(x+50+k*50)+'" y="'+(436+k*4)+'" width="34" height="'+(44+k*8)+'" fill="'+['#B84A2E','#F4EBD9','#3e5a6b'][k]+'" stroke="#0F0E0C" stroke-width="3"/>'}).join('')+'</g>'}
  return h+'</svg>'}
 var W=3000;var far=MK.el('div','left:0;top:'+((o.gy||1200)-700)+'px;width:'+W+'px;height:700px',row(W,0,1,false),L.root);far.className='mk-a';
 var rd=MK.el('div','left:0;top:'+(o.gy||1200)+'px;width:1080px;height:720px;background:linear-gradient(#5a4f46,#2e2823)',' ',L.root);rd.className='mk-a';
 var sh=MK.el('div','left:0;top:'+(o.gy||1200)+'px;width:3000px;height:60px;background:repeating-linear-gradient(100deg,rgba(15,14,12,.18) 0 60px,transparent 60px 230px)',' ',L.root);sh.className='mk-a';
 var cat=MK.el('div','left:0;top:'+((o.gy||1200)-52)+'px;width:110px;height:60px','<svg viewBox="0 0 110 60" width="110" height="60"><path d="M10 40 Q4 10 20 20" stroke="#2a2622" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="50" cy="40" rx="32" ry="16" fill="#2a2622"/><circle cx="86" cy="30" r="14" fill="#2a2622"/><path d="M78 20 l4 -12 l6 10 M90 18 l6 -10 l2 12" fill="#2a2622"/><path d="M34 54 v6 M64 54 v6" stroke="#2a2622" stroke-width="6"/></svg>',L.root);cat.className='mk-a';
 var nt=MK.el('div','left:0;top:0;width:1080px;height:1920px;background:#0b1020;pointer-events:none',' ',L.root);nt.className='mk-a';
 L.on(function(t){var x=(o.scroll?o.scroll(t):0);far.style.transform='translateX('+(-(x%1840))+'px)';sh.style.transform='translateX('+(-(x*1.2%460))+'px)';
  var jm=far.querySelectorAll('.jm');for(var i=0;i<jm.length;i++)jm[i].setAttribute('transform','skewX('+(Math.sin(t*2+i)*4)+')');
  cat.style.transform='translateX('+(((t*70+(o.cat||0))%1400)-200)+'px)';cat.style.opacity=o.nocat?0:1;
  var d=typeof dusk=='function'?dusk(t):dusk;nt.style.opacity=d*.55;sun.style.transform='translateY('+(d*300)+'px)'});}
function BIKE(L,x,y,o){o=o||{};var id='bk'+Math.floor(Math.random()*1e6);
 var sp=function(c){var s='';for(var k=0;k<6;k++)s+='<path d="M'+c+' 200 l'+(Math.cos(k*Math.PI/3)*48).toFixed(1)+' '+(Math.sin(k*Math.PI/3)*48).toFixed(1)+'" stroke="#2a2622" stroke-width="3"/>';return s};
 var h='<svg viewBox="0 0 320 270" width="320" height="270" style="overflow:visible">';
 h+='<g id="'+id+'w1"><circle cx="70" cy="200" r="52" fill="none" stroke="#0F0E0C" stroke-width="10"/>'+sp(70)+'</g><g id="'+id+'w2"><circle cx="250" cy="200" r="52" fill="none" stroke="#0F0E0C" stroke-width="10"/>'+sp(250)+'</g>';
 h+='<path d="M70 200 L130 120 L225 120 L250 200 M130 120 L160 200 L225 120 M160 200 L70 200" fill="none" stroke="#B84A2E" stroke-width="12" stroke-linejoin="round"/><path d="M225 120 L215 78" stroke="#0F0E0C" stroke-width="9"/><path d="M196 74 h40" stroke="#0F0E0C" stroke-width="10" stroke-linecap="round"/><rect x="108" y="102" width="52" height="16" rx="8" fill="#0F0E0C"/><circle cx="160" cy="200" r="14" fill="#2a2622"/>';
 if(!o.empty){h+='<path d="M134 104 L160 200" stroke="#3e5a6b" stroke-width="20" stroke-linecap="round"/><path d="M134 104 L176 210" stroke="#2a2622" stroke-width="0"/>';
  h+='<rect x="118" y="30" width="44" height="78" rx="20" fill="#C8944A" stroke="#0F0E0C" stroke-width="4"/><path d="M150 50 L210 76" stroke="#C8944A" stroke-width="16" stroke-linecap="round"/><circle cx="212" cy="76" r="9" fill="#F1C9A3"/>';
  h+='<circle cx="146" cy="6" r="30" fill="#F1C9A3" stroke="#0F0E0C" stroke-width="3"/><path d="M116 0 Q120 -30 150 -26 Q176 -22 176 4 Q160 -10 138 -8 Q124 -6 116 0Z" fill="#2a1d14"/><circle cx="158" cy="4" r="3.5" fill="#0F0E0C"/><path id="'+id+'m" d="M150 18 Q160 24 168 18" fill="none" stroke="#0F0E0C" stroke-width="3" stroke-linecap="round"/>';
  h+='<path id="'+id+'hr" d="M118 -6 q-20 4 -34 -2" stroke="#2a1d14" stroke-width="6" fill="none" stroke-linecap="round" opacity="0"/>'}
 h+='</svg>';var e=MK.el('div','left:'+x+'px;top:'+y+'px;width:320px;height:270px;transform-origin:160px 250px',h,L.root);e.className='mk-a';
 return {e:e,set:function(tilt,ang,dx,smile,hair){e.style.transform='translateX('+(dx||0)+'px) rotate('+tilt+'deg)';var a=document.getElementById(id+'w1'),b=document.getElementById(id+'w2');if(a)a.setAttribute('transform','rotate('+ang+' 70 200)');if(b)b.setAttribute('transform','rotate('+ang+' 250 200)');
  var m=document.getElementById(id+'m');if(m&&smile!=null)m.setAttribute('d',smile>0?'M150 16 Q160 '+(18+smile*10)+' 168 16':'M150 20 Q160 '+(20+smile*6)+' 168 20');var hr=document.getElementById(id+'hr');if(hr)hr.setAttribute('opacity',hair?1:0)}}}
function HAND(sz,c){c=c||'#F1C9A3';return '<svg viewBox="0 0 220 200" width="'+sz+'" height="'+(sz*200/220)+'" style="overflow:visible"><path d="M60 -40 L84 60 L150 60 L170 -40Z" fill="#2f4a3a" stroke="#0F0E0C" stroke-width="5"/><path d="M50 60 Q46 40 70 40 L160 40 Q190 40 186 70 L184 150 Q182 176 156 176 L80 176 Q50 176 50 150Z" fill="'+c+'" stroke="#0F0E0C" stroke-width="5"/>'+[0,1,2,3].map(function(i){return '<path d="M'+(70+i*28)+' 176 Q'+(70+i*28)+' 196 '+(84+i*28)+' 196 Q'+(98+i*28)+' 196 '+(98+i*28)+' 176" fill="'+c+'" stroke="#0F0E0C" stroke-width="5"/>'}).join('')+'<path d="M50 100 Q20 110 30 140 Q40 160 70 150" fill="'+c+'" stroke="#0F0E0C" stroke-width="5"/></svg>'}
function GRIP(L,x,y,w,lab,at,o){o=o||{};var e=MK.el('div','left:'+x+'px;top:'+y+'px;width:'+w+'px;height:260px','<div style="position:absolute;left:0;top:150px;width:'+w+'px;height:44px;border-radius:22px;background:#2a2622;border:5px solid #0F0E0C"></div><div style="position:absolute;left:'+(w/2-110)+'px;top:40px">'+HAND(220)+'</div>'+(lab?'<div class="mk-mono" style="position:absolute;left:0;top:220px;width:'+w+'px;text-align:center;font-size:28px;color:'+(o.c||'#F4EBD9')+';letter-spacing:.08em">'+lab+'</div>':''),L.root);e.className='mk-a';
 L.on(function(t){var k=MK.pr(t,at,.4);e.style.opacity=k>0?1:0;e.style.transform='translateY('+((1-MK.E.over(k))*-160)+'px)'});return e}
"""
PAL.update({'ratna': ('#B84A2E', '#8f3a24', '#2a1d14'), 'b1': ('#3e5a6b', '#2d4350', '#2a1d14'), 'b2': ('#2f4a3a', '#22362a', '#2a1d14'), 'b3': ('#C8944A', '#a57a35', '#2a1d14')})
HIGG = ('<svg viewBox="0 0 260 360" width="300" height="415"><rect x="40" y="200" width="180" height="170" rx="60" fill="#2A2824"/>'
        '<path d="M106 200 L130 250 L154 200Z" fill="#FBF8F3"/><path d="M124 206 h12 l-3 40 h-6z" fill="#B84A2E"/>'
        '<rect x="112" y="160" width="36" height="40" fill="#F1C9A3"/><circle cx="130" cy="116" r="58" fill="#F1C9A3"/>'
        '<path d="M72 108 Q74 56 130 54 Q186 56 188 108 Q176 76 150 74 Q130 86 110 76 Q86 80 72 108Z" fill="#9a9590"/>'
        '<g fill="none" stroke="#0F0E0C" stroke-width="4"><rect x="94" y="108" width="30" height="22" rx="4"/><rect x="136" y="108" width="30" height="22" rx="4"/><path d="M124 118 h12"/></g>'
        '<path d="M110 150 Q130 162 150 150" fill="none" stroke="#0F0E0C" stroke-width="4" stroke-linecap="round"/>'
        '<g transform="rotate(-8 200 300)"><rect x="150" y="252" width="100" height="118" rx="6" fill="#C8944A" stroke="#0F0E0C" stroke-width="5"/>'
        '<path d="M174 300 l12 -16 l12 16 M210 284 v28 l-10 -8 M210 312 l10 -8" stroke="#0F0E0C" stroke-width="4" fill="none" stroke-linecap="round"/></g></svg>')
PASAR_JS = r"""
function PASAR(L,o){o=o||{};
 var sk=MK.el('div','left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#f6e7c8 0%,#efd3a0 40%,#d9b27a 60%)',' ',L.root);sk.className='mk-a';
 var sun=MK.el('div','left:120px;top:240px;width:150px;height:150px;border-radius:50%;background:#fbf1d6;box-shadow:0 0 120px 50px rgba(251,241,214,.7)',' ',L.root);sun.className='mk-a';
 var bh='<svg viewBox="0 0 2200 520" width="2200" height="520">';for(var i=0;i<10;i++){var x=i*220;var c=i%2?'#B84A2E':'#3e5a6b';
  bh+='<rect x="'+(x+20)+'" y="240" width="180" height="280" fill="#8a6a4a" stroke="#0F0E0C" stroke-width="4"/>';
  bh+='<path d="M'+x+' 240 L'+(x+110)+' 160 L'+(x+220)+' 240Z" fill="'+c+'" stroke="#0F0E0C" stroke-width="4"/>'+[0,1,2,3].map(function(k){return '<path d="M'+(x+k*55)+' 240 q27 26 55 0" fill="'+(k%2?'#F4EBD9':c)+'" stroke="#0F0E0C" stroke-width="3"/>'}).join('');
  bh+='<rect x="'+(x+40)+'" y="380" width="60" height="44" fill="#C8944A" stroke="#0F0E0C" stroke-width="3"/><rect x="'+(x+110)+'" y="392" width="70" height="32" fill="#2f4a3a" stroke="#0F0E0C" stroke-width="3"/><circle cx="'+(x+150)+'" cy="300" r="14" fill="#6f9a5a" stroke="#0F0E0C" stroke-width="3"/>'}
 bh+='</svg>';var b=MK.el('div','left:0;top:'+((o.gy||1180)-520)+'px;width:2200px;height:520px',bh,L.root);b.className='mk-a';
 var gr=MK.el('div','left:0;top:'+(o.gy||1180)+'px;width:1080px;height:740px;background:linear-gradient(#7d6650,#4a3b2e)',' ',L.root);gr.className='mk-a';
 var bt=MK.el('div','left:0;top:120px;width:1080px;height:120px','<svg viewBox="0 0 1080 120" width="1080" height="120"><path d="M-10 30 Q540 120 1090 30" fill="none" stroke="#3d2817" stroke-width="4"/>'+Array.apply(null,Array(14)).map(function(_,i){var x=40+i*75,y=30+Math.sin(i/13*Math.PI)*42;return '<path d="M'+x+' '+y+' l18 34 l18 -34z" fill="'+['#B84A2E','#F4EBD9','#C8944A'][i%3]+'" stroke="#0F0E0C" stroke-width="2"/>'}).join('')+'</svg>',L.root);bt.className='mk-a';
 L.on(function(t){b.style.transform='translateX('+(-(t*(o.speed||8))%440)+'px)';bt.style.transform='translateY('+(Math.sin(t*2)*3)+'px)'});}
function KRD(c,pat,sz){sz=sz||200;var id='p'+Math.floor(Math.random()*1e6);var p=pat?'<defs><pattern id="'+id+'" width="26" height="26" patternUnits="userSpaceOnUse"><rect width="26" height="26" fill="'+c+'"/><circle cx="13" cy="13" r="5" fill="#F4EBD9"/><path d="M0 0 l26 26" stroke="#0F0E0C" stroke-width="1.5" opacity=".3"/></pattern></defs>':'';
 return '<svg viewBox="0 0 200 240" width="'+sz+'" height="'+(sz*1.2)+'" style="overflow:visible">'+p+'<path d="M100 6 V24" stroke="#0F0E0C" stroke-width="5"/><path d="M60 30 Q100 6 140 30" fill="none" stroke="#0F0E0C" stroke-width="6"/><path d="M100 30 Q30 40 26 120 Q20 200 10 236 L190 236 Q180 200 174 120 Q170 40 100 30Z" fill="'+(pat?'url(#'+id+')':c)+'" stroke="#0F0E0C" stroke-width="5"/><ellipse cx="100" cy="104" rx="38" ry="46" fill="#F4EBD9" stroke="#0F0E0C" stroke-width="4"/></svg>'}
function JAMU(sz){sz=sz||140;return '<svg viewBox="0 0 120 220" width="'+sz+'" height="'+(sz*220/120)+'"><rect x="44" y="6" width="32" height="26" rx="4" fill="#5a3b24" stroke="#0F0E0C" stroke-width="4"/><path d="M40 32 h40 v20 Q104 62 104 100 V200 Q104 214 90 214 H30 Q16 214 16 200 V100 Q16 62 40 52Z" fill="#C8944A" stroke="#0F0E0C" stroke-width="5"/><rect x="24" y="110" width="72" height="60" rx="6" fill="#F4EBD9" stroke="#0F0E0C" stroke-width="4"/><path d="M60 158 Q40 140 52 122 Q66 130 60 158Z M60 158 Q78 142 72 122" fill="#6f9a5a" stroke="#0F0E0C" stroke-width="3"/></svg>'}
function PROD(L,kind,x,y,sz,at,o){o=o||{};var h=kind=='motif'?KRD('#B84A2E',true,sz):kind=='adem'?KRD('#7FA9BC',false,sz):JAMU(sz*.7);
 var e=MK.el('div','left:'+x+'px;top:'+y+'px;width:'+sz+'px;height:'+(sz*1.3)+'px',h,L.root);e.className='mk-a';
 if(kind=='adem'){var w=MK.el('div','left:'+(x-40)+'px;top:'+(y+40)+'px;width:'+(sz+80)+'px;height:'+sz+'px','<svg viewBox="0 0 280 200" width="'+(sz+80)+'" height="'+sz+'"><g fill="none" stroke="#7FA9BC" stroke-width="6" stroke-linecap="round"><path class="w1" d="M10 40 q30 -16 60 0"/><path class="w2" d="M200 90 q30 -16 60 0"/><path class="w3" d="M20 150 q30 -16 60 0"/></g></svg>',L.root);w.className='mk-a';o.wind=w}
 L.on(function(t){var k=MK.pr(t,at,.4);e.style.opacity=k>0?1:0;e.style.transform='translateY('+((1-MK.E.over(k))*60)+'px) rotate('+(Math.sin(t*2+x)*(o.sway||2))+'deg)';if(o.wind){o.wind.style.opacity=k>0?(.6+.4*Math.sin(t*4)):0;o.wind.style.transform='translateX('+(Math.sin(t*3)*10)+'px)'}});return e}
function VENN(L,y,o){o=o||{};var a=MK.el('div','left:120px;top:'+y+'px;width:540px;height:540px;border-radius:50%;border:6px solid #F0C77E;background:rgba(240,199,126,.12)',' ',L.root);a.className='mk-a';
 var b=MK.el('div','left:420px;top:'+y+'px;width:540px;height:540px;border-radius:50%;border:6px solid #7FA9BC;background:rgba(127,169,188,.12)',' ',L.root);b.className='mk-a';
 var la=MK.el('div','left:150px;top:'+(y+230)+'px;width:260px;text-align:center;font-size:34px;color:#F0C77E;line-height:1.1','MARKET<br>FIT',L.root);la.className='mk-a mk-fr';
 var lb=MK.el('div','left:670px;top:'+(y+230)+'px;width:260px;text-align:center;font-size:34px;color:#7FA9BC;line-height:1.1','PROBLEM-<br>SOLUTION FIT',L.root);lb.className='mk-a mk-fr';
 var hz=MK.el('div','left:420px;top:'+(y+170)+'px;width:240px;height:200px;text-align:center;color:#F4EBD9;font-size:40px;line-height:1.1;padding-top:40px;box-sizing:border-box','★<br>HERO',L.root);hz.className='mk-a mk-fr';
 L.on(function(t){var ka=MK.E.over(MK.pr(t,o.a||0,.5)),kb=MK.E.over(MK.pr(t,o.b||0,.5));a.style.transform='scale('+ka+')';la.style.opacity=ka;b.style.transform='scale('+kb+')';lb.style.opacity=kb;
  var h=o.h==null?0:MK.pr(t,o.h,.4);hz.style.opacity=h;hz.style.transform='scale('+(.6+.4*MK.E.over(h)+.04*Math.sin(t*5)*h)+')';hz.style.textShadow=h>0?'0 0 30px rgba(240,199,126,.9)':'none'});}
"""
def ST(t, c='#C8944A'): return t.replace('*', '<span style="color:%s">' % c, 1).replace('*', '</span>', 1)
PAL.update({'ayah': ('#2f4a3a', '#22362a', '#2a1d14'), 'anak': ('#C8944A', '#a57a35', '#2a1d14'), 'own7': ('#B84A2E', '#8f3a24', '#2a1d14')})
NEWT = ('<svg viewBox="0 0 260 360" width="300" height="415"><rect x="40" y="200" width="180" height="170" rx="60" fill="#B84A2E"/>'
        '<path d="M108 200 L130 244 L152 200Z" fill="#F4EBD9"/>'
        '<rect x="112" y="160" width="36" height="40" fill="#F1C9A3"/><circle cx="130" cy="116" r="56" fill="#F1C9A3"/>'
        '<path d="M70 130 Q60 56 130 52 Q200 56 190 130 Q186 96 160 84 Q130 98 100 84 Q76 96 70 130Z" fill="#8a5a3a"/>'
        '<circle cx="110" cy="120" r="5" fill="#0F0E0C"/><circle cx="150" cy="120" r="5" fill="#0F0E0C"/>'
        '<path d="M112 148 Q130 160 148 148" fill="none" stroke="#0F0E0C" stroke-width="4" stroke-linecap="round"/>'
        '<g transform="rotate(-8 200 300)"><rect x="150" y="256" width="100" height="112" rx="6" fill="#C8944A" stroke="#0F0E0C" stroke-width="5"/>'
        '<path d="M178 330 V284 L218 276 V322" fill="none" stroke="#0F0E0C" stroke-width="5"/><circle cx="172" cy="332" r="8" fill="#0F0E0C"/><circle cx="212" cy="324" r="8" fill="#0F0E0C"/></g></svg>')
TERAS_JS = r"""
function TERAS(L,o){o=o||{};
 var w=MK.el('div','left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#e9c891,#d9a86a 55%,#b57a4a)',' ',L.root);w.className='mk-a';
 var wall=MK.el('div','left:0;top:430px;width:1080px;height:720px;background:#E8D7B5;border-top:10px solid #5a3b24',' ',L.root);wall.className='mk-a';
 var win=MK.el('div','left:620px;top:520px;width:340px;height:300px;background:linear-gradient(#f6d79c,#e9a06a);border:12px solid #5a3b24;box-shadow:inset 0 0 0 6px #8a5a3a','<div style="position:absolute;left:158px;top:0;width:12px;height:100%;background:#5a3b24"></div><div style="position:absolute;left:0;top:136px;width:100%;height:12px;background:#5a3b24"></div>',L.root);win.className='mk-a';
 var lamp=MK.el('div','left:500px;top:430px;width:80px;height:200px','<svg viewBox="0 0 80 200" width="80" height="200"><path d="M40 0 V100" stroke="#0F0E0C" stroke-width="4"/><path d="M14 140 Q40 90 66 140Z" fill="#C8944A" stroke="#0F0E0C" stroke-width="4"/></svg>',L.root);lamp.className='mk-a';
 var gl=MK.el('div','left:380px;top:480px;width:320px;height:320px;border-radius:50%;background:radial-gradient(circle,rgba(251,224,168,.6),rgba(251,224,168,0) 70%)',' ',L.root);gl.className='mk-a';
 var pot=MK.el('div','left:60px;top:900px;width:160px;height:260px','<svg viewBox="0 0 160 260" width="160" height="260"><path d="M80 170 Q20 120 30 40 Q70 80 80 150 Q90 60 130 30 Q140 120 80 170Z" fill="#6f9a5a" stroke="#0F0E0C" stroke-width="4"/><path d="M40 170 h80 l-12 86 h-56z" fill="#B84A2E" stroke="#0F0E0C" stroke-width="5"/></svg>',L.root);pot.className='mk-a';
 var fl=MK.el('div','left:0;top:1150px;width:1080px;height:770px;background:repeating-linear-gradient(90deg,#8a5a3a 0 140px,#7a4e32 140px 280px)',' ',L.root);fl.className='mk-a';
 var tb=MK.el('div','left:300px;top:1000px;width:480px;height:220px','<svg viewBox="0 0 480 220" width="480" height="220"><rect x="0" y="0" width="480" height="40" rx="8" fill="#5a3b24" stroke="#0F0E0C" stroke-width="5"/><path d="M40 40 V220 M440 40 V220" stroke="#5a3b24" stroke-width="18"/><rect x="190" y="-34" width="56" height="34" rx="6" fill="#F4EBD9" stroke="#0F0E0C" stroke-width="4"/><path d="M246 -26 q20 0 20 12 q0 12 -20 12" fill="none" stroke="#0F0E0C" stroke-width="4"/></svg>',L.root);tb.className='mk-a';
 L.on(function(t){lamp.style.transform='rotate('+(Math.sin(t*1.4)*3)+'deg)';lamp.style.transformOrigin='40px 0';gl.style.opacity=.7+.3*Math.sin(t*3)});}
function TOK(L,x,y,at,o){o=o||{};var e=MK.el('div','left:'+x+'px;top:'+y+'px;font-size:'+(o.fs||64)+'px;color:'+(o.c||'#0F0E0C')+';transform:rotate('+(o.r||-8)+'deg)','tok',L.root);e.className='mk-a mk-ca';
 L.on(function(t){var k=MK.pr(t,at,.12);e.style.opacity=t>at&&t<at+(o.d||.7)?1:0;e.style.transform='rotate('+(o.r||-8)+'deg) scale('+(1.4-.4*k)+')'});return e}
function THINK(L,x,y,w,h,html,at,o){o=o||{};var e=MK.el('div','left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+h+'px;border-radius:50%;background:'+(o.bg||'#F4EBD9')+';border:5px solid #0F0E0C;overflow:hidden;display:flex;align-items:center;justify-content:center',html,L.root);e.className='mk-a';
 var d1=MK.el('div','left:'+(x+(o.tx||w*.2))+'px;top:'+(y+h+10)+'px;width:34px;height:34px;border-radius:50%;background:'+(o.bg||'#F4EBD9')+';border:4px solid #0F0E0C',' ',L.root);d1.className='mk-a';
 var d2=MK.el('div','left:'+(x+(o.tx||w*.2)+(o.dx||-30))+'px;top:'+(y+h+56)+'px;width:20px;height:20px;border-radius:50%;background:'+(o.bg||'#F4EBD9')+';border:4px solid #0F0E0C',' ',L.root);d2.className='mk-a';
 L.on(function(t){var k=MK.E.over(MK.pr(t,at,.4));[e,d1,d2].forEach(function(q){q.style.opacity=k>0?1:0});e.style.transform='scale('+(.5+.5*k)+')'});return e}
function NOTES(n,c){var s='';var cl=['#B84A2E','#C8944A','#3e5a6b','#6f9a5a','#B84A2E'];for(var i=0;i<n;i++)s+='<span class="nt" style="display:inline-block;font-size:70px;color:'+(c||cl[i%5])+';margin:0 6px">'+(i%2?'♪':'♫')+'</span>';return s}
function BALLOONS(){var cl=['#6f9a5a','#B84A2E','#C8944A','#3e5a6b','#E8E1D5'];return '<svg viewBox="0 0 300 220" width="300" height="220">'+cl.map(function(c,i){var x=40+i*55,y=70+(i%2)*20;return '<path d="M'+x+' '+(y+44)+' Q'+(x+10)+' '+(y+100)+' '+(x-6)+' 210" stroke="#0F0E0C" stroke-width="2" fill="none"/><ellipse cx="'+x+'" cy="'+y+'" rx="28" ry="36" fill="'+c+'" stroke="#0F0E0C" stroke-width="3"/>'}).join('')+'</svg>'}
function NOTEANIM(L,root){L.on(function(t){var ns=root.querySelectorAll('.nt');for(var i=0;i<ns.length;i++)ns[i].style.transform='translateY('+(Math.sin(t*5+i)*8)+'px)'})}
"""
EMH = lambda s, c='#C8944A': json.dumps(s.replace('*', '<span style="color:%s">' % c, 1).replace('*', '</span>', 1))
PAL.update({'eko': ('#3e5a6b', '#2d4350', '#2a1d14'), 'pel': ('#C8944A', '#a57a35', '#2a1d14'), 'pel2': ('#B84A2E', '#8f3a24', '#2a1d14'), 'pel3': ('#2f4a3a', '#22362a', '#2a1d14')})
NUNES = ('<svg viewBox="0 0 260 360" width="300" height="415"><rect x="40" y="200" width="180" height="170" rx="60" fill="#2f4a3a"/>'
         '<path d="M108 200 L130 248 L152 200Z" fill="#FBF8F3"/><path d="M124 206 h12 l-3 40 h-6z" fill="#C8944A"/>'
         '<rect x="112" y="160" width="36" height="40" fill="#E8B98F"/><circle cx="130" cy="116" r="56" fill="#E8B98F"/>'
         '<path d="M74 110 Q76 56 130 56 Q184 56 186 110 Q170 80 130 82 Q92 80 74 110Z" fill="#2a1d14"/>'
         '<g fill="none" stroke="#0F0E0C" stroke-width="4"><rect x="94" y="108" width="30" height="22" rx="8"/><rect x="136" y="108" width="30" height="22" rx="8"/><path d="M124 118 h12"/></g>'
         '<path d="M110 150 Q130 162 150 150" fill="none" stroke="#0F0E0C" stroke-width="4" stroke-linecap="round"/>'
         '<g transform="rotate(-8 200 300)"><rect x="146" y="262" width="110" height="80" rx="8" fill="#F4EBD9" stroke="#0F0E0C" stroke-width="5"/>'
         '<circle cx="168" cy="290" r="9" fill="#B84A2E"/><circle cx="192" cy="290" r="9" fill="#B84A2E"/><circle cx="216" cy="290" r="9" fill="none" stroke="#0F0E0C" stroke-width="3"/><circle cx="240" cy="290" r="9" fill="none" stroke="#0F0E0C" stroke-width="3"/>'
         '<circle cx="168" cy="318" r="9" fill="none" stroke="#0F0E0C" stroke-width="3"/><circle cx="192" cy="318" r="9" fill="none" stroke="#0F0E0C" stroke-width="3"/></g></svg>')
CUCI_JS = r"""
function CUCIAN(L,o){o=o||{};
 var w=MK.el('div','left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#cfe0e6,#a9c4cf 40%,#7fa9bc 60%)',' ',L.root);w.className='mk-a';
 var sg=MK.el('div','left:0;top:420px;width:1080px;height:760px;background:repeating-linear-gradient(90deg,#9aa7ad 0 36px,#7f8c92 36px 44px);border-top:10px solid #3d4a50',' ',L.root);sg.className='mk-a';
 var bn=MK.el('div','left:200px;top:470px;width:680px;padding:20px 0;text-align:center;background:#B84A2E;border:6px solid #0F0E0C;color:#F4EBD9;font-size:60px;transform:rotate(-1deg)','CUCI MOTOR EKO',L.root);bn.className='mk-a mk-fr';
 var fl=MK.el('div','left:0;top:1180px;width:1080px;height:740px;background:repeating-linear-gradient(0deg,#5f6e74 0 2px,#6b7b82 2px 120px)',' ',L.root);fl.className='mk-a';
 var pd=MK.el('div','left:240px;top:1210px;width:600px;height:60px;border-radius:50%;background:rgba(207,224,230,.45)',' ',L.root);pd.className='mk-a';
 var em=MK.el('div','left:860px;top:1060px;width:140px;height:140px','<svg viewBox="0 0 140 140" width="140" height="140"><path d="M20 30 h100 l-12 104 h-76z" fill="#3e5a6b" stroke="#0F0E0C" stroke-width="5"/><path d="M20 30 Q70 -10 120 30" fill="none" stroke="#0F0E0C" stroke-width="5"/><ellipse cx="70" cy="30" rx="50" ry="10" fill="#F4EBD9"/></svg>',L.root);em.className='mk-a';
 L.on(function(t){pd.style.opacity=.6+.3*Math.sin(t*2)});}
function SCOOT(L,x,y,s,c){var e=MK.el('div','left:'+x+'px;top:'+y+'px;width:'+(320*s)+'px;height:'+(220*s)+'px','<svg viewBox="0 0 320 220" width="'+(320*s)+'" height="'+(220*s)+'"><circle cx="64" cy="176" r="38" fill="#2A2824" stroke="#0F0E0C" stroke-width="8"/><circle cx="256" cy="176" r="38" fill="#2A2824" stroke="#0F0E0C" stroke-width="8"/><path d="M60 164 L110 100 H220 L270 164 Z" fill="'+(c||'#B84A2E')+'" stroke="#0F0E0C" stroke-width="6"/><path d="M220 100 L246 40 h26" stroke="#0F0E0C" stroke-width="9" fill="none" stroke-linecap="round"/><rect x="110" y="80" width="80" height="22" rx="10" fill="#2A2824"/><circle cx="282" cy="132" r="10" fill="#fbe7b8"/></svg>',L.root);e.className='mk-a';return e}
function SPRAY(L,x,y,on){var d=[];for(var i=0;i<22;i++){var e=MK.el('div','left:0;top:0;width:12px;height:12px;border-radius:50%;background:#e9f4f8;border:2px solid #7fa9bc',' ',L.root);e.className='mk-a';d.push(e)}
 var f=[];for(var i=0;i<10;i++){var e=MK.el('div','left:0;top:0;width:44px;height:44px;border-radius:50%;background:rgba(255,255,255,.85);border:3px solid #cfe0e6',' ',L.root);e.className='mk-a';f.push(e)}
 L.on(function(t){var o=typeof on=='function'?on(t):1;for(var i=0;i<d.length;i++){var p=((t*1.6+i/d.length)%1);d[i].style.transform='translate('+(x+p*260)+'px,'+(y+p*90+Math.sin(i*7)*30*p)+'px)';d[i].style.opacity=o*(1-p)}
  for(var i=0;i<f.length;i++){var q=((t*.4+i/f.length)%1);f[i].style.transform='translate('+(x+180+Math.sin(i*3)*120)+'px,'+(y+60-q*80)+'px) scale('+(.4+q)+')';f[i].style.opacity=o*(q<.9?1:0)}});}
function CARD(L,x,y,o){o=o||{};var n=o.n||8,cols=o.cols||(n>8?5:4),W=o.w||520,id='cd'+Math.floor(Math.random()*1e6);
 var c='';for(var i=0;i<n;i++)c+='<div id="'+id+'s'+i+'" style="width:'+(W/cols-40)+'px;height:'+(W/cols-40)+'px;border-radius:50%;border:4px dashed #6B6560;display:flex;align-items:center;justify-content:center;font:800 '+(W/cols*.38)+'px/1 Fraunces,serif;color:#F4EBD9;'+(i==n-1?'border-color:#C8944A;':'')+'">'+(i==n-1?'<span style="color:#C8944A;font-size:.42em">GRATIS</span>':'')+'</div>';
 var e=MK.el('div','left:'+x+'px;top:'+y+'px;width:'+W+'px;padding:26px;background:#F4EBD9;border:6px solid #0F0E0C;border-radius:24px;box-sizing:border-box;transform:rotate('+(o.rot||-2)+'deg)','<div class="mk-mono" style="font-size:'+(W/22)+'px;color:#B84A2E">KARTU PELANGGAN</div><div class="mk-fr" style="font-size:'+(W/11)+'px;line-height:1.05;margin:6px 0 18px">'+(o.title||'Cuci 8x, gratis 1')+'</div><div style="display:grid;grid-template-columns:repeat('+cols+',1fr);gap:18px;justify-items:center">'+c+'</div>',L.root);e.className='mk-a';
 L.on(function(t){var k=o.at==null?1:MK.E.over(MK.pr(t,o.at,.4));e.style.opacity=k>0?1:0;e.style.transform='rotate('+(o.rot||-2)+'deg) scale('+(.6+.4*k)+')';
  var f=typeof o.fill=='function'?o.fill(t):(o.fill||0);for(var i=0;i<n;i++){var s=document.getElementById(id+'s'+i);if(!s)continue;var on=i<Math.floor(f);var p=Math.min(1,Math.max(0,(f-i)));
   s.style.background=on||p>0?'#B84A2E':'transparent';s.style.borderStyle=on||p>0?'solid':'dashed';s.style.borderColor=on||p>0?'#0F0E0C':(i==n-1?'#C8944A':'#6B6560');s.style.transform=(p>0&&p<1)?'scale('+(1.6-.6*p)+') rotate('+(-20*(1-p))+'deg)':'none';if(i<n-1)s.innerHTML=on||p>0?'✓':''}});return e}
function BIN(L,x,y){var e=MK.el('div','left:'+x+'px;top:'+y+'px;width:260px;height:320px','<svg viewBox="0 0 260 320" width="260" height="320"><path d="M30 80 h200 l-20 230 h-160z" fill="#6B6560" stroke="#0F0E0C" stroke-width="6"/><rect x="16" y="56" width="228" height="30" rx="8" fill="#4a4540" stroke="#0F0E0C" stroke-width="6"/><path d="M80 120 v160 M130 120 v160 M180 120 v160" stroke="#4a4540" stroke-width="6"/></svg>',L.root);e.className='mk-a';return e}
"""
EMH8 = lambda s, c='#B84A2E': json.dumps(s.replace('*', '<span style="color:%s">' % c, 1).replace('*', '</span>', 1))
# 0 TEACH HOOK
w0d = W(0, 'dua', 5.2)
scene(0, R("""CUCIAN(L);var dim=MK.el('div','left:0;top:0;width:1080px;height:1920px;background:rgba(15,14,12,.35)',' ',L.root);dim.className='mk-a';
var bnh=MK.el('div','left:0;top:440px;width:1080px;height:140px;background:#7f8c92',' ',L.root);bnh.className='mk-a';HL(L,@H@,0,{y:250,fs:84,c:'#F4EBD9'});
CARD(L,230,660,{n:10,title:'Cuci 10x, gratis 1',w:620,fill:function(t){return t<@D@-.3?0:Math.min(2,(t-@D@+.3)*5)}});
var bk=MK.el('div','left:620px;top:600px;padding:10px 20px;background:#C8944A;border:4px solid #0F0E0C;border-radius:10px;font-size:34px;transform:rotate(8deg)','BONUS 2',L.root);bk.className='mk-a mk-fr';
L.on(function(t){var k=MK.pr(t,@D@+.2,.2);bk.style.opacity=k;bk.style.transform='rotate(8deg) scale('+(1.4-.4*k)+')'});
@SUB@""", H=EMH8('Pelanggan balik lagi,<br>*tanpa diskon.*', '#F0C77E'), D=w0d, SUB=sub(0)), dolly=.03)
ev(0, w0d - .3, 'stamp'); ev(0, w0d - .1, 'stamp')
# 1 cuci motor Mas Eko; pelanggan datang sekali lalu pergi
ue1 = F('e1', 'eko'); up1 = [F('p1%d' % i, ['pel', 'pel2', 'pel3'][i], True) for i in range(3)]
w1p = W(1, 'pelanggannya', 2.8)
scene(1, R("""CUCIAN(L);SCOOT(L,330,960,1.1,'#B84A2E');var e=FIG(L,'@E@',100,860,190,false);SPRAY(L,250,980);
LBL(L,96,300,'MAS EKO',.2,{bg:'#3e5a6b',fs:32});
var P=@P@;var pv=P.map(function(u,i){return FIG(L,u,0,900,160,true)});
var c=MK.el('div','left:620px;top:300px;width:360px;text-align:right;color:#0F0E0C','<div class="mk-mono" style="font-size:26px">DATANG SEKALI</div><div id="c1" class="mk-fr" style="font-size:90px">0</div>',L.root);c.className='mk-a';
L.on(function(t){ARM('@E@','ra',-80+Math.sin(t*6)*8);SMILE('@E@',.5);var n=0;for(var i=0;i<3;i++){var s=@W@-.6+i*.9;var p=(t-s)/1.6;pv[i].style.opacity=p>0&&p<1?1:0;pv[i].style.transform='scaleX(-1) translateX('+(-(900+p*500))+'px)';WALK(P[i],t,true);if(p>.2)n=i+1}var q=$('c1');if(q)q.textContent=n;c.style.opacity=MK.pr(t,@W@-.3,.3)});
@SUB@""", E=ue1, P=json.dumps(up1), W=w1p, SUB=sub(1)), tr=True, dolly=.03)
# 2 kartu 8x
scene(2, R("""CUCIAN(L);var dim=MK.el('div','left:0;top:0;width:1080px;height:1920px;background:rgba(15,14,12,.3)',' ',L.root);dim.className='mk-a';
CARD(L,250,520,{n:8,title:'Cuci 8x, gratis 1',w:580,at:.1});
var hd=MK.el('div','left:600px;top:1080px;width:300px;height:260px','<div style="transform:rotate(-20deg)">'+HAND(260)+'</div>',L.root);hd.className='mk-a';
L.on(function(t){var k=MK.E.out(MK.pr(t,.4,.6));hd.style.transform='translate('+((1-k)*200)+'px,'+((1-k)*200)+'px)'});
@SUB@""", SUB=sub(2)), tr=True, dolly=.04)
ev(2, .1, 'pop')
# 3 sebulan kemudian: kartu kosong di tong sampah
w3m = W(3, 'masih', 3.7)
scene(3, R("""CUCIAN(L);
var cl=MK.el('div','left:96px;top:300px;width:260px;height:260px;background:#F4EBD9;border:5px solid #0F0E0C;border-radius:12px;overflow:hidden;text-align:center','<div style="height:56px;background:#B84A2E"></div><div class="mk-fr" style="font-size:70px;line-height:1;margin-top:30px">+30</div><div class="mk-mono" style="font-size:26px">HARI</div>',L.root);cl.className='mk-a';
var b=BIN(L,420,880);
var cs=[];for(var i=0;i<3;i++){var e=MK.el('div','left:'+(450+i*50)+'px;top:'+(800-i*20)+'px;width:170px;height:110px;background:#F4EBD9;border:4px solid #0F0E0C;border-radius:10px;transform:rotate('+(-30+i*25)+'deg)','<div class="mk-fr" style="font-size:20px;padding:8px">Cuci 8x</div><div style="display:flex;gap:6px;padding:0 8px">'+[0,1,2,3].map(function(){return '<div style="width:22px;height:22px;border-radius:50%;border:3px dashed #6B6560"></div>'}).join('')+'</div>',L.root);e.className='mk-a';cs.push(e)}
var ks=MK.el('div','left:620px;top:620px;padding:12px 24px;border:7px solid #B84A2E;border-radius:12px;color:#B84A2E;font-size:64px;transform:rotate(-8deg)','KOSONG',L.root);ks.className='mk-a mk-fr';
L.on(function(t){for(var i=0;i<3;i++){var k=MK.E.out(MK.pr(t,.6+i*.4,.5));cs[i].style.opacity=k>0?1:0;cs[i].style.marginTop=((1-k)*-300)+'px'}var q=MK.pr(t,@M@,.2);ks.style.opacity=q;ks.style.transform='rotate(-8deg) scale('+(1.5-.5*q)+')'});
@SUB@""", M=w3m, SUB=sub(3)), tr=True, dolly=.04)
ev(3, w3m, 'stamp')
# 4 gak nyerah: kartu baru 10x
ue4 = F('e4', 'eko')
w4k = W(4, 'kartunya', 1.3)
scene(4, R("""CUCIAN(L);var e=FIG(L,'@E@',80,860,200,false);
var th=THINK(L,60,560,300,180,'<div class="mk-fr" style="font-size:90px;color:#C8944A">!</div>',.2);
var old=CARD(L,430,560,{n:8,title:'Cuci 8x, gratis 1',w:500,rot:-4});
var nw=CARD(L,400,700,{n:10,title:'Cuci 10x, gratis 1',w:560,at:@K@+.6,rot:3});
L.on(function(t){SMILE('@E@',.6);HEAD('@E@',Math.sin(t*2)*6);ARM('@E@','ra',-60);var k=MK.E.io(MK.pr(t,@K@,.6));old.style.opacity=1-k;old.style.marginLeft=(k*600)+'px'});
@SUB@""", E=ue4, K=w4k, SUB=sub(4)), tr=True, dolly=.03)
ev(4, w4k + .6, 'pop')
# 5 dicap dua stempel + "Ini bonus buat Abang"
ue5, up5 = F('e5', 'eko'), F('p5', 'pel', True)
w5c, w5i = W(5, 'cap', 2.6), W(5, 'ini', 5.1)
scene(5, R("""CUCIAN(L);var e=FIG(L,'@E@',90,860,200,false),p=FIG(L,'@P@',820,880,180,true);
CARD(L,290,620,{n:10,title:'Cuci 10x, gratis 1',w:500,fill:function(t){return t<@C@-.2?0:Math.min(2,(t-@C@+.2)*2.5)}});
var st=MK.el('div','left:520px;top:440px;width:140px;height:160px','<svg viewBox="0 0 140 160" width="140" height="160"><rect x="40" y="0" width="60" height="80" rx="16" fill="#5a3b24" stroke="#0F0E0C" stroke-width="5"/><rect x="10" y="80" width="120" height="40" rx="8" fill="#2A2824" stroke="#0F0E0C" stroke-width="5"/><rect x="16" y="120" width="108" height="16" fill="#B84A2E"/></svg>',L.root);st.className='mk-a';
BUB(L,120,460,460,'“Ini bonus buat Abang.”',@I@-.4,'#F4EBD9',9);
L.on(function(t){var ph=t<@C@-.4?0:Math.min(1.99,(t-@C@+.4)*2.5);var hit=(ph%1);st.style.transform='translate('+(Math.floor(ph)*-90)+'px,'+(hit<.5?hit*2*240:(1-hit)*2*240)+'px)';st.style.opacity=t>@C@-.6&&t<@C@+1.2?1:0;
 SMILE('@E@',.9);SMILE('@P@',t>@C@+.4?.9:.2);ARM('@E@','ra',-90)});
@SUB@""", E=ue5, P=up5, C=w5c, I=w5i, SUB=sub(5)), tr=True, dolly=.03)
ev(5, w5c - .2, 'stamp'); ev(5, w5c + .2, 'stamp')
# 6 hitungannya sama: 10 - 2 = 8; kartu penuh, pelanggan balik
w6t, w6b = W(6, 'tapi', 3.0), W(6, 'penuh', 5.3)
up6 = [F('r6%d' % i, ['pel', 'pel2', 'pel3'][i], True) for i in range(3)]
scene(6, R("""CUCIAN(L);
var eq=MK.el('div','left:96px;top:300px;width:888px;text-align:center;font-size:96px;color:#0F0E0C','10 − 2 = <span style="color:#B84A2E">8</span>',L.root);eq.className='mk-a mk-fr';
var o8=MK.el('div','left:96px;top:420px;width:888px;text-align:center;font-size:40px;color:#0F0E0C','sama aja: tetap 8 kali cuci',L.root);o8.className='mk-a mk-ou';
CARD(L,230,560,{n:10,title:'Cuci 10x, gratis 1',w:620,fill:function(t){return t<@T@?2:Math.min(10,2+(t-@T@)*3.5)}});
var ph=MK.el('div','left:640px;top:520px;padding:14px 30px;border:8px solid #B84A2E;border-radius:12px;color:#B84A2E;font-size:84px;transform:rotate(-8deg)','PENUH',L.root);ph.className='mk-a mk-fr';
var P=@P@;var pv=P.map(function(u,i){return FIG(L,u,0,1040,150,true)});
L.on(function(t){eq.style.opacity=MK.pr(t,.1,.3);o8.style.opacity=MK.pr(t,.5,.3);var q=MK.pr(t,@B@,.2);ph.style.opacity=q;ph.style.transform='rotate(-8deg) scale('+(1.5-.5*q)+')';
 for(var i=0;i<3;i++){var s=@T@+i*.4;var p=MK.E.out(MK.pr(t,s,1.4));pv[i].style.opacity=t>s?1:0;pv[i].style.transform='scaleX(-1) translateX('+(-(1200-p*(700-i*190)))+'px)';WALK(P[i],t,p<1);SMILE(P[i],.9)}});
@SUB@""", T=w6t, B=w6b, P=json.dumps(up6), SUB=sub(6)), tr=True, dolly=.03)
ev(6, w6b, 'stamp')
# 7 POROS + kartu tokoh
w7e = W(7, 'endowed', 2.4)
scene(7, R("""DARK(L,{bg:'#080706'});
var sp=MK.el('div','left:190px;top:0;width:700px;height:1500px;background:linear-gradient(rgba(244,235,217,.14),rgba(244,235,217,0));clip-path:polygon(40% 0,60% 0,100% 100%,0 100%)',' ',L.root);sp.className='mk-a';
var tt=MK.el('div','left:96px;top:290px;width:888px;text-align:center;font-size:80px;line-height:1;color:#F4EBD9','Endowed<br><span style="color:#C8944A">Progress Effect</span>',L.root);tt.className='mk-a mk-fr';
var fr=MK.el('div','left:146px;top:540px;width:788px;height:760px;border-radius:24px;background:#F4EBD9;border:6px solid #0F0E0C',' ',L.root);fr.className='mk-a';
var tg=MK.el('div','left:190px;top:576px;font-size:26px;letter-spacing:.1em;color:#B84A2E','KARTU TOKOH',L.root);tg.className='mk-a mk-mono';
var pt=MK.el('div','left:390px;top:590px;width:300px;height:415px',@G@,L.root);pt.className='mk-a';
var nm=MK.el('div','left:146px;top:1030px;width:788px;text-align:center;font-size:58px;line-height:1;color:#0F0E0C','JOSEPH NUNES',L.root);nm.className='mk-a mk-fr';
var s1=MK.el('div','left:146px;top:1106px;width:788px;text-align:center;font-size:28px;color:#0F0E0C','Profesor marketing, Univ. of Southern California',L.root);s1.className='mk-a mk-ou';
var s2=MK.el('div','left:146px;top:1156px;width:788px;text-align:center;font-size:28px;color:#B84A2E','Bersama Xavier Drèze · Endowed Progress (2006)',L.root);s2.className='mk-a mk-ou';
L.on(function(t){sp.style.opacity=MK.pr(t,.1,.5);var a=MK.pr(t,@E@-.3,.4);tt.style.opacity=a;tt.style.transform='scale('+(.8+.2*MK.E.over(a))+')';var k=MK.E.over(MK.pr(t,@E@+1,.5));[fr,tg,pt,nm,s1,s2].forEach(function(e,i){e.style.opacity=t<@E@+1?0:MK.pr(t,@E@+1+i*.08,.3)});fr.style.transform='rotate(-1.5deg) scale('+(.85+.15*k)+')'});
@SUB@""", G=json.dumps(NUNES), E=w7e, SUB=sub(7)), tr=True, dolly=.03)
ev(7, .1, 'sweep'); ev(7, w7e - .3, 'stamp')
# 8 eksperimen cuci mobil
scene(8, R(BP + """
LBL(L,96,300,'EKSPERIMEN · CUCI MOBIL',.1,{bg:'#C8944A',c:'#0F0E0C',fs:30});
var car=MK.el('div','left:240px;top:420px;width:600px;height:260px',LINE(300,130,'<path d="M20 100 Q20 70 50 66 L90 30 H210 L250 66 Q280 70 280 100 V112 H20Z"/><circle cx="80" cy="112" r="20"/><circle cx="220" cy="112" r="20"/><path d="M100 36 V66 M200 36 V66"/>'),L.root);car.className='mk-a';car.firstChild.setAttribute('width',600);car.firstChild.setAttribute('height',260);
CARD(L,80,780,{n:8,title:'8 stempel',w:420,at:.6,cols:4});CARD(L,560,780,{n:10,title:'10 stempel',w:440,at:1.2,cols:5,fill:2});
@SUB@""", SUB=sub(8)), tr=True, dolly=.03)
ev(8, .6, 'pop'); ev(8, 1.2, 'pop')
# 9 19% vs 34%
w9b, w9h = [round(words[j]['t'] - T0[9], 2) for j in range(starts[9], starts[10]) if nrm(words[j]['w']) == 'kartu'][1], W(9, 'hampir', 7.9)
scene(9, R(BP + """
var B=[['KARTU KOSONG',19,'#9a9590',.3],['DIKASIH 2 STEMPEL',34,'#B84A2E',@B@]],el=[];
for(var i=0;i<2;i++){var x=140+i*460;var bx=MK.el('div','left:'+x+'px;top:460px;width:340px;height:700px;border:5px solid #F4EBD9;border-radius:16px;overflow:hidden','<div class="f" style="position:absolute;left:0;bottom:0;width:100%;height:0;background:'+B[i][2]+'"></div>',L.root);bx.className='mk-a';
 var lb=MK.el('div','left:'+x+'px;top:1180px;width:340px;text-align:center;color:#F4EBD9','<div class="mk-mono" style="font-size:26px">'+B[i][0]+'</div><div class="mk-fr n" style="font-size:96px">0%</div>',L.root);lb.className='mk-a';el.push([bx,lb])}
var x2=MK.el('div','left:96px;top:300px;width:888px;text-align:center;font-size:72px;color:#C8944A','hampir 2× lipat',L.root);x2.className='mk-a mk-fr';
L.on(function(t){for(var i=0;i<2;i++){var k=MK.E.out(MK.pr(t,B[i][3],1));el[i][0].querySelector('.f').style.height=(B[i][1]*2*k)+'%';el[i][1].querySelector('.n').textContent=Math.round(B[i][1]*k)+'%';el[i][0].style.opacity=el[i][1].style.opacity=MK.pr(t,B[i][3]-.2,.3)}x2.style.opacity=MK.pr(t,@H@-.2,.4)});
@SUB@""", B=w9b, H=w9h, SUB=sub(9)), tr=True, dolly=.03)
ev(9, w9b, 'pop'); ev(9, w9h - .2, 'chime')
# 10 pelanggan beli sekali lalu hilang
up10 = [F('h10%d' % i, ['pel', 'pel2', 'pel3', 'pel'][i]) for i in range(4)]
w10m = W(10, 'mereka', 4.0)
scene(10, R(BP + """
var dr=MK.el('div','left:780px;top:520px;width:220px;height:440px;border:6px solid #F4EBD9;border-radius:12px;text-align:center;color:#F4EBD9;font-size:30px;padding-top:180px;box-sizing:border-box','TOKOMU',L.root);dr.className='mk-a mk-mono';
var P=@P@;var pv=P.map(function(u,i){return FIG(L,u,0,760,150,false)});
var hs=[];for(var i=0;i<4;i++){var e=MK.el('div','left:0;top:700px;font-size:44px;color:#B84A2E','♥',L.root);e.className='mk-a';hs.push(e)}
var q=MK.el('div','left:96px;top:300px;width:888px;font-size:56px;color:#F4EBD9','Gak ada alasan buat balik.',L.root);q.className='mk-a mk-fr';
L.on(function(t){for(var i=0;i<4;i++){var p=MK.pr(t,.3+i*.5,2.6);var x=700-p*900;pv[i].style.transform='translateX('+x+'px)';pv[i].style.opacity=p>0&&p<1?1:0;WALK(P[i],t,true);hs[i].style.transform='translateX('+(x+50)+'px)';hs[i].style.opacity=p>0&&p<.9?1:0}q.style.opacity=MK.pr(t,@M@,.4)});
@SUB@""", P=json.dumps(up10), M=w10m, SUB=sub(10)), tr=True, dolly=.03)
# 11 kesaksian: hadiah bagus, start kejauhan
w11p, w11g, w11o = W(11, 'program', 2.2), W(11, 'garis', 5.1), W(11, 'orang', 6.9)
uf11 = F('f11', 'pel2')
scene(11, R(BP + """
var st=MK.el('div','left:96px;top:300px;padding:16px 28px;border:6px solid #C8944A;border-radius:12px;color:#C8944A;font-size:40px;transform:rotate(-3deg)','DARI BISNIS YANG SAYA DAMPINGI',L.root);st.className='mk-a mk-fr';
var gf=MK.el('div','left:780px;top:520px;width:200px;height:200px','<svg viewBox="0 0 100 100" width="200" height="200"><rect x="14" y="40" width="72" height="54" fill="#B84A2E" stroke="#F4EBD9" stroke-width="4"/><rect x="8" y="28" width="84" height="16" fill="#C8944A" stroke="#F4EBD9" stroke-width="4"/><path d="M50 28 V94" stroke="#F4EBD9" stroke-width="4"/><path d="M50 28 Q30 4 22 18 Q30 30 50 28 Q70 4 78 18 Q70 30 50 28" fill="none" stroke="#F4EBD9" stroke-width="4"/></svg>',L.root);gf.className='mk-a';
var tr=MK.el('div','left:60px;top:1000px;width:960px;height:20px;background:repeating-linear-gradient(90deg,#F4EBD9 0 40px,transparent 40px 70px)',' ',L.root);tr.className='mk-a';
var sl=MK.el('div','left:60px;top:900px;font-size:32px;color:#F4EBD9','START',L.root);sl.className='mk-a mk-mono';
var f=FIG(L,'@F@',0,720,150,false);
var lb=LBL(L,300,1060,'0 / 10 · MULAI DARI NOL',@O@-.2,{bg:'#B84A2E',fs:30});
L.on(function(t){var k=MK.pr(t,.1,.25);st.style.opacity=k;st.style.transform='rotate(-3deg) scale('+(1.3-.3*MK.E.out(k))+')';gf.style.opacity=MK.pr(t,@P@,.3);gf.style.transform='scale('+(1+.05*Math.sin(t*4))+')';
 tr.style.opacity=MK.pr(t,@G@-.2,.3);f.style.opacity=MK.pr(t,@G@,.3);f.style.transform='translateX(20px)';SMILE('@F@',-.5);HEAD('@F@',-10)});
@SUB@""", P=w11p, G=w11g, O=w11o, F=uf11, SUB=sub(11)), tr=True, dolly=.03)
ev(11, .1, 'stamp')
# 12 stempel pertama di pembelian pertama; bukan diskon
w12k, w12b = W(12, 'kasih', 1.6), W(12, 'bukan', 4.4)
scene(12, R("""CUCIAN(L);var dim=MK.el('div','left:0;top:0;width:1080px;height:1920px;background:rgba(15,14,12,.35)',' ',L.root);dim.className='mk-a';
LBL(L,96,300,'PEMBELIAN PERTAMA',@K@-.2,{bg:'#F4EBD9',c:'#0F0E0C',fs:32});
CARD(L,230,420,{n:10,title:'Kartu pelanggan',w:620,fill:function(t){return t<@K@+.6?0:Math.min(1,(t-@K@-.6)*4)}});
var ds=MK.el('div','left:180px;top:1000px;width:320px;height:200px;border:6px solid #9a9590;border-radius:20px;text-align:center;color:#9a9590;font:800 90px/200px Fraunces,serif','−20%',L.root);ds.className='mk-a';
var x=MK.el('div','left:180px;top:1000px;width:320px;height:200px','<svg viewBox="0 0 320 200" width="320" height="200"><path d="M20 20 L300 180 M300 20 L20 180" stroke="#B84A2E" stroke-width="14" stroke-linecap="round"/></svg>',L.root);x.className='mk-a';
var pg=MK.el('div','left:580px;top:1000px;width:320px;height:200px;background:#F4EBD9;border:6px solid #C8944A;border-radius:20px;text-align:center;padding-top:40px;box-sizing:border-box','<div class="mk-fr" style="font-size:56px">1 / 10</div><div class="mk-mono" style="font-size:24px;color:#B84A2E">SUDAH MULAI JALAN</div>',L.root);pg.className='mk-a';
L.on(function(t){ds.style.opacity=MK.pr(t,@B@-.3,.3);x.style.opacity=MK.pr(t,@B@+.3,.2);var k=MK.E.over(MK.pr(t,@B@+1.2,.4));pg.style.opacity=k>0?1:0;pg.style.transform='scale('+(.7+.3*k)+')'});
@SUB@""", K=w12k, B=w12b, SUB=sub(12)), tr=True, dolly=.03)
ev(12, w12k + .6, 'stamp'); ev(12, w12b + .3, 'tick')
# 13 tunjukkan sisa, bukan total
w13t, w13k = W(13, 'tinggal', 3.5), W(13, 'kumpulkan', 7.8)
scene(13, R(BP + """
var a=MK.el('div','left:96px;top:420px;width:888px;padding:34px;border:5px solid #9a9590;border-radius:22px;box-sizing:border-box;color:#9a9590','<div class="mk-fr" style="font-size:60px">“Kumpulkan 10.”</div><div style="margin-top:24px;height:40px;border-radius:20px;background:#2a2622;overflow:hidden"><div style="width:20%;height:100%;background:#6B6560"></div></div><div class="mk-mono" style="font-size:26px;margin-top:12px">terasa jauh</div>',L.root);a.className='mk-a';
var b=MK.el('div','left:96px;top:820px;width:888px;padding:34px;background:#F4EBD9;border-radius:22px;box-sizing:border-box','<div class="mk-fr" style="font-size:72px">“Tinggal 3 lagi, Kak.”</div><div style="margin-top:24px;height:40px;border-radius:20px;background:#E8E1D5;overflow:hidden"><div id="p13" style="width:0;height:100%;background:#B84A2E"></div></div><div class="mk-mono" style="font-size:26px;margin-top:12px;color:#B84A2E">terasa dekat</div>',L.root);b.className='mk-a';
L.on(function(t){a.style.opacity=MK.pr(t,.2,.3);var k=MK.E.over(MK.pr(t,@T@-.3,.4));b.style.opacity=k>0?1:0;b.style.transform='scale('+(.8+.2*k)+')';var p=$('p13');if(p)p.style.width=(70*MK.E.out(MK.pr(t,@T@,.8)))+'%'});
@SUB@""", T=w13t, K=w13k, SUB=sub(13)), tr=True, dolly=.03)
ev(13, w13t - .3, 'pop')
# 14 lewat chat + asal beneran
w14k, w14a = W(14, 'kak', 1.5), W(14, 'asal', 4.2)
scene(14, R(BP + """
var ph=MK.el('div','left:240px;top:360px;width:600px;height:900px;border:8px solid #F4EBD9;border-radius:56px;background:#E8E1D5;overflow:hidden',' ',L.root);ph.className='mk-a';
var hd=MK.el('div','left:248px;top:368px;width:584px;height:110px;background:#2f4a3a;border-radius:48px 48px 0 0;color:#F4EBD9;font-size:34px;padding:34px 40px;box-sizing:border-box','Cuci Motor Eko',L.root);hd.className='mk-a mk-ou';
var m=MK.el('div','left:290px;top:540px;width:460px;padding:24px;background:#fff;border-radius:22px;font-size:36px;line-height:1.3','Kak, poinnya sudah <b>2 dari 10</b>, ya 🙌<div style="display:flex;gap:8px;margin-top:14px">'+[0,1,2,3,4,5,6,7,8,9].map(function(i){return '<div style="width:30px;height:30px;border-radius:50%;'+(i<2?'background:#B84A2E':'border:3px dashed #6B6560')+'"></div>'}).join('')+'</div>',L.root);m.className='mk-a mk-ou';
var ok=MK.el('div','left:96px;top:1300px;width:888px;text-align:center;font-size:48px;color:#F0C77E','✓ asal progresnya beneran',L.root);ok.className='mk-a mk-fr';
L.on(function(t){var k=MK.E.over(MK.pr(t,@K@-.3,.4));m.style.opacity=k>0?1:0;m.style.transform='translateY('+((1-k)*60)+'px)';ok.style.opacity=MK.pr(t,@A@-.2,.3)});
@SUB@""", K=w14k, A=w14a, SUB=sub(14, y=1460)), tr=True, dolly=.03)
ev(14, w14k - .3, 'pop')
# 15 kosong atau sudah ada stempelnya?
w15a = W(15, 'atau', 2.6)
scene(15, R("""CUCIAN(L);var dim=MK.el('div','left:0;top:0;width:1080px;height:1920px;background:rgba(15,14,12,.5)',' ',L.root);dim.className='mk-a';
HL(L,'Kartumu masih kosong,<br>atau *sudah ada stempelnya?*'.replace('*','<span style="color:#F0C77E">').replace('*','</span>'),.1,{y:290,fs:66});
CARD(L,60,620,{n:10,title:'Kosong',w:460,at:.4,rot:-4});CARD(L,560,620,{n:10,title:'Sudah mulai',w:460,at:@A@-.2,rot:3,fill:2});
@SUB@""", A=w15a, SUB=sub(15)), tr=True, dolly=.03)
ev(15, w15a - .2, 'stamp')
# 16 CTA share: pelanggan balik lagi
up16 = F('b16', 'pel')
scene(16, R("""CUCIAN(L);var m=SCOOT(L,0,980,1,'#3e5a6b');
var ph=MK.el('div','left:96px;top:300px;width:420px;height:540px;background:#0F0E0C;border-radius:40px;padding:24px;box-sizing:border-box','<div style="height:300px;border-radius:20px;background:#F4EBD9;padding:20px;box-sizing:border-box"><div class="mk-fr" style="font-size:34px">Kartu stempel</div><div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:20px">'+[0,1,2,3,4,5,6,7,8,9].map(function(i){return '<div style="width:44px;height:44px;border-radius:50%;'+(i<2?'background:#B84A2E':'border:3px dashed #6B6560')+'"></div>'}).join('')+'</div></div><div class="mk-mono" style="color:#9a9590;font-size:22px;margin-top:20px">The Brand Fixer</div>',L.root);ph.className='mk-a';
var pl=MK.el('div','left:520px;top:440px;width:120px;height:120px','<svg viewBox="0 0 100 100" width="120" height="120"><path d="M6 46 L94 8 L66 92 L48 60Z" fill="#F4EBD9" stroke="#0F0E0C" stroke-width="5" stroke-linejoin="round"/></svg>',L.root);pl.className='mk-a';
var ct=MK.el('div','left:580px;top:600px;width:420px;padding:24px;background:#F4EBD9;border:5px solid #0F0E0C;border-radius:18px','<div class="mk-mono" style="font-size:22px;color:#B84A2E">KIRIM KE</div><div class="mk-fr" style="font-size:40px;line-height:1.1;margin-top:6px">yang ngurus promo di bisnismu</div>',L.root);ct.className='mk-a';
var bk=MK.el('div','left:560px;top:880px;padding:12px 24px;background:#C8944A;border:4px solid #0F0E0C;border-radius:12px;font-size:36px','Pelanggan balik lagi ✓',L.root);bk.className='mk-a mk-fr';
L.on(function(t){var k=MK.E.out(MK.pr(t,.4,1));pl.style.transform='translate('+(k*260)+'px,'+(-k*100)+'px) rotate('+(k*10)+'deg)';pl.style.opacity=t<1.4?1:0;var c=MK.E.over(MK.pr(t,1.1,.4));ct.style.opacity=c>0?1:0;ct.style.transform='scale('+(.7+.3*c)+')';
 var r=MK.E.out(MK.pr(t,2.6,1.6));m.style.transform='translateX('+(-400+r*700)+'px)';var b=MK.pr(t,3.4,.3);bk.style.opacity=b});
@SUB@""", SUB=sub(16)), tr=True, dolly=.03)
ev(16, .4, 'slide'); ev(16, 1.1, 'chime'); ev(16, 3.4, 'pop')
html = ('<!DOCTYPE html>\n<html><head><meta charset="utf-8"><title>Fabel Bisnis 08</title><link rel="stylesheet" href="motionkit/fonts-mk.css"></head><body>\n'
        '<script src="motionkit/kit.js"></script>\n<script>\nvar C=MK.C;\nvar FG=' + json.dumps(FIGS) + ';\n' + HELP + FAB + FAB2 + CAFE_JS + FIELD_JS + SATE_JS + SETANG_JS + PASAR_JS + TERAS_JS + CUCI_JS + '\nMK.run([\n' + ',\n'.join(S) + '\n]);\n</script>\n</body></html>\n')
open(A + 'mk-fabel08.html', 'w', encoding='utf-8').write(html)
json.dump({'duration': tl['duration'], 'events': EV, 'cuts': T0}, open(os.path.join(OUT, 'events.json'), 'w'))
print('ok', len(S), 'adegan', round(sum(DUR), 1), 'dtk'); print([(SC[i][0], DUR[i]) for i in range(len(SC))])
