"""Fabel Bisnis #13 Target meleset (Planning Fallacy).
Pakai: python3 scratch/gen_fabel13.py out/reel29/timing.json -> animatic/mk-fabel13.html + out/reel29/events.json
Kepala (helper + pustaka gambar) diambil dari gen_fabel10.py sampai '# 0 TEACH HOOK'."""
import re as _re
_h = open('/home/user/content-studio/scratch/gen_fabel10.py', encoding='utf-8').read()
_h = _h[:_h.index('# 0 TEACH HOOK')]
_sc = """SC = [('kalian',0,0),('saya',0,0),('dina',0,0),('omzet',0,0),('biar',0,0),('maret',0,0),('supplier',0,0),('serumnya',0,0),('desember',0,0),('omzetnya',0,0),('kardus',0,0),('terus',0,0),
      ('kenapa',1,0),('daniel',1,0),('kita',1,0),('ada',1,1),('rata',1,0),('dan',1,0),('gedung',1,0),('dengan',1,0),
      ('di',2,0),('itu',2,0),
      ('jadi',3,0),('lihat',3,0),('terus',3,0),('target',3,0),('abis',3,0),('buat',3,0),('pecah',3,0),
      ('coba',4,0),('kirim',4,0)]
"""
_h = _re.sub(r"SC = \[.*?\]\n", lambda m: _sc, _h, count=1, flags=_re.S)
_h = _re.sub(r"KEY = \{.*?\}", "KEY = {'meleset','dina','target','maret','bpom','belum','telat','agustus','puluh','numpuk','planning','fallacy','lancar','nyangkut','34','sendiri','molor','kenapa','cadangan','separuh','desember','data','dashboard','omzet','mana','partner','tim','melenceng'}", _h, count=1)
exec(_h)

# ---------- tokoh ----------
def FD(u, shirt='#B84A2E', dark='#8f3a24', apron=True, flip=False):
    s = person(u, shirt, dark, '#2a1d14', flip).replace('\n', '')
    s = s.replace('<g id="%s_h">' % u, '<g id="%s_h"><path d="M61 72 Q52 126 70 142 Q100 152 130 142 Q148 126 139 72 Q134 28 100 30 Q66 28 61 72Z" fill="#2a1d14" stroke="#0F0E0C" stroke-width="2"/>' % u)
    if apron: s = s.replace('<g id="%s_ra">' % u, '<path d="M80 134 Q100 146 120 134 L128 236 Q100 246 72 236Z" fill="#F4EBD9" stroke="#0F0E0C" stroke-width="2"/><path d="M84 196 h32 v22 h-32z" fill="none" stroke="#C8944A" stroke-width="3"/><g id="%s_ra">' % u)
    FIGS[u] = s; return u
PAL.update({'par': ('#2f4a3a', '#22362a', '#2a1d14'), 'm1': ('#3e5a6b', '#2d4350', '#2a1d14'), 'm2': ('#C8944A', '#a57a35', '#2a1d14'), 'm3': ('#B84A2E', '#8f3a24', '#2a1d14'), 'gr': ('#4a4540', '#3a3632', '#2a2622')})
KAHN = ('<svg viewBox="0 0 260 360" width="330" height="457"><rect x="36" y="200" width="188" height="170" rx="60" fill="#3d3a36"/>'
        '<path d="M106 200 L130 252 L154 200Z" fill="#FBF8F3"/><path d="M124 206 h12 l4 42 l-10 10 l-10 -10z" fill="#B84A2E"/>'
        '<rect x="112" y="160" width="36" height="40" fill="#F1C9A3"/><ellipse cx="130" cy="114" rx="55" ry="60" fill="#F1C9A3"/>'
        '<path d="M76 116 Q66 84 90 66 Q86 90 84 116Z M184 116 Q194 84 170 66 Q174 90 176 116Z" fill="#cfc8bd"/><path d="M90 66 Q130 44 170 66 Q130 56 90 66Z" fill="#cfc8bd"/>'
        '<g fill="none" stroke="#0F0E0C" stroke-width="4"><rect x="90" y="104" width="34" height="24" rx="10"/><rect x="136" y="104" width="34" height="24" rx="10"/><path d="M124 114 h12"/></g><circle cx="107" cy="116" r="3.5" fill="#0F0E0C"/><circle cx="153" cy="116" r="3.5" fill="#0F0E0C"/>'
        '<path d="M108 148 Q130 162 152 148" fill="none" stroke="#0F0E0C" stroke-width="4" stroke-linecap="round"/>'
        '<g transform="rotate(8 60 300)"><circle cx="62" cy="298" r="34" fill="#C8944A" stroke="#0F0E0C" stroke-width="5"/><circle cx="62" cy="298" r="24" fill="none" stroke="#8a6326" stroke-width="3"/><path d="M62 280 l5 12 13 1 -10 9 3 13 -11 -7 -11 7 3 -13 -10 -9 13 -1z" fill="#F4EBD9"/><path d="M46 268 L36 226 M78 268 L86 226" stroke="#B84A2E" stroke-width="9"/></g></svg>')

LIB13 = r"""
function SV(L,x,y,w,h,inner,vw,vh,par){var e=MK.el('div','left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+h+'px','<svg viewBox="0 0 '+(vw||w)+' '+(vh||h)+'" width="'+w+'" height="'+h+'" style="overflow:visible;display:block">'+inner+'</svg>',par||L.root);e.className='mk-a';return e}
function DV(L,css,html,cls,par){var e=MK.el('div',css,html||' ',par||L.root);e.className='mk-a '+(cls||'');return e}
function IN(L,e,at,mode,o){o=o||{};var r=o.r||0;L.on(function(t){var k=MK.pr(t,at,o.d||.4),v=MK.E.over(k),u=1-MK.E.out(k),T='';
 if(mode=='pop')T='scale('+(.5+.5*v)+')';else if(mode=='up')T='translateY('+u*160+'px)';else if(mode=='down')T='translateY('+(-u*260)+'px)';else if(mode=='left')T='translateX('+(-u*500)+'px)';else if(mode=='right')T='translateX('+u*500+'px)';else if(mode=='stamp')T='scale('+(1.7-.7*MK.E.out(MK.pr(t,at,.16)))+')';
 e.style.transform=T+' rotate('+r+'deg)';e.style.opacity=(k>0?(mode=='fade'?k:Math.min(1,k*4)):0)*(o.out!=null?1-MK.pr(t,o.out,.3):1)});return e}
function OP(L,e,at,d){L.on(function(t){e.style.opacity=MK.pr(t,at,d||.3)});return e}
function BTL(k){var S='stroke="#0F0E0C" stroke-width="5" stroke-linejoin="round"';
 if(k==0)return '<path d="M38 0 h24 q6 0 6 8 v30 h-36 v-30 q0 -8 6 -8z" fill="#2A2824" '+S+'/><rect x="28" y="36" width="44" height="16" fill="#9a9590" '+S+'/><rect x="10" y="52" width="80" height="128" rx="14" fill="#C8944A" '+S+'/><rect x="20" y="86" width="60" height="62" rx="4" fill="#F4EBD9"/><path d="M50 96 q-16 20 0 32 q16 -12 0 -32z" fill="#B84A2E"/><path d="M20 64 v100" stroke="#fff" stroke-width="5" opacity=".45"/>';
 if(k==1)return '<rect x="30" y="0" width="40" height="34" rx="5" fill="#B84A2E" '+S+'/><rect x="14" y="34" width="72" height="146" rx="12" fill="#F4EBD9" '+S+'/><rect x="24" y="84" width="52" height="8" fill="#B84A2E"/><rect x="24" y="100" width="36" height="6" fill="#9a9590"/><rect x="24" y="114" width="44" height="6" fill="#9a9590"/>';
 return '<rect x="6" y="96" width="88" height="26" rx="6" fill="#2A2824" '+S+'/><rect x="2" y="120" width="96" height="60" rx="14" fill="#E3B9A0" '+S+'/><path d="M20 150 h60" stroke="#B84A2E" stroke-width="7"/>'}
function BOXI(){return '<path d="M4 20 h112 v96 h-112z" fill="#C99A63" stroke="#0F0E0C" stroke-width="5" stroke-linejoin="round"/><path d="M4 20 l14 -16 h84 l14 16z" fill="#E0B981" stroke="#0F0E0C" stroke-width="5" stroke-linejoin="round"/><path d="M50 4 h20 v50 h-20z" fill="#F4EBD9" opacity=".75"/><path d="M4 20 h112" stroke="#0F0E0C" stroke-width="4"/><rect x="16" y="78" width="42" height="26" fill="#F4EBD9"/><path d="M22 87 h30 M22 96 h20" stroke="#0F0E0C" stroke-width="3"/><path d="M92 74 q-12 16 0 26 q12 -10 0 -26z" fill="#B84A2E"/>'}
function BOX(L,x,y,w){return SV(L,x,y,w,w,BOXI(),120,120)}
function KAMAR(L,o){o=o||{};var n=o.night,fy=o.fy||1240;
 DV(L,'left:0;top:0;width:1080px;height:1920px;background:'+(n?'linear-gradient(#2c2433,#43313a 62%)':'linear-gradient(#F0D9B8,#E5BF95 62%)'));
 DV(L,'left:0;top:0;width:1080px;height:'+fy+'px;background:repeating-linear-gradient(90deg,rgba(184,74,46,'+(n?.05:.07)+') 0 54px,transparent 54px 108px)');
 if(!o.nowin){var sky=n?'<rect width="300" height="380" fill="#141b30"/><circle cx="215" cy="90" r="34" fill="#F4EBD9"/><g fill="#F4EBD9"><circle cx="60" cy="60" r="3"/><circle cx="110" cy="130" r="3"/><circle cx="150" cy="50" r="2.5"/><circle cx="250" cy="190" r="3"/></g><path d="M0 380 V270 h50 v-50 h60 v80 h50 v-110 h70 v130 h70 v60z" fill="#0c1120"/><g fill="#F0C77E"><rect x="68" y="240" width="10" height="14"/><rect x="180" y="215" width="10" height="14"/><rect x="204" y="250" width="10" height="14"/></g>':'<rect width="300" height="380" fill="#F9E7C3"/><circle cx="220" cy="100" r="46" fill="#F0C77E"/><path d="M0 380 V290 q70 -70 150 -20 q80 -60 150 0 V380z" fill="#9CB08A"/>';
 SV(L,o.wx==null?690:o.wx,380,300,380,sky+'<path d="M150 0 V380 M0 190 H300" stroke="#8a5a3a" stroke-width="12"/><rect width="300" height="380" fill="none" stroke="#6b4128" stroke-width="18"/><path d="M-24 392 h348" stroke="#6b4128" stroke-width="20" stroke-linecap="round"/><path d="M-14 -14 q60 190 -6 400 M314 -14 q-60 190 6 400" fill="none" stroke="'+(n?'#7a4a3a':'#F4EBD9')+'" stroke-width="46" opacity=".9"/><path d="M-50 -20 h400" stroke="#0F0E0C" stroke-width="9" stroke-linecap="round"/>');
 if(!n)DV(L,'left:180px;top:760px;width:760px;height:620px;background:linear-gradient(200deg,rgba(255,244,214,.55),rgba(255,244,214,0) 70%);clip-path:polygon(68% 0,100% 0,60% 100%,0 100%)');}
 if(!o.noshelf){var sh='';[0,1].forEach(function(r){sh+='<rect x="0" y="'+(190+r*210)+'" width="440" height="20" fill="#8a5a3a" stroke="#0F0E0C" stroke-width="5"/>';for(var i=0;i<5;i++)sh+='<g transform="translate('+(16+i*84)+','+(48+r*210)+') scale(.79)">'+BTL((i+r*2)%3)+'</g>'});SV(L,96,o.sy||420,440,420,sh)}
 DV(L,'left:0;top:'+fy+'px;width:1080px;height:'+(1920-fy)+'px;background:'+(n?'linear-gradient(#3a2620,#1d1310)':'linear-gradient(#7a4e32,#4a2d1c)')+';border-top:14px solid '+(n?'#241712':'#5a3b24'));
 var pl='';for(var i=0;i<9;i++)pl+='<path d="M'+(540+(i-4)*130)+' 0 L'+(540+(i-4)*330)+' 700"/>';SV(L,0,fy+14,1080,680,'<g stroke="#0F0E0C" stroke-width="4" opacity=".22">'+pl+'<path d="M0 90 H1080 M0 230 H1080 M0 430 H1080"/></g>');}
function RING(L,x,y,s,n){var g=DV(L,'left:'+(x-s*.6)+'px;top:'+(y-s*.6)+'px;width:'+s*2.2+'px;height:'+s*2.2+'px;border-radius:50%;background:radial-gradient(circle,rgba(255,240,205,'+(n?.6:.5)+'),rgba(255,240,205,0) 65%)');SV(L,x,y,s,s*2.9,'<path d="M100 190 V520 M100 520 L50 575 M100 520 L150 575 M100 500 V575" stroke="#0F0E0C" stroke-width="11" stroke-linecap="round"/><circle cx="100" cy="100" r="80" fill="none" stroke="#0F0E0C" stroke-width="36"/><circle cx="100" cy="100" r="80" fill="none" stroke="#FFF6DF" stroke-width="24"/>',200,580);L.on(function(t){g.style.opacity=.85+.15*Math.sin(t*3)})}
function MEJA(L,x,y,w,o){o=o||{};return SV(L,x,y,w,320,'<path d="M50 30 L30 318 M'+(w-50)+' 30 L'+(w-30)+' 318" stroke="#0F0E0C" stroke-width="26" stroke-linecap="round"/><path d="M50 30 L30 318 M'+(w-50)+' 30 L'+(w-30)+' 318" stroke="#8a5a3a" stroke-width="16" stroke-linecap="round"/><rect x="0" y="0" width="'+w+'" height="38" rx="9" fill="#B57B4B" stroke="#0F0E0C" stroke-width="6"/><rect x="'+(w/2-110)+'" y="38" width="220" height="60" fill="#9a6840" stroke="#0F0E0C" stroke-width="5"/><circle cx="'+w/2+'" cy="68" r="8" fill="#0F0E0C"/>')}
/* ponsel besar aplikasi catatan: rows [{t,at,cls}], mengetik huruf demi huruf */
function HP(L,x,y,w,h,o){o=o||{};var e=DV(L,'left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+h+'px;border-radius:64px;background:#0F0E0C;box-shadow:0 40px 80px -20px rgba(0,0,0,.65),inset 0 0 0 5px #4a4540');
 var s=DV(L,'left:20px;top:20px;right:20px;bottom:20px;border-radius:46px;overflow:hidden;background:#FFFBF0','','',e);
 DV(L,'left:0;top:0;width:100%;height:104px;background:#C8944A;z-index:3','<div class="mk-ou" style="position:absolute;left:38px;top:48px;font-size:32px;color:#0F0E0C">‹ Catatan</div><div style="position:absolute;left:50%;margin-left:-70px;top:14px;width:140px;height:26px;border-radius:20px;background:#0F0E0C"></div>','',s);
 var b=DV(L,'left:0;top:104px;width:100%;height:2000px;background:repeating-linear-gradient(#FFFBF0 0 106px,#E8D9BC 106px 109px)','','',s);return {e:e,s:s,b:b}}
function TY(L,par,x,y,fs,txt,at,o){o=o||{};var e=DV(L,'left:'+x+'px;top:'+y+'px;font-size:'+fs+'px;line-height:1.1;white-space:nowrap;color:'+(o.c||'#0F0E0C'),'',o.cls||'mk-ou',par);var cs=o.cps||22;
 L.on(function(t){var n=at==null?txt.length:Math.floor(Math.max(0,t-at)*cs);var s=txt.slice(0,n);var typing=at!=null&&t>=at&&n<txt.length+8;e.innerHTML=s+(typing&&Math.floor(t*6)%2==0?'<span style="color:#B84A2E">|</span>':'')});return e}
function CEK(L,par,x,y,at,o){o=o||{};var e=DV(L,'left:'+x+'px;top:'+y+'px;width:46px;height:46px;border-radius:12px;border:5px solid #0F0E0C;box-sizing:border-box','','',par);if(at!=null)L.on(function(t){e.style.opacity=t>=at?1:0});return e}
function KAL(L,x,y,w,mon,yr,o){o=o||{};var d='';for(var i=0;i<28;i++)d+='<rect x="'+(34+(i%7)*62)+'" y="'+(262+Math.floor(i/7)*56)+'" width="46" height="40" rx="7" fill="'+(o.full?'#E0B981':'#EFE4CE')+'"/>';
 return SV(L,x,y,w,w*1.06,'<rect x="6" y="14" width="488" height="506" rx="20" fill="rgba(15,14,12,.25)"/><rect width="488" height="506" rx="20" fill="#FBF8F3" stroke="#0F0E0C" stroke-width="7"/><path d="M0 104 V20 Q0 0 20 0 H468 Q488 0 488 20 V104z" fill="'+(o.c||'#B84A2E')+'" stroke="#0F0E0C" stroke-width="7"/><text x="244" y="74" text-anchor="middle" font-family="Outfit" font-weight="700" font-size="50" fill="#FBF8F3">'+yr+'</text><text x="244" y="228" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="'+(mon.length>6?92:112)+'" fill="#0F0E0C">'+mon+'</text>'+d+'<g stroke="#0F0E0C" stroke-width="12" stroke-linecap="round"><path d="M110 -20 V22 M378 -20 V22"/></g>',500,530)}
function TGT(r){var c=['#F4EBD9','#B84A2E','#F4EBD9','#B84A2E','#F0C77E'],s='<ellipse cx="10" cy="14" rx="'+r+'" ry="'+r+'" fill="rgba(0,0,0,.35)"/>';for(var i=0;i<5;i++)s+='<circle r="'+(r*(1-i*.2))+'" fill="'+c[i]+'" stroke="#0F0E0C" stroke-width="7"/>';return s}
/* panah melesat lalu menancap: (x,y)=titik tancap, dari kiri bawah */
function ARW(L,x,y,lab,at,o){o=o||{};var e=SV(L,x-300,y-20,300,240,'<g transform="rotate(-28 300 20)"><path d="M18 20 H286" stroke="#0F0E0C" stroke-width="16" stroke-linecap="round"/><path d="M18 20 H286" stroke="#E0B981" stroke-width="8"/><path d="M300 20 l-34 -16 v32z" fill="#2A2824" stroke="#0F0E0C" stroke-width="4"/><path d="M8 20 l-26 -26 h44 l24 26 l-24 26 h-44z" fill="'+(o.c||'#C8944A')+'" stroke="#0F0E0C" stroke-width="5"/></g>');
 var tg=lab?DV(L,'left:'+(x+(o.lx==null?-40:o.lx))+'px;top:'+(y+(o.ly==null?-104:o.ly))+'px;padding:8px 24px;border-radius:14px;background:#0F0E0C;color:#F4EBD9;font-size:46px;border:4px solid #F4EBD9',lab,'mk-fr'):null;
 L.on(function(t){var k=MK.pr(t,at,.18),u=1-k,sh=t>at+.18?Math.sin((t-at)*60)*7*Math.max(0,1-(t-at-.18)*3):0;e.style.opacity=at<0||k>0?1:0;e.style.transformOrigin='300px 20px';e.style.transform='translate('+(-u*900*(o.flip?-1:1))+'px,'+(u*640)+'px) scale('+(1+u*1.4)*(o.flip?-1:1)+','+(1+u*1.4)+') rotate('+sh+'deg)';if(tg)tg.style.opacity=at<0?1:MK.pr(t,at+.16,.12)});return e}
function CHIP(L,x,y,txt,at,o){o=o||{};var e=DV(L,'left:'+x+'px;top:'+y+'px;padding:14px 28px;border-radius:18px;background:'+(o.bg||'#F4EBD9')+';color:'+(o.c||'#0F0E0C')+';border:5px solid #0F0E0C;font-size:'+(o.fs||38)+'px;line-height:1.1;white-space:nowrap;box-shadow:0 8px 0 rgba(15,14,12,.35)',txt,o.cls||'mk-ou');return IN(L,e,at,o.m||'pop',{r:o.r||0,out:o.out})}
function CAP(L,x,y,txt,at,o){o=o||{};var e=DV(L,'left:'+x+'px;top:'+y+'px;padding:14px 30px;border:9px solid '+(o.c||'#B84A2E')+';border-radius:14px;color:'+(o.c||'#B84A2E')+';font-size:'+(o.fs||70)+'px;line-height:1;white-space:nowrap;background:'+(o.bg||'rgba(251,248,243,.9)'),txt,'mk-fr');return IN(L,e,at,'stamp',{r:o.r==null?-7:o.r})}
function RAK(L){var c=['#B84A2E','#C8944A','#3e5a6b','#2f4a3a','#6B6560','#8a5a3a'],s='<rect width="1080" height="1240" fill="#3a2a20"/>';for(var r=0;r<5;r++){var x=10;for(var i=0;x<1050;i++){var w=26+((i*37+r*53)%30),h=140+((i*61+r*29)%60);s+='<rect x="'+x+'" y="'+(210+r*250-h)+'" width="'+w+'" height="'+h+'" fill="'+c[(i*5+r*3)%6]+'" stroke="#0F0E0C" stroke-width="4"/><path d="M'+(x+6)+' '+(240+r*250-h)+' h'+(w-12)+'" stroke="#F0C77E" stroke-width="4" opacity=".6"/>';x+=w+((i*13+r)%9==0?40:2)}s+='<rect y="'+(210+r*250)+'" width="1080" height="24" fill="#6b4128" stroke="#0F0E0C" stroke-width="4"/>'}
 SV(L,0,0,1080,1240,s);DV(L,'left:0;top:0;width:1080px;height:1240px;background:rgba(20,14,10,.55)');DV(L,'left:0;top:1240px;width:1080px;height:680px;background:linear-gradient(#5a3b24,#2a1a10);border-top:12px solid #0F0E0C')}
function LAP(L,x,y,w,o){/* laptop: tutup membuka via k(t) */o=o||{};var h=w*.62;var e=DV(L,'left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+(h+40)+'px;perspective:1400px');
 var lid=DV(L,'left:0;top:0;width:'+w+'px;height:'+h+'px;border-radius:22px;background:#1f2630;border:14px solid #2A2824;box-sizing:border-box;overflow:hidden;transform-origin:50% 100%;box-shadow:0 0 0 4px #0F0E0C',o.html||'','',e);
 DV(L,'left:'+(-w*.07)+'px;top:'+h+'px;width:'+w*1.14+'px;height:34px;border-radius:6px 6px 24px 24px;background:#9a9590;border:5px solid #0F0E0C;box-sizing:border-box','','',e);
 if(o.k)L.on(function(t){lid.style.transform='rotateX('+(-88*(1-o.k(t)))+'deg)'});return {e:e,lid:lid}}
"""

_sub = sub
def sub(i, c='#FBF8F3', y=1420):   # kata kunci amber di latar gelap (terakota di atas cokelat susah dibaca)
    o = _sub(i, c, y)
    return o if c == '#0F0E0C' else re.sub(r'\*([^*"]+)\*', r"<span style='color:#F0C77E'>\1</span>", o)
T_ = lambda i, w, d, off=0: round(W(i, w, d) + off, 2)
EV.clear()
exec(open('/home/user/content-studio/scratch/gen_fabel13_scenes.py', encoding='utf-8').read())
html = ('<!DOCTYPE html>\n<html><head><meta charset="utf-8"><title>Fabel Bisnis 13</title><link rel="stylesheet" href="../assets/fonts-embed.css"><link rel="stylesheet" href="motionkit/fonts-mk.css"></head><body>\n'
        '<script src="motionkit/kit.js"></script>\n<script>\nvar C=MK.C;\nvar FG=' + json.dumps(FIGS) + ';\n' + HELP + FAB + FAB2 + CAFE_JS + SATE_JS + TERAS_JS + LIB13 + '\nMK.run([\n' + ',\n'.join(S) + '\n]);\n</script>\n</body></html>\n')
bad = re.findall(r'@[A-Z0-9]+@', html)
if bad: raise SystemExit('token belum terisi: %s' % set(bad))
open(A + 'mk-fabel13.html', 'w', encoding='utf-8').write(html)
json.dump({'duration': tl['duration'], 'events': EV, 'cuts': T0}, open(os.path.join(OUT, 'events.json'), 'w'))
print('ok', len(S), 'adegan', round(sum(DUR), 1), 'dtk'); print([(SC[i][0], T0[i], DUR[i]) for i in range(len(SC))])
