# Adegan Fabel #13 (dijalankan oleh gen_fabel13.py)
INK = '#0F0E0C'
# 0 TEACH HOOK: tiga panah, tiga tahun, semuanya meleset
scene(0, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:radial-gradient(90% 60% at 50% 50%,#D9703F,#B84A2E 45%,#6e2716 100%)');
var ry='';for(var i=0;i<16;i++)ry+='<path d="M0 0 L'+(1500*Math.cos(i*Math.PI/8))+' '+(1500*Math.sin(i*Math.PI/8))+' L'+(1500*Math.cos(i*Math.PI/8+.19))+' '+(1500*Math.sin(i*Math.PI/8+.19))+'z" fill="#F0C77E" opacity=".1"/>';var rays=SV(L,540,1000,10,10,ry);
SV(L,540,1000,10,10,'<path d="M-150 200 L-250 640 M150 200 L250 640 M0 200 V600" stroke="#0F0E0C" stroke-width="34" stroke-linecap="round"/><path d="M-150 200 L-250 640 M150 200 L250 640 M0 200 V600" stroke="#8a5a3a" stroke-width="20" stroke-linecap="round"/>');
var tg=SV(L,540,1000,10,10,TGT(300));
HL(L,@H@,0,{y:250,fs:86,c:'#FBF8F3'});
ARW(L,250,800,'2024',-1,{lx:-120});ARW(L,870,1240,'2025',@A@,{lx:-10,ly:40});ARW(L,850,800,'2026',@B@,{lx:-20,flip:true});
L.on(function(t){rays.style.transform='rotate('+t*3+'deg)';var h=0;[@A@,@B@].forEach(function(a){var d=t-a-.18;if(d>0&&d<.4)h=Math.sin(d*50)*3*(1-d/.4)});tg.style.transform='rotate('+h+'deg)'});
@SUB@""", H=json.dumps('Kenapa target tahunan<br>hampir selalu <span style="color:#F0C77E">meleset?</span>'), A=T_(0, 'tahunan', 2.4, -.2), B=T_(0, 'meleset', 4.2, -.15), SUB=sub(0)), dolly=.05)
ev(0, W(0, 'tahunan', 2.4), 'stamp'); ev(0, W(0, 'meleset', 4.2), 'stamp')
# 1 kalender mundur setahun
scene(1, R("""KAMAR(L,{noshelf:true,nowin:true});DV(L,'left:0;top:0;width:1080px;height:1920px;background:radial-gradient(60% 45% at 50% 42%,rgba(255,244,214,.6),rgba(255,244,214,0))');
var base=KAL(L,240,440,600,'DES','2025');
var M=['JAN','FEB','MAR','APR','MEI','JUN','JUL','AGU','SEP','OKT','NOV','DES'];
M.forEach(function(m,i){var e=KAL(L,240,440,600,m,'2026',{c:'#C8944A'});var at=@A@+(11-i)*.1;L.on(function(t){var k=MK.E.io(MK.pr(t,at,.4));e.style.transform='translate('+((i%2?1:-1)*k*820)+'px,'+(-k*300)+'px) rotate('+((i%2?1:-1)*k*50)+'deg)';e.style.opacity=k>=1?0:1})});
@SUB@""", A=T_(1, 'desember', 1.4, -.35), SUB=sub(1)), tr=True, dolly=.05)
[ev(1, W(1, 'desember', 1.4) - .3 + i * .22, 'slide') for i in range(4)]
# 2 Dina di ruang kerjanya, buka Notes
ud2 = FD('d2')
scene(2, R("""KAMAR(L);RING(L,760,560,190);
var d=FIG(L,'@D@',420,700,300);
MEJA(L,130,1050,820);[0,1,2].forEach(function(i){SV(L,180+i*74,942,64,115,BTL(i),100,180)});BOX(L,760,930,124);BOX(L,870,930,124);
var ph=SV(L,610,880,74,130,'<rect width="74" height="130" rx="14" fill="#0F0E0C"/><rect x="7" y="8" width="60" height="112" rx="8" fill="#FFFBF0"/><rect x="7" y="8" width="60" height="22" rx="6" fill="#C8944A"/><path d="M16 46 h40 M16 62 h30 M16 78 h36" stroke="#0F0E0C" stroke-width="5"/>');
CHIP(L,96,300,'Dina, owner online shop skincare',.15,{bg:'#0F0E0C',c:'#F4EBD9',fs:42,m:'left'});
var hs=[];for(var i=0;i<5;i++)hs.push(DV(L,'left:'+(640+i*22)+'px;top:850px;font-size:'+(36+i%3*12)+'px;color:#B84A2E','♥'));
L.on(function(t){SMILE('@D@',.9);ARM('@D@','ra',-62+Math.sin(t*2)*3);ARM('@D@','la',12);HEAD('@D@',5+Math.sin(t*1.6)*3);BOB('@D@',t,2);ph.style.transform='rotate('+(6+Math.sin(t*2)*3)+'deg)';hs.forEach(function(e,i){var p=((t*.5+i*.2)%1);e.style.transform='translate('+Math.sin(p*6+i)*24+'px,'+(-p*360)+'px)';e.style.opacity=t>.8?(1-p)*.9:0})});
@SUB@""", D=ud2, SUB=sub(2)), tr=True, dolly=.1)
ev(2, .15, 'pop')
# 3 target diketik di Notes
scene(3, R("""KAMAR(L);DV(L,'left:0;top:0;width:1080px;height:1920px;background:rgba(40,22,12,.55)');
var p=HP(L,150,250,780,1120);TY(L,p.b,44,30,72,'Target 2026',null,{cls:'mk-fr'});
CEK(L,p.b,44,192,@A@);TY(L,p.b,112,186,54,'Omzet naik 2x lipat',@A@);
CEK(L,p.b,44,302,@B@);TY(L,p.b,112,296,54,'Serum launching Maret',@B@);
var hl=DV(L,'left:104px;top:352px;width:560px;height:18px;border-radius:9px;background:#F0C77E;transform-origin:left;z-index:-1','','',p.b);
var g=SV(L,470,860,150,270,BTL(0),100,180);IN(L,g,@B@,'up',{r:8});var st=SV(L,680,760,90,90,'<path d="M50 4 L60 40 L96 50 L60 60 L50 96 L40 60 L4 50 L40 40Z" fill="#C8944A" stroke="#0F0E0C" stroke-width="4"/>',100,100);
var up=SV(L,250,900,190,230,'<path d="M10 220 V160 h40 v60z M75 220 V110 h40 v110z M140 220 V30 h40 v190z" fill="#B84A2E" stroke="#0F0E0C" stroke-width="6"/>');IN(L,up,@A@+.3,'up');
L.on(function(t){p.e.style.transform='rotate('+(-2+Math.sin(t*1.1)*1.2)+'deg) translateY('+((1-MK.E.out(MK.pr(t,0,.5)))*300)+'px)';hl.style.transform='scaleX('+MK.pr(t,@M@,.3)+')';st.style.opacity=t>@B@+.4?1:0;st.style.transform='scale('+(1+.25*Math.sin(t*8))+') rotate('+t*40+'deg)'});
@SUB@""", A=.2, B=T_(3, 'serum', 1.7, -.1), M=T_(3, 'maret', 3.4), SUB=sub(3)), tr=True, dolly=.04)
[ev(3, x, 'tick') for x in (.3, .5, .7, W(3, 'serum', 1.7) + .1, W(3, 'serum', 1.7) + .3)]; ev(3, W(3, 'maret', 3.4), 'draw')
# 4 pesan kemasan dua kali lipat
ud4 = FD('d4')
w4k, w4d = T_(4, 'pesan', 2, -.1), T_(4, 'dua', 3.8, -.15)
scene(4, R("""KAMAR(L,{noshelf:true,wx:390});
var d=FIG(L,'@D@',430,770,230);
function PILE(x0,at){for(var i=0;i<9;i++)(function(i){var r=Math.floor(i/3),c=i%3,e=i%4==3?SV(L,x0+c*132+22,1240-(r+1)*132+0,88,132,BTL(0),100,180):BOX(L,x0+c*132,1240-(r+1)*132,132),a=at+i*.07;L.on(function(t){var k=MK.pr(t,a,.3),q=MK.E.out(k);var b=t>a+.3?Math.sin((t-a-.3)*26)*8*Math.max(0,1-(t-a-.3)*4):0;e.style.transform='translateY('+(-(1-k*k)*1300-b)+'px)';e.style.opacity=k>0?1:0})})(i)}
PILE(40,@K@);PILE(646,@E@);
CHIP(L,96,300,'Pesanan kemasan',.2,{bg:'#0F0E0C',c:'#F4EBD9',m:'left'});
var x2=DV(L,'left:330px;top:400px;width:420px;text-align:center;font-size:230px;line-height:1;color:#B84A2E;-webkit-text-stroke:10px #FBF8F3;paint-order:stroke fill','2x','mk-fr');IN(L,x2,@E@+.5,'stamp',{r:-6});
L.on(function(t){SMILE('@D@',.9);var w=t>@K@;ARM('@D@','la',w?70+Math.sin(t*9)*14:10);ARM('@D@','ra',w?-70-Math.sin(t*9)*14:-10);BOB('@D@',t*2,3)});
@SUB@""", D=ud4, K=w4k, E=w4d, SUB=sub(4)), tr=True, dolly=.04)
ev(4, w4k + .3, 'stamp'); ev(4, w4k + .6, 'tick'); ev(4, w4d + .3, 'stamp'); ev(4, w4d + .5, 'stamp')
# 5 Maret lewat, izin BPOM belum keluar
w5l, w5i, w5b = T_(5, 'lewat', .5), T_(5, 'izin', 1.2, -.2), T_(5, 'belum', 2.7, -.1)
scene(5, R("""KAMAR(L,{nowin:true,sy:700});DV(L,'left:0;top:0;width:1080px;height:1920px;background:rgba(60,30,14,.28)');
KAL(L,96,300,420,'APR','2026',{c:'#6B6560'});var m=KAL(L,96,300,420,'MARET','2026',{full:true});
var doc=SV(L,400,560,580,760,'<path d="M0 0 H470 L580 110 V760 H0z" fill="#FBF8F3" stroke="#0F0E0C" stroke-width="7"/><path d="M470 0 V110 H580z" fill="#E0B981" stroke="#0F0E0C" stroke-width="7"/><text x="48" y="96" font-family="Fraunces" font-weight="800" font-size="58" fill="#0F0E0C">Izin edar</text><text x="48" y="160" font-family="Fraunces" font-weight="800" font-size="58" fill="#B84A2E">BPOM</text><g stroke="#CDBfa5" stroke-width="12" stroke-linecap="round"><path d="M48 226 H380 M48 270 H440 M48 314 H330"/></g><text x="48" y="420" font-family="Outfit" font-weight="600" font-size="36" fill="#6B6560">Status pengajuan</text><rect x="48" y="446" width="484" height="50" rx="25" fill="#EFE4CE" stroke="#0F0E0C" stroke-width="5"/><rect id="pg5" x="52" y="450" width="0" height="42" rx="21" fill="#C8944A"/>');IN(L,doc,@I@,'right',{r:3});
CAP(L,440,1110,'BELUM KELUAR',@B@,{fs:58,r:-6});
var gl=SV(L,836,600,110,150,'<path d="M6 6 h98 M6 144 h98" stroke="#0F0E0C" stroke-width="12" stroke-linecap="round"/><path d="M16 10 h78 q0 44 -32 65 q32 21 32 65 h-78 q0 -44 32 -65 q-32 -21 -32 -65z" fill="#F4EBD9" stroke="#0F0E0C" stroke-width="6"/><path d="M28 34 h54 q-6 24 -27 36 q-21 -12 -27 -36z M28 136 q4 -30 27 -36 q23 6 27 36z" fill="#C8944A"/>');
L.on(function(t){var k=MK.E.io(MK.pr(t,@A@-.1,.7));m.style.transformOrigin='10% 0';m.style.transform='translate('+(-k*120)+'px,'+k*1900+'px) rotate('+(-k*60)+'deg)';var g=$('pg5');if(g)g.setAttribute('width',(MK.E.out(MK.pr(t,@I@+.2,.9))*250).toFixed(0));gl.style.opacity=MK.pr(t,@I@+.4,.2);gl.style.transform='rotate('+(Math.floor(t*1.2)*180+MK.E.io(Math.min(1,(t*1.2%1)*3))*180)+'deg)'});
@SUB@""", A=w5l, I=w5i, B=w5b, SUB=sub(5)), tr=True, dolly=.04)
ev(5, w5l, 'slide'); ev(5, w5i, 'slide'); ev(5, w5b, 'stamp')
# 6 truk supplier telat
w6t = T_(6, 'telat', 1.1)
scene(6, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#F4C98A,#F0A868 50%,#C96F45 66%)');
SV(L,680,420,260,260,'<circle cx="130" cy="130" r="120" fill="#FBE7B8"/>');
var h1=SV(L,-100,720,1500,420,'<path d="M0 420 V200 Q200 40 420 170 T860 120 T1500 190 V420z" fill="#B4603F"/>'),h2=SV(L,-100,840,1500,300,'<path d="M0 300 V160 Q240 20 520 130 T1040 90 T1500 140 V300z" fill="#7d3d29"/>');
DV(L,'left:0;top:1120px;width:1080px;height:800px;background:#2b2624;border-top:12px solid #0F0E0C');var ln=DV(L,'left:-200px;top:1280px;width:1600px;height:14px;background:repeating-linear-gradient(90deg,#F4EBD9 0 90px,transparent 90px 180px)');
var bt='';for(var i=0;i<5;i++)bt+='<g transform="translate('+(40+i*82)+',42) scale(.72)">'+BTL(0)+'</g>';
var tr=SV(L,120,860,820,400,'<rect x="0" y="0" width="520" height="260" rx="14" fill="#F4EBD9" stroke="#0F0E0C" stroke-width="8"/><rect x="24" y="24" width="472" height="160" rx="8" fill="#E9D3B4" stroke="#0F0E0C" stroke-width="5"/>'+bt+'<text x="260" y="236" text-anchor="middle" font-family="Outfit" font-weight="700" font-size="38" fill="#B84A2E">SUPPLIER BOTOL</text><path d="M520 260 V70 H650 Q680 70 694 100 L730 170 H770 Q790 170 790 194 V260z" fill="#B84A2E" stroke="#0F0E0C" stroke-width="8"/><path d="M560 100 H640 Q656 100 664 116 L690 170 H560z" fill="#BFD3D3" stroke="#0F0E0C" stroke-width="6"/><circle cx="620" cy="146" r="20" fill="#F1C9A3" stroke="#0F0E0C" stroke-width="4"/><rect x="-10" y="256" width="812" height="24" fill="#2A2824"/><g id="w6a"><circle cx="130" cy="290" r="54" fill="#2A2824" stroke="#0F0E0C" stroke-width="8"/><circle cx="130" cy="290" r="20" fill="#9a9590"/><path d="M130 262 v56 M102 290 h56" stroke="#0F0E0C" stroke-width="6"/></g><g id="w6b"><circle cx="660" cy="290" r="54" fill="#2A2824" stroke="#0F0E0C" stroke-width="8"/><circle cx="660" cy="290" r="20" fill="#9a9590"/><path d="M660 262 v56 M632 290 h56" stroke="#0F0E0C" stroke-width="6"/></g>');
var sn=SV(L,0,1330,120,76,'<path d="M6 68 q50 8 100 0 q10 -22 -6 -34" fill="none" stroke="#E0B981" stroke-width="16" stroke-linecap="round"/><circle cx="50" cy="38" r="30" fill="#C8944A" stroke="#0F0E0C" stroke-width="5"/><path d="M50 38 q10 -10 14 4 q-2 18 -20 14 q-18 -10 -6 -28" fill="none" stroke="#0F0E0C" stroke-width="5"/>');
var c=DV(L,'left:96px;top:290px;font-size:190px;line-height:1;color:#0F0E0C','','mk-fr');
L.on(function(t){tr.style.transform='translate('+(t*26-40)+'px,'+(Math.sin(t*22)*2)+'px)';sn.style.transform='translateX('+(120+t*190)+'px)';['a','b'].forEach(function(k){var g=$('w6'+k);if(g)g.setAttribute('transform','rotate('+t*30+' '+(k=='a'?130:660)+' 290)')});ln.style.transform='translateX('+(-(t*20%180))+'px)';h1.style.transform='translateX('+(-t*5)+'px)';h2.style.transform='translateX('+(-t*12)+'px)';c.innerHTML='+'+Math.round(30*MK.pr(t,.3,@T@+.5))+'<span class="mk-ou" style="font-size:70px;margin-left:20px">hari telat</span>'});
@SUB@""", T=w6t, SUB=sub(6)), tr=True)
ev(6, w6t, 'tick')
# 7 bendera launching pindah Maret -> Agustus
w7a = T_(7, 'agustus', 1.6, -.2)
scene(7, R("""DARK(L,{bg:'radial-gradient(80% 50% at 50% 45%,#4a2c1c,#1a120d 80%)'});
var M=['JAN','FEB','MAR','APR','MEI','JUN','JUL','AGU','SEP','OKT','NOV','DES'],cc=[];
M.forEach(function(m,i){var e=DV(L,'left:'+(90+(i%4)*230)+'px;top:'+(520+Math.floor(i/4)*250)+'px;width:210px;height:220px;border-radius:24px;border:6px solid #0F0E0C;background:#E9D3B4;box-sizing:border-box;text-align:center;padding-top:128px;font-size:52px;color:#0F0E0C',m,'mk-ou');IN(L,e,.02+i*.03,'pop',{d:.25});cc.push(e)});
var ar=MK.InkPath(L,{d:'M655 640 Q1010 760 900 860',color:'#F0C77E',w:12,at:@A@-.5,dur:.6});
var fl=SV(L,0,0,120,140,'<path d="M20 136 V6" stroke="#0F0E0C" stroke-width="12" stroke-linecap="round"/><path d="M20 8 H112 L90 38 L112 68 H20z" fill="#B84A2E" stroke="#0F0E0C" stroke-width="6"/>');
var b=SV(L,848,770,100,150,BTL(0),100,180);
var h=DV(L,'left:96px;top:270px;font-size:120px;line-height:1;color:#F4EBD9','Mundur <span style="color:#F0C77E">5 bulan</span>','mk-fr');IN(L,h,@A@,'up');
L.on(function(t){var k=MK.E.io(MK.pr(t,@A@-.6,.7));var x=590+(k*230),y=500+k*250-Math.sin(k*Math.PI)*200;fl.style.transform='translate('+x+'px,'+y+'px) rotate('+Math.sin(k*Math.PI)*20+'deg)';cc[2].style.background=t>@A@-.3?'#8a7a68':'#F0C77E';cc[7].style.background=t>@A@?'#F0C77E':'#E9D3B4';for(var i=3;i<7;i++)cc[i].style.background=t>@A@-.6+(i-2)*.1?'#D08A6E':'#E9D3B4';b.style.opacity=0});
@SUB@""", A=w7a, SUB=sub(7)), tr=True, dolly=.03)
ev(7, w7a, 'stamp')
# 8 Desember ini, catatan yang sama
ud8 = FD('d8')
scene(8, R("""KAMAR(L,{night:true});var d=FIG(L,'@D@',120,720,300);
var gw=DV(L,'left:300px;top:560px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(255,236,190,.5),rgba(255,236,190,0) 65%)');
var p=HP(L,460,470,520,800);TY(L,p.b,34,34,56,'Target 2026',null,{cls:'mk-fr'});TY(L,p.b,34,128,28,'Diubah 1 tahun lalu',null,{c:'#9a7f58'});
CEK(L,p.b,34,240);TY(L,p.b,94,240,38,'Omzet naik 2x lipat',null);CEK(L,p.b,34,350);TY(L,p.b,94,352,35,'Serum launching Maret',null);
['BELUM','TELAT'].forEach(function(s,i){var e=DV(L,'left:200px;top:'+(294+i*110)+'px;padding:4px 16px;border-radius:10px;background:#B84A2E;color:#FBF8F3;font-size:28px',s,'mk-ou',p.b);IN(L,e,@S@+i*.35,'stamp',{r:-4})});
CHIP(L,96,300,'Desember 2026',.1,{bg:'#C8944A',fs:46,cls:'mk-fr',m:'left'});
L.on(function(t){SMILE('@D@',t>1.2?-.9:0);HEAD('@D@',10);ARM('@D@','ra',-70);ARM('@D@','la',8);BOB('@D@',t,1.5);p.e.style.transform='rotate('+(3+Math.sin(t)*1)+'deg) translateX('+((1-MK.E.out(MK.pr(t,.1,.5)))*600)+'px)';gw.style.opacity=MK.pr(t,.3,.4)});
@SUB@""", D=ud8, S=T_(8, 'catatan', 1.6), SUB=sub(8)), tr=True, dolly=.05)
ev(8, W(8, 'catatan', 1.6), 'tick'); ev(8, W(8, 'catatan', 1.6) + .35, 'tick')
# 9 omzet cuma naik 20%
w9 = T_(9, 'dua', 1.4, -.5)
scene(9, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:#F4EBD9');var gr='';for(var i=0;i<14;i++)gr+='<path d="M0 '+(i*90)+' H888"/>';SV(L,96,250,888,1200,'<g stroke="#D9C7A6" stroke-width="4">'+gr+'</g>');
SV(L,96,1330,888,12,'<path d="M0 6 H888" stroke="#0F0E0C" stroke-width="12" stroke-linecap="round"/>');
DV(L,'left:150px;top:910px;width:200px;height:420px;background:#9a8f80;border:7px solid #0F0E0C;border-bottom:0;box-sizing:border-box;border-radius:14px 14px 0 0');
var tg=DV(L,'left:440px;top:490px;width:200px;height:840px;border:8px dashed #B84A2E;border-bottom:0;box-sizing:border-box;border-radius:14px 14px 0 0;background:rgba(184,74,46,.08)');
var b=DV(L,'left:730px;top:826px;width:200px;height:504px;background:#C8944A;border:7px solid #0F0E0C;border-bottom:0;box-sizing:border-box;border-radius:14px 14px 0 0;transform-origin:bottom');
[['2025',150],['TARGET',440],['2026',730]].forEach(function(a){DV(L,'left:'+a[1]+'px;top:1350px;width:200px;text-align:center;font-size:40px;color:#0F0E0C',a[0],'mk-ou')});
var n2=DV(L,'left:440px;top:390px;width:200px;text-align:center;font-size:84px;line-height:1;color:#B84A2E','2x','mk-fr');
var n=DV(L,'left:640px;top:650px;width:400px;text-align:center;font-size:150px;line-height:1;color:#0F0E0C','','mk-fr');
L.on(function(t){tg.style.opacity=n2.style.opacity=MK.pr(t,.05,.25);var k=MK.E.out(MK.pr(t,@A@,.7));b.style.transform='scaleY('+(k*504/504)+')';n.innerHTML='+'+Math.round(20*k)+'%';n.style.opacity=t>@A@?1:0});
@SUB@""", A=w9, SUB=sub(9, INK, 1430).replace('dark:true', 'dark:false')), tr=True, dolly=.03)
ev(9, w9 + .5, 'pop')
# 10 kardus numpuk di gudang
ud10 = FD('d10')
scene(10, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#3a4448,#262d30 60%)');
var rf='';for(var i=0;i<7;i++)rf+='<path d="M0 '+(i*46)+' H1080" stroke="#4d595d" stroke-width="7"/>';SV(L,0,150,1080,320,rf);
DV(L,'left:0;top:1260px;width:1080px;height:660px;background:linear-gradient(#5b5249,#2c2723);border-top:10px solid #0F0E0C');
var lp=SV(L,440,0,200,330,'<path d="M100 0 V240" stroke="#0F0E0C" stroke-width="8"/><path d="M20 310 Q36 230 100 230 Q164 230 180 310z" fill="#B84A2E" stroke="#0F0E0C" stroke-width="7"/><ellipse cx="100" cy="312" rx="46" ry="14" fill="#FFF6DF"/>');
var bm=DV(L,'left:40px;top:310px;width:1000px;height:1000px;background:linear-gradient(rgba(255,240,200,.42),rgba(255,240,200,0));clip-path:polygon(44% 0,56% 0,100% 100%,0 100%)');
var tw=[[20,6,150],[172,7,150],[770,7,150],[922,5,150]];tw.forEach(function(w,j){for(var i=0;i<w[1];i++)(function(i){var e=BOX(L,w[0]+((i*7+j*3)%3-1)*7,1262-(i+1)*w[2]*.965,w[2]);L.on(function(t){e.style.transform='translateX('+Math.sin(t*1.7+j)*i*i*.32+'px) translateY('+(-(1-MK.E.out(MK.pr(t,.04*i,.3)))*500)+'px)'})})(i)});
var d=FIG(L,'@D@',410,810,250);
var du=[];for(var i=0;i<22;i++)du.push(DV(L,'left:'+(120+(i*173)%860)+'px;top:'+(480+(i*97)%700)+'px;width:8px;height:8px;border-radius:50%;background:#FFF6DF'));
SV(L,0,150,260,220,'<g fill="none" stroke="#F4EBD9" stroke-width="3" opacity=".55"><path d="M0 0 L240 30 M0 0 L170 150 M0 0 L40 210 M80 10 Q74 50 60 54 Q40 76 14 72 M160 20 Q140 90 114 100 Q80 140 26 140"/></g>');
L.on(function(t){SMILE('@D@',-.9);HEAD('@D@',Math.sin(t*1.6)*16);ARM('@D@','la',150);ARM('@D@','ra',-150);lp.style.transformOrigin='50% 0';lp.style.transform='rotate('+Math.sin(t*1.3)*3+'deg)';du.forEach(function(e,i){e.style.transform='translate('+Math.sin(t*.8+i)*30+'px,'+(-t*20)+'px)';e.style.opacity=.25+.25*Math.sin(t*2+i)})});
@SUB@""", D=ud10, SUB=sub(10)), tr=True, dolly=.05)
ev(10, .25, 'stamp')
# 11 scroll ke bawah, tulis lagi, semangat sama
w11n, w11s = T_(11, 'nulis', 1.5, -.1), T_(11, 'semangat', 2.9, -.1)
scene(11, R("""KAMAR(L,{night:true});DV(L,'left:0;top:0;width:1080px;height:1920px;background:rgba(20,10,8,.5)');
var fl=[];for(var i=0;i<7;i++){fl.push(SV(L,60+i*140,1000,190,360,'<path d="M95 360 Q-10 320 24 200 Q40 150 60 120 Q66 170 88 180 Q60 90 120 0 Q116 90 156 140 Q196 210 166 290 Q150 350 95 360z" fill="#B84A2E"/><path d="M95 360 Q40 340 56 260 Q70 220 92 190 Q96 240 122 250 Q140 330 95 360z" fill="#F0C77E"/>',190,360))}
var p=HP(L,150,250,780,1060);
TY(L,p.b,44,30,66,'Target 2026',null,{cls:'mk-fr'});CEK(L,p.b,44,192);TY(L,p.b,112,188,50,'Omzet naik 2x lipat',null);CEK(L,p.b,44,302);TY(L,p.b,112,298,50,'Serum launching Maret',null);
TY(L,p.b,44,684,72,'Target 2027',@N@,{cls:'mk-fr',c:'#B84A2E'});CEK(L,p.b,44,846,@N@+.6);TY(L,p.b,112,840,52,'Omzet naik 2x lipat',@N@+.6,{cps:26});CEK(L,p.b,44,956,@S@);TY(L,p.b,112,950,52,'Serum ke-2, Maret!',@S@,{cps:26});
var th=SV(L,760,1000,130,190,'<path d="M44 186 V70 Q44 40 66 40 Q88 40 88 70 V110 Q126 116 124 150 L118 186z" fill="#F1C9A3" stroke="#0F0E0C" stroke-width="6"/>');
CHIP(L,560,330,'Sama persis',@S@+.9,{bg:'#B84A2E',c:'#FBF8F3',fs:46,cls:'mk-fr',r:5,m:'stamp'});
L.on(function(t){var k=MK.E.io(MK.pr(t,.35,.9));p.b.style.transform='translateY('+(-k*620)+'px)';th.style.transform='translateY('+((1-k)*0-k*330)+'px)';th.style.opacity=1-MK.pr(t,1.2,.2);
 var q=MK.E.out(MK.pr(t,@S@,.5));fl.forEach(function(e,i){e.style.opacity=q;e.style.transformOrigin='50% 100%';e.style.transform='translateY('+((1-q)*300+20)+'px) scale('+(1.15+.1*Math.sin(t*9+i*2))+','+(1.5+.22*Math.sin(t*11+i*1.7))+')'});p.e.style.transform='translate('+(t>@S@?Math.sin(t*40)*2.5:0)+'px,0)'});
@SUB@""", N=w11n, S=w11s, SUB=sub(11)), tr=True, dolly=.04)
ev(11, .4, 'slide'); [ev(11, w11n + i * .18, 'tick') for i in range(6)]; ev(11, w11s + .9, 'stamp')
# 12 POROS: garis rencana lurus, garis kenyataan berbelit
w12p, w12d = T_(12, 'planning', 3.8, -.15), T_(12, 'di', 1.5)
scene(12, R("""DARK(L,{bg:'radial-gradient(90% 55% at 50% 42%,#2a211b,#0b0908 75%)'});
var s=DV(L,'left:0;top:0;width:1080px;height:1920px');
MK.InkPath(L,{d:'M130 1160 L930 1160',color:'#F0C77E',w:12,at:.15,dur:.8});
MK.InkPath(L,{d:'M130 1160 C240 1160 250 960 330 990 S330 1250 450 1240 S560 930 500 900 S400 1060 560 1090 S700 1290 760 1220 S700 950 800 930 S900 1080 860 1110',color:'#B84A2E',w:12,at:.9,dur:2.2});
SV(L,130,1160,10,10,'<circle r="20" fill="#F4EBD9" stroke="#0F0E0C" stroke-width="5"/>');SV(L,930,1160,10,10,'<path d="M0 10 V-110" stroke="#F4EBD9" stroke-width="10" stroke-linecap="round"/><path d="M0 -110 H80 L62 -84 L80 -58 H0z" fill="#F0C77E"/>');
var a=DV(L,'left:130px;top:1190px;font-size:40px;color:#F0C77E','rencana','mk-ou'),b=DV(L,'left:560px;top:850px;font-size:40px;color:#E2795A','kenyataan','mk-ou');OP(L,a,.5);OP(L,b,2.1);
var k0=DV(L,'left:0;top:330px;width:1080px;text-align:center;font-size:38px;color:#b8aa95','Di dunia bisnis, namanya','mk-ou');OP(L,k0,@D@);
var tt=DV(L,'left:0;top:400px;width:1080px;text-align:center;font-size:180px;line-height:.95;color:#F4EBD9','Planning<br><span style="color:#F0C77E">Fallacy</span>','mk-fr');IN(L,tt,@P@,'stamp');
@SUB@""", P=w12p, D=w12d, SUB=sub(12)), tr=True, dolly=.05)
ev(12, .15, 'draw'); ev(12, .9, 'draw'); ev(12, w12p, 'stamp')
# 13 KARTU TOKOH Daniel Kahneman
scene(13, R("""DARK(L,{bg:'#0b0908'});
var sp=DV(L,'left:90px;top:0;width:900px;height:1420px;background:linear-gradient(rgba(255,240,205,.34),rgba(255,240,205,.04));clip-path:polygon(43% 0,57% 0,100% 100%,0 100%)');DV(L,'left:120px;top:1290px;width:840px;height:120px;border-radius:50%;background:radial-gradient(rgba(255,240,205,.35),rgba(255,240,205,0) 70%)');
var c=DV(L,'left:180px;top:300px;width:720px;height:1040px;background:#F4EBD9;border-radius:30px;border:8px solid #0F0E0C;box-shadow:0 40px 90px rgba(0,0,0,.6);box-sizing:border-box;overflow:hidden','<div style="position:absolute;left:0;top:0;width:100%;height:500px;background:#C8944A"></div><div style="position:absolute;left:0;top:0;width:100%;height:500px;background:repeating-linear-gradient(115deg,rgba(244,235,217,.16) 0 30px,transparent 30px 60px)"></div><div style="position:absolute;left:187px;top:46px">@K@</div><div style="position:absolute;left:0;top:500px;width:100%;height:540px;background:#F4EBD9;border-top:8px solid #0F0E0C"></div><div class="mk-fr" style="position:absolute;left:46px;top:540px;font-size:82px;line-height:1">Daniel<br>Kahneman</div><div class="mk-ou" id="kn1" style="position:absolute;left:46px;top:732px;font-size:42px;line-height:1.25;color:#0F0E0C">Psikolog, Nobel Ekonomi 2002</div><div class="mk-ou" id="kn2" style="position:absolute;left:46px;top:800px;font-size:36px;line-height:1.3;color:#6B6560">Penulis Thinking, Fast and Slow</div><div class="mk-ou" id="kn3" style="position:absolute;left:46px;top:868px;font-size:36px;line-height:1.2;padding:16px 26px;border-radius:18px;background:#0F0E0C;color:#F0C77E">Planning fallacy, 1979<br>bersama Amos Tversky</div>');
IN(L,c,.05,'up',{r:-1.5,d:.5});L.on(function(t){[['kn1',@A@],['kn2',@A@+.5],['kn3',@B@]].forEach(function(q){var e=$(q[0]);if(e)e.style.opacity=MK.pr(t,q[1],.3)});sp.style.opacity=.85+.15*Math.sin(t*2)});
@SUB@""", K=KAHN.replace("'", "\\'"), A=T_(13, 'psikolog', 1, -.1), B=T_(13, 'pertama', 3), SUB=sub(13)), tr=True, dolly=.04)
ev(13, .1, 'slide'); ev(13, W(13, 'pertama', 3), 'pop')
# 14 bayangan lancar vs lapangan nyangkut
ua14, ub14, uc14 = FD('a14'), FD('b14'), FD('c14')
w14p, w14n = T_(14, 'padahal', 2.8, -.25), T_(14, 'nyangkut', 5)
scene(14, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#F0D9B8,#E5BF95 50%,#7d3d29 72%)');
var cl=SV(L,60,270,960,470,'<path d="M120 440 Q-20 430 20 300 Q-20 170 120 150 Q170 20 330 60 Q450 -30 580 50 Q740 -10 800 120 Q970 130 940 290 Q980 430 830 440z" fill="#FBF8F3" stroke="#0F0E0C" stroke-width="8"/><path d="M110 330 H850" stroke="#0F0E0C" stroke-width="62" stroke-linecap="round"/><path d="M110 330 H850" stroke="#C8944A" stroke-width="48" stroke-linecap="round"/><path d="M130 330 H840" stroke="#FBF8F3" stroke-width="6" stroke-dasharray="30 26"/><path d="M836 316 V150" stroke="#0F0E0C" stroke-width="10"/><path d="M836 152 H916 L896 182 L916 212 H836z" fill="#B84A2E" stroke="#0F0E0C" stroke-width="5"/>');
var a=FIG(L,'@A@',0,404,104);DV(L,'left:270px;top:372px;font-size:46px;color:#6B6560','Yang dibayangin','mk-ou');
var c0=FIG(L,'@C@',400,860,270);var dt=SV(L,520,750,10,10,'<g fill="#FBF8F3" stroke="#0F0E0C" stroke-width="6"><circle cx="-20" cy="14" r="24"/><circle cx="0" cy="74" r="15"/></g>');L.on(function(t){SMILE('@C@',1);HEAD('@C@',Math.sin(t*2)*6);ARM('@C@','ra',-150);ARM('@C@','la',150);BOB('@C@',t*2,3);c0.style.opacity=dt.style.opacity=1-MK.pr(t,@P@-.1,.3)});
var lo=DV(L,'left:0;top:0;width:1080px;height:1920px');
SV(L,0,760,1080,620,'<path d="M0 1160 V120 Q260 40 540 110 T1080 90 V1160z" fill="#5f2f1f"/><path id="rd14" d="M70 560 C260 560 220 380 380 380 S560 560 700 520 S760 260 900 240 L1010 210" fill="none" stroke="#0F0E0C" stroke-width="84" stroke-linecap="round"/><path d="M70 560 C260 560 220 380 380 380 S560 560 700 520 S760 260 900 240 L1010 210" fill="none" stroke="#6B6560" stroke-width="68" stroke-linecap="round"/><path d="M70 560 C260 560 220 380 380 380 S560 560 700 520 S760 260 900 240 L1010 210" fill="none" stroke="#F4EBD9" stroke-width="6" stroke-dasharray="26 26"/>',1080,620,lo);
DV(L,'left:80px;top:830px;font-size:48px;color:#F4EBD9','Di lapangan','mk-ou',lo);
function CONE(x,y,at,lab,lx){var e=SV(L,x,y,110,120,'<path d="M55 0 L96 108 H14z" fill="#E0703A" stroke="#0F0E0C" stroke-width="6"/><path d="M36 50 H74 L84 78 H26z" fill="#FBF8F3"/><rect x="0" y="104" width="110" height="18" rx="6" fill="#2A2824"/>');IN(L,e,at,'down',{d:.25});CHIP(L,x+lx,y-84,lab,at+.12,{fs:36,bg:'#FBF8F3'})}
CONE(330,1040,@P@+.5,'izin telat',110);CONE(640,1190,@P@+1.1,'supplier libur',-110);CONE(850,900,@P@+1.7,'admin sakit',-110);
var b=FIG(L,'@B@',0,0,120);
L.on(function(t){var q=(t*.36)%1.05;a.style.left=(150+Math.min(1,q/.95)*640)+'px';WALK('@A@',t,true);SMILE('@A@',.9);var k=MK.pr(t,@P@,.35);lo.style.opacity=k;b.style.opacity=k;var pth=$('rd14');if(pth&&pth.getTotalLength){var Ln=pth.getTotalLength(),s=Math.min(.27,Math.max(0,t-@P@)*.24),pt=pth.getPointAtLength(Ln*s),st=s>=.27;b.style.left=(pt.x-60)+'px';b.style.top=(760+pt.y-215)+'px';WALK('@B@',t,!st);SMILE('@B@',st?-.9:.4);if(st){HEAD('@B@',Math.sin(t*5)*12);ARM('@B@','ra',-150);ARM('@B@','la',150)}}});
@SUB@""", A=ua14, B=ub14, C=uc14, P=w14p, SUB=sub(14, y=1430)), tr=True, dolly=.02)
[ev(14, w14p + x, 'stamp') for x in (.7, 1.3, 1.9)]
# 15 mahasiswa menebak kapan skripsi kelar
us = [F('s15a', 'm1'), F('s15b', 'm2'), FD('s15c', '#2f4a3a', '#22362a', False)]
w15t = T_(15, 'nebak', 1.9, -.1)
scene(15, R("""RAK(L);var U=@U@,X=[90,410,730],bb=['Bulan ini!','Sebentar lagi','Gampang!'],ff=[];
U.forEach(function(u,i){ff.push(FIG(L,u,X[i]+15,760,240));
 var bk='';for(var j=0;j<3;j++)bk+='<rect x="'+(j%2*10)+'" y="'+(j*34)+'" width="150" height="32" rx="4" fill="'+['#B84A2E','#F4EBD9','#C8944A'][(i+j)%3]+'" stroke="#0F0E0C" stroke-width="5"/>';SV(L,X[i]+140,1036,160,104,bk);});
SV(L,30,1138,1020,220,'<rect width="1020" height="46" rx="10" fill="#B57B4B" stroke="#0F0E0C" stroke-width="7"/><rect x="40" y="46" width="940" height="170" fill="#8a5a3a" stroke="#0F0E0C" stroke-width="7"/>');
[0,1,2].forEach(function(i){SV(L,X[i]+0,1060,150,90,'<path d="M20 0 h110 l14 78 h-138z" fill="#2A2824" stroke="#0F0E0C" stroke-width="5"/><circle cx="75" cy="38" r="8" fill="#F0C77E"/>');var e=DV(L,'left:'+(X[i]-34+(i==1?0:0))+'px;top:'+(560+(i==1?-70:0))+'px;width:316px;height:130px;box-sizing:border-box;border-radius:40px;border:6px solid #0F0E0C;background:#F4EBD9;color:#0F0E0C;font-size:42px;display:flex;align-items:center;justify-content:center',bb[i],'mk-ou');IN(L,e,@T@+i*.35,'pop',{r:[-3,2,3][i]});SV(L,X[i]+100,690+(i==1?-70:0),40,40,'<path d="M0 -6 L34 -6 L18 34z" fill="#F4EBD9"/>').style.opacity=0});
CHIP(L,96,300,'“Skripsimu kelar kapan?”',.5,{bg:'#C8944A',fs:56,cls:'mk-fr',m:'down'});
L.on(function(t){U.forEach(function(u,i){SMILE(u,.9);HEAD(u,Math.sin(t*2+i*2)*7);BOB(u,t+i,2);ARM(u,'ra',t>@T@+i*.35?-150+Math.sin(t*8+i)*10:-20)})});
@SUB@""", U=json.dumps(us), T=w15t, SUB=sub(15)), tr=True, dolly=.04)
ev(15, .5, 'pop'); [ev(15, w15t + i * .35, 'pop') for i in range(3)]
# 16 34 hari jadi 56 hari
w16a, w16b = T_(16, 'tiga', 1.2, -.4), T_(16, 'lima', 3.5, -.6)
scene(16, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:#F4EBD9');
var n=DV(L,'left:96px;top:250px;font-size:250px;line-height:1;color:#C8944A','','mk-fr'),lb=DV(L,'left:100px;top:500px;font-size:52px;color:#6B6560','','mk-ou');
var cs=[];for(var i=0;i<56;i++)cs.push(DV(L,'left:'+(96+(i%8)*112)+'px;top:'+(600+Math.floor(i/8)*106)+'px;width:98px;height:92px;border-radius:18px;border:5px solid #0F0E0C;box-sizing:border-box;font-size:36px;text-align:center;line-height:82px;color:#0F0E0C',''+(i+1),'mk-ou'));
L.on(function(t){var a=Math.round(34*MK.pr(t,@A@,1)),b=Math.round(22*MK.pr(t,@B@,1.1)),m=t>=@B@;n.style.color=m?'#B84A2E':'#C8944A';n.innerHTML=(m?34+b:a)+'<span class="mk-ou" style="font-size:90px;margin-left:24px">hari</span>';lb.textContent=m?'kenyataannya':'tebakan mereka';cs.forEach(function(e,i){var on=i<a,o2=i>=34&&i<34+b;e.style.background=o2?'#B84A2E':on?'#F0C77E':'#FBF8F3';e.style.color=o2?'#FBF8F3':'#0F0E0C';e.style.opacity=i<34||m?1:.0;var ed=o2&&i==33+b?1.14:1;e.style.transform='scale('+ed+')'})});
@SUB@""", A=w16a, B=w16b, SUB=sub(16, INK, 1430).replace('dark:true', 'dark:false')), tr=True)
[ev(16, w16a + i * .16, 'tick') for i in range(6)]; [ev(16, w16b + i * .16, 'tick') for i in range(7)]
# 17 cuma 3 dari 10
fs17 = [F('q%d' % i, 'm2' if i in (1, 4, 8) else 'gr') for i in range(10)]
w17 = T_(17, 'tiga', 2.7, -.2)
scene(17, R("""DARK(L,{bg:'radial-gradient(90% 60% at 50% 50%,#33424a,#141b1f 80%)'});var U=@U@,K=[1,4,8],E=[];
var n=DV(L,'left:0;top:260px;width:1080px;text-align:center;font-size:210px;line-height:1;color:#F0C77E','±30%','mk-fr');IN(L,n,@A@,'stamp');
U.forEach(function(u,i){var x=70+(i%5)*195,y=560+Math.floor(i/5)*420;var ok=K.indexOf(i)>=0;if(ok){var g=DV(L,'left:'+(x-50)+'px;top:'+(y-30)+'px;width:260px;height:400px;border-radius:50%;background:radial-gradient(rgba(240,199,126,.75),rgba(240,199,126,0) 68%)');OP(L,g,@A@+K.indexOf(i)*.15)}
 var e=FIG(L,u,x,y,160);E.push([e,ok]);if(ok){SV(L,x+40,y-60,80,60,'<path d="M8 32 L30 54 L74 6" fill="none" stroke="#F0C77E" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>').id='ck'+i}});
L.on(function(t){U.forEach(function(u,i){var ok=E[i][1],on=t>@A@;IN;SMILE(u,on?(ok?1:-.8):.2);BOB(u,t+i,ok&&on?5:1.5);if(ok){ARM(u,'ra',on?-160+Math.sin(t*9)*12:-6);ARM(u,'la',on?160-Math.sin(t*9)*12:6);var c=$('ck'+i);if(c)c.style.opacity=on?1:0}else{HEAD(u,on?14:0);E[i][0].style.opacity=on?.55:1}E[i][0].style.filter=on||!ok?'none':'grayscale(1) brightness(.6)'})});
@SUB@""", U=json.dumps(fs17), A=w17, SUB=sub(17, y=1430)), tr=True, dolly=.03)
ev(17, w17, 'chime')
# 18 Gedung Opera Sydney
w18r, w18j = T_(18, 'rencananya', 2.6, -.1), T_(18, 'empat', 4.6)
w18b = T_(18, 'tapi', 4)
SHELL = "[[150,250,0],[300,340,1],[450,250,2],[610,300,3],[740,200,4]]"
scene(18, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#2b3a55,#8a5a6a 38%,#E89A62 58%)');
SV(L,760,420,200,200,'<circle cx="100" cy="100" r="90" fill="#FBE7B8" opacity=".9"/>');
SV(L,-40,880,1160,260,'<path d="M0 230 Q580 -170 1160 230" fill="none" stroke="#3b2f45" stroke-width="22"/><path d="M0 150 H1160" stroke="#3b2f45" stroke-width="16"/><g stroke="#3b2f45" stroke-width="7">'+Array.apply(null,Array(19)).map(function(_,i){var x=60+i*58,y=230-400*(x/1160)*(1-x/1160)*2+0;return '<path d="M'+x+' '+Math.min(150,30+Math.pow((x-580)/580,2)*200)+' V150"/>'}).join('')+'</g>').style.opacity=.5;
DV(L,'left:0;top:1190px;width:1080px;height:730px;background:linear-gradient(#5d4a63,#1d2436)');var wv=SV(L,-60,1230,1240,160,'<g stroke="#F0B27A" stroke-width="7" stroke-linecap="round" opacity=".6"><path d="M80 30 h120 M320 60 h180 M620 24 h140 M900 70 h160 M180 110 h140 M560 120 h200 M980 124 h100"/></g>');
var S=[[250,1080,210,250],[420,1080,280,400],[610,1080,230,300],[770,1080,170,210]],sh='';S.forEach(function(s,i){sh+='<g id="op'+i+'"><path d="M'+(s[0]-s[2]/2)+' 1100 Q'+(s[0]-s[2]*.42)+' '+(1100-s[3]*.75)+' '+(s[0]+s[2]*.36)+' '+(1100-s[3])+' Q'+(s[0]+s[2]*.3)+' '+(1100-s[3]*.45)+' '+(s[0]+s[2]*.5)+' 1100z" fill="#FBF8F3" stroke="#0F0E0C" stroke-width="8" stroke-linejoin="round"/><path d="M'+(s[0]+s[2]*.36)+' '+(1100-s[3])+' Q'+(s[0]-s[2]*.02)+' '+(1100-s[3]*.5)+' '+(s[0]+s[2]*.08)+' 1100 M'+(s[0]+s[2]*.36)+' '+(1100-s[3])+' Q'+(s[0]-s[2]*.26)+' '+(1100-s[3]*.6)+' '+(s[0]-s[2]*.2)+' 1100" fill="none" stroke="#C9B89A" stroke-width="6"/></g>'});
SV(L,0,0,1080,1300,'<defs><clipPath id="cp18"><rect id="cr18" x="0" y="1100" width="1080" height="0"/></clipPath></defs><g clip-path="url(#cp18)">'+sh+'</g><path d="M90 1100 H930 L980 1200 H40z" fill="#D9A06B" stroke="#0F0E0C" stroke-width="8"/><path d="M130 1130 H890 M110 1160 H920" stroke="#0F0E0C" stroke-width="5" opacity=".4"/>');
var cr=SV(L,860,640,240,470,'<path d="M100 460 V40 M140 460 V40 M100 460 L140 400 L100 340 L140 280 L100 220 L140 160 L100 100 L140 40" fill="none" stroke="#C8944A" stroke-width="9"/><path d="M-160 40 H210 M120 -20 L-160 40 M120 -20 L210 40 M120 -20 V40" fill="none" stroke="#C8944A" stroke-width="9"/><path d="M-110 40 V180" stroke="#0F0E0C" stroke-width="5"/><rect x="-136" y="180" width="52" height="40" fill="#B84A2E" stroke="#0F0E0C" stroke-width="5"/>');
var y=DV(L,'left:96px;top:250px;font-size:220px;line-height:1;color:#FBF8F3','','mk-fr');
var c1=CHIP(L,100,490,'Rencana: 4 tahun',@R@,{bg:'#F0C77E',fs:44}),c2=CHIP(L,100,580,'Jadinya: 14 tahun',@B@+.7,{bg:'#B84A2E',c:'#FBF8F3',fs:44});
L.on(function(t){var yr=1959+4*MK.pr(t,@R@,1)+10*MK.pr(t,@B@+.1,1.5);y.textContent=Math.floor(yr+.001);y.style.color=yr>1963.5?'#F0C77E':'#FBF8F3';var h=60+110*MK.pr(t,0,@R@)+60*MK.pr(t,@R@,1)+260*MK.pr(t,@B@+.1,1.6);var r=$('cr18');if(r){r.setAttribute('y',1100-h);r.setAttribute('height',h)}cr.style.transform='translateY('+Math.sin(t*1.6)*8+'px)';cr.style.opacity=1-MK.pr(t,@B@+1.6,.4);wv.style.transform='translateX('+Math.sin(t)*30+'px)'});
@SUB@""", R=w18r, B=w18b, SUB=sub(18)), tr=True, dolly=.04)
ev(18, w18r, 'pop'); ev(18, w18b + .7, 'stamp'); [ev(18, w18b + .1 + i * .15, 'tick') for i in range(9)]
# 19 biaya belasan kali lipat
w19 = T_(19, 'belasan', .7, -.2)
scene(19, R("""DARK(L,{bg:'radial-gradient(90% 60% at 60% 60%,#5a3a1c,#17100b 80%)'});
function CN(x,y){return '<ellipse cx="'+x+'" cy="'+(y+16)+'" rx="120" ry="34" fill="#8a6326" stroke="#0F0E0C" stroke-width="6"/><ellipse cx="'+x+'" cy="'+y+'" rx="120" ry="34" fill="#F0C77E" stroke="#0F0E0C" stroke-width="6"/><ellipse cx="'+x+'" cy="'+y+'" rx="84" ry="21" fill="none" stroke="#C8944A" stroke-width="5"/>'}
DV(L,'left:0;top:1290px;width:1080px;height:630px;background:linear-gradient(#3a2414,#17100b);border-top:8px solid #0F0E0C');
SV(L,0,0,1080,1400,CN(270,1250));var ct=[];for(var i=0;i<14;i++)(function(i){var e=SV(L,0,0,1080,1400,CN(750+((i*5)%3-1)*7,1250-i*52));L.on(function(t){var k=MK.pr(t,@A@+i*.085,.22);e.style.opacity=k>0?1:0;e.style.transform='translate('+Math.sin(t*2)*i*.5+'px,'+(-(1-k*k)*700)+'px)'})})(i);
DV(L,'left:120px;top:1090px;width:300px;text-align:center;font-size:52px;line-height:1.05;color:#F4EBD9','A$7 juta','mk-fr');DV(L,'left:120px;top:1040px;width:300px;text-align:center;font-size:34px;color:#b8aa95','rencana','mk-ou');
var r=DV(L,'left:96px;top:270px;font-size:130px;line-height:1;color:#F0C77E','A$102 juta','mk-fr');IN(L,r,@A@+.9,'stamp');var r2=DV(L,'left:100px;top:410px;font-size:44px;color:#F4EBD9','hampir 15 kali lipat','mk-ou');OP(L,r2,@A@+1.3);
@SUB@""", A=w19, SUB=sub(19)), tr=True, dolly=.04)
[ev(19, w19 + .2 + i * .17, 'tick') for i in range(7)]; ev(19, w19 + .9, 'stamp')
# 20 kesaksian: online shop sampai agency jasa
w20o, w20a, w20m = T_(20, 'online', 2, -.3), T_(20, 'agency', 3, -.2), T_(20, 'meleset', 5, -.3)
scene(20, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#3e5a6b,#22343f 70%)');DV(L,'left:0;top:0;width:1080px;height:1920px;background:repeating-linear-gradient(0deg,rgba(244,235,217,.05) 0 3px,transparent 3px 60px),repeating-linear-gradient(90deg,rgba(244,235,217,.05) 0 3px,transparent 3px 60px)');
CAP(L,96,280,'Bisnis yang saya dampingi',.1,{fs:62,c:'#F0C77E',bg:'rgba(15,14,12,.35)',r:-2});
var p=DV(L,'left:110px;top:470px;width:370px;height:640px;border-radius:50px;background:#FBF8F3;border:16px solid #0F0E0C;box-sizing:border-box;overflow:hidden','<div class="mk-ou" style="background:#B84A2E;color:#FBF8F3;font-size:36px;padding:34px 24px 18px">Online shop</div>'+[0,1,2,3].map(function(i){return '<div style="position:absolute;left:'+(16+(i%2)*162)+'px;top:'+(120+Math.floor(i/2)*230)+'px;width:146px;height:212px;border-radius:16px;background:'+['#F0D9B8','#E3B9A0','#D5DCCB','#F0C77E'][i]+'"><svg viewBox="0 0 146 212" width="146" height="212"><g transform="translate(36,18) scale(.72)">'+BTL(i%3)+'</g><rect x="14" y="168" width="80" height="12" rx="6" fill="#0F0E0C"/><rect x="14" y="188" width="54" height="12" rx="6" fill="#B84A2E"/></svg></div>'}).join(''));IN(L,p,@O@,'left',{r:-3});
var q=LAP(L,540,640,430,{html:'<div class="mk-ou" style="color:#F0C77E;font-size:34px;padding:18px 20px">Agency jasa</div><svg viewBox="0 0 400 180" width="400" height="180" style="position:absolute;left:0;top:70px"><rect x="20" y="0" width="110" height="80" rx="8" fill="#B84A2E"/><rect x="145" y="0" width="110" height="80" rx="8" fill="#C8944A"/><rect x="270" y="0" width="110" height="80" rx="8" fill="#F4EBD9"/><rect x="20" y="96" width="235" height="60" rx="8" fill="#F4EBD9"/><rect x="270" y="96" width="110" height="60" rx="8" fill="#6f9a5a"/></svg>'});IN(L,q.e,@A@,'right',{r:2});
var tg=SV(L,540,1190,10,10,TGT(140));IN(L,tg,@M@-1,'pop');ARW(L,700,1130,'',@M@,{flip:true});
@SUB@""", O=w20o, A=w20a, M=w20m, SUB=sub(20, y=1430)), tr=True, dolly=.03)
ev(20, .1, 'stamp'); ev(20, w20o, 'slide'); ev(20, w20a, 'slide'); ev(20, w20m + .15, 'stamp')
# 21 ditulis pakai semangat, tanpa buka data
w21s, w21t = T_(21, 'semangat', 1.7, -.2), T_(21, 'tanpa', 2.4, -.2)
scene(21, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#22343f,#141f26)');
DV(L,'left:0;top:0;width:1080px;height:770px;background:linear-gradient(#D9703F,#B84A2E)');
var nt=SV(L,170,290,740,400,'<rect width="740" height="400" rx="16" fill="#FBF8F3" stroke="#0F0E0C" stroke-width="8"/><g stroke="#E8D9BC" stroke-width="5"><path d="M30 130 H710 M30 230 H710 M30 330 H710"/></g>');
TY(L,L.root,220,340,110,'Omzet 10x!!!',.15,{cls:'mk-fr',c:'#B84A2E',cps:9});
var pn=SV(L,0,0,80,260,'<g transform="rotate(28 10 250)"><rect x="0" y="0" width="34" height="190" rx="8" fill="#C8944A" stroke="#0F0E0C" stroke-width="6"/><path d="M0 190 H34 L17 246z" fill="#F4EBD9" stroke="#0F0E0C" stroke-width="6"/></g>');
var fl=[];for(var i=0;i<6;i++)fl.push(SV(L,90+i*160,560,130,230,'<path d="M95 360 Q-10 320 24 200 Q40 150 60 120 Q66 170 88 180 Q60 90 120 0 Q116 90 156 140 Q196 210 166 290 Q150 350 95 360z" fill="#E0703A" stroke="#0F0E0C" stroke-width="7"/><path d="M95 360 Q40 340 56 260 Q70 220 92 190 Q96 240 122 250 Q140 330 95 360z" fill="#F0C77E"/>',190,360));
DV(L,'left:0;top:770px;width:1080px;height:12px;background:#0F0E0C');
var lo=DV(L,'left:0;top:0;width:1080px;height:1920px');
SV(L,190,1070,700,130,'<rect x="0" y="20" width="700" height="46" rx="16" fill="#4a5a63" stroke="#0F0E0C" stroke-width="7"/><rect x="-30" y="62" width="760" height="40" rx="14" fill="#9a9590" stroke="#0F0E0C" stroke-width="7"/><rect x="230" y="28" width="240" height="30" rx="8" fill="#F4EBD9"/><text x="350" y="53" text-anchor="middle" font-family="Outfit" font-weight="700" font-size="26">DATA 2026</text>',700,130,lo);
SV(L,190,950,700,150,'<g fill="none" stroke="#F4EBD9" stroke-width="4" opacity=".7"><path d="M0 138 L70 20 M0 138 L150 60 M0 138 L190 130 M50 54 Q80 70 92 90 Q104 110 98 134 M26 96 Q46 104 50 116 Q56 126 50 136"/></g><g fill="#d8cfc0" opacity=".5"><ellipse cx="420" cy="140" rx="200" ry="10"/><ellipse cx="560" cy="136" rx="80" ry="8"/></g>',700,150,lo);
var z=DV(L,'left:0;top:840px;width:1080px;text-align:center;font-size:92px;line-height:1;color:#F4EBD9','Dibuka: <span style="color:#F0C77E">0 kali</span>','mk-fr',lo);
L.on(function(t){var k=MK.pr(t,.15,1.3);pn.style.transform='translate('+(250+k*600)+'px,'+(190+Math.sin(t*22)*12*(k<1?1:0))+'px)';fl.forEach(function(e,i){var q=MK.E.out(MK.pr(t,@S@+i*.04,.35));e.style.opacity=q;e.style.transformOrigin='50% 100%';e.style.transform='scale('+(1+.08*Math.sin(t*9+i))+','+(q*(1.1+.18*Math.sin(t*11+i*1.7)))+')'});lo.style.opacity=MK.pr(t,@T@,.3);lo.style.transform='translateY('+(1-MK.E.out(MK.pr(t,@T@,.4)))*120+'px)'});
@SUB@""", S=w21s, T=w21t, SUB=sub(21)), tr=True, dolly=.02)
ev(21, .2, 'scratch'); ev(21, .8, 'scratch'); ev(21, w21t, 'pop')
# 22 buka dashboard toko
ud22 = FD('d22')
w22b, w22l = T_(22, 'buka', 2.8, -.1), T_(22, 'laporan', 5, -.3)
BARS = lambda idp, n, w, h, col: ''.join('<rect id="%s%d" x="%d" y="0" width="%d" height="%d" rx="6" fill="%s"/>' % (idp, i, i * (w // n), w // n - 10, h, col) for i in range(n))
scene(22, R("""KAMAR(L,{sy:360});RING(L,800,520,190);
var d=FIG(L,'@D@',80,660,310);
MEJA(L,40,1060,1000);
var q=LAP(L,400,640,560,{k:function(t){return MK.E.out(MK.pr(t,@B@,.7))},html:'<div class="mk-ou" style="font-size:30px;color:#F4EBD9;padding:18px 24px">Dashboard toko 2026</div><svg viewBox="0 0 530 240" width="530" height="240" style="position:absolute;left:0;top:74px"><g id="br22" fill="#F0C77E"></g><path id="ln22" d="M30 190 L110 160 L190 172 L270 120 L350 132 L430 84 L500 60" fill="none" stroke="#E0703A" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="620"/></svg>'});
var gl=DV(L,'left:330px;top:560px;width:700px;height:560px;border-radius:50%;background:radial-gradient(rgba(255,240,200,.5),rgba(255,240,200,0) 68%)');
var pp=SV(L,690,860,260,330,'<path d="M0 0 H260 V330 H0z" fill="#FBF8F3" stroke="#0F0E0C" stroke-width="7"/><text x="24" y="54" font-family="Fraunces" font-weight="800" font-size="34">Laporan</text><text x="24" y="92" font-family="Fraunces" font-weight="800" font-size="34">keuangan</text><g stroke="#CDBFA5" stroke-width="9" stroke-linecap="round"><path d="M24 130 H150 M24 164 H130 M24 198 H160 M24 232 H120"/></g><g stroke="#B84A2E" stroke-width="9" stroke-linecap="round"><path d="M190 130 H236 M180 164 H236 M196 198 H236 M170 232 H236"/></g><path d="M24 272 H236" stroke="#0F0E0C" stroke-width="6"/><path d="M150 300 H236" stroke="#0F0E0C" stroke-width="12"/>');IN(L,pp,@P@,'right',{r:5});
CHIP(L,96,270,'Sebelum nulis target 2027',.2,{bg:'#0F0E0C',c:'#F4EBD9',fs:46,m:'left'});
L.on(function(t){SMILE('@D@',.6);HEAD('@D@',10);BOB('@D@',t,1.6);ARM('@D@','ra',t>@B@-.4?-72:-14);ARM('@D@','la',10);gl.style.opacity=MK.pr(t,@B@+.4,.4)*.8;var s='';for(var i=0;i<7;i++){var h=[60,86,74,120,108,150,172][i]*MK.E.out(MK.pr(t,@B@+.5+i*.08,.4));s+='<rect x="'+(18+i*72)+'" y="'+(232-h)+'" width="46" height="'+h+'" rx="6"/>'}var g=$('br22');if(g)g.innerHTML=s;var l=$('ln22');if(l)l.setAttribute('stroke-dashoffset',620*(1-MK.pr(t,@B@+1,.8)))});
@SUB@""", D=ud22, B=w22b, P=w22l, SUB=sub(22)), tr=True, dolly=.07)
ev(22, .2, 'pop'); ev(22, w22b + .1, 'slide'); ev(22, w22l, 'slide')
# 23 omzet yang beneran masuk tiap bulan
w23 = T_(23, 'omzet', .4, -.3)
scene(23, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#1b2630,#0f151a)');
DV(L,'left:60px;top:270px;width:960px;height:1090px;border-radius:40px;background:#24313c;border:6px solid #0F0E0C;box-sizing:border-box');
DV(L,'left:110px;top:310px;font-size:52px;color:#F4EBD9','Omzet masuk per bulan','mk-fr');DV(L,'left:110px;top:384px;font-size:32px;color:#9fb0ba','2026 · contoh','mk-ou');
var H=[300,340,320,420,380,400,430,620,560,520,540,600],M='JFMAMJJASOND',gr='';for(var i=0;i<5;i++)gr+='<path d="M0 '+(i*170)+' H860"/>';SV(L,110,500,860,700,'<g stroke="#3a4a57" stroke-width="4">'+gr+'</g>');
var B=[];H.forEach(function(h,i){B.push(DV(L,'left:'+(116+i*72)+'px;top:'+(1240-h)+'px;width:54px;height:'+h+'px;border-radius:12px 12px 0 0;background:'+(i==7?'#E0703A':'#F0C77E')+';transform-origin:bottom'));DV(L,'left:'+(116+i*72)+'px;top:1254px;width:54px;text-align:center;font-size:36px;color:#F4EBD9',M[i],'mk-ou')});
var g=SV(L,0,0,260,260,'<circle cx="100" cy="100" r="86" fill="rgba(251,248,243,.16)" stroke="#F4EBD9" stroke-width="16"/><path d="M164 164 L236 236" stroke="#C8944A" stroke-width="30" stroke-linecap="round"/>');
L.on(function(t){B.forEach(function(e,i){e.style.transform='scaleY('+MK.E.over(MK.pr(t,@A@+i*.09,.35))+')'});var k=MK.E.io(MK.pr(t,@A@+.2,1.7));g.style.transform='translate('+(60+k*720)+'px,'+(800-k*280+Math.sin(k*9)*40)+'px)'});
@SUB@""", A=w23, SUB=sub(23, y=1430)), tr=True, dolly=.04)
[ev(23, w23 + .1 + i * .18, 'tick') for i in range(6)]
# 24 cek mana yang molor dan kenapa
w24m, w24k = T_(24, 'molor', 2.7, -.2), T_(24, 'kenapa', 3.5, -.2)
scene(24, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:#F4EBD9');DV(L,'left:0;top:0;width:1080px;height:1920px;background:repeating-linear-gradient(90deg,rgba(200,148,74,.16) 0 74px,transparent 74px 148px)');
var T=[['Campaign tanggal kembar',0,300,0],['Live mingguan',140,300,60],['Serum baru',120,230,430],['Paket bundling',430,260,30]],E=[];
T.forEach(function(a,i){var y=330+i*250;var r=DV(L,'left:0;top:'+y+'px;width:1080px;height:230px');E.push(r);DV(L,'left:96px;top:0;font-size:46px;color:#0F0E0C',a[0],'mk-ou',r);
 DV(L,'left:'+(96+a[1])+'px;top:72px;width:'+a[2]+'px;height:84px;border-radius:20px;background:#C8944A;border:6px solid #0F0E0C;box-sizing:border-box','','',r);
 if(a[3]){var x=DV(L,'left:'+(96+a[1]+a[2]-10)+'px;top:72px;width:'+(a[3]+10)+'px;height:84px;border-radius:0 20px 20px 0;background:repeating-linear-gradient(45deg,#B84A2E 0 18px,#D9704F 18px 36px);border:6px solid #0F0E0C;box-sizing:border-box;transform-origin:left','','',r);L.on(function(t){x.style.transform='scaleX('+MK.E.out(MK.pr(t,i==2?@M@-.3:1+i*.15,.5))+')'})}
 L.on(function(t){var k=MK.E.out(MK.pr(t,.1+i*.14,.35));r.style.opacity=k*(t>@M@&&i!=2?(t>@K@-.1?.12:.35):1);r.style.transform='translateX('+(1-k)*-200+'px)'})});
MK.InkPath(L,{d:'M120 812 C300 780 860 786 960 820 C1050 860 1040 980 940 1006 C700 1040 260 1034 120 1004 C30 980 40 850 150 806',color:'#B84A2E',w:11,at:@M@,dur:.5,marker:true});
CHIP(L,470,770,'molor 5 bulan',@M@+.1,{bg:'#B84A2E',c:'#FBF8F3',fs:44,m:'stamp',r:3});
CHIP(L,150,1050,'izin BPOM',@K@,{fs:46,r:-3});CHIP(L,500,1080,'supplier telat',@K@+.25,{fs:46,r:2});
@SUB@""", M=w24m, K=w24k, SUB=sub(24, INK, 1430).replace('dark:true', 'dark:false')), tr=True, dolly=.02)
ev(24, w24m, 'scratch'); ev(24, w24k, 'pop'); ev(24, w24k + .25, 'pop')
# 25 target baru berdiri di atas angka itu
ud25 = FD('d25')
w25 = T_(25, 'angka', 1.4, -.2)
scene(25, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#F6DDB0,#EDB57C 60%,#C96F45 75%)');
var cl=[0,1,2].map(function(i){return SV(L,60+i*360,330+(i%2)*110,280,110,'<path d="M40 100 Q0 96 10 64 Q20 36 60 44 Q80 0 134 18 Q190 0 206 44 Q262 40 262 74 Q262 100 226 100z" fill="#FBF8F3" opacity=".85"/>')});
DV(L,'left:0;top:1330px;width:1080px;height:590px;background:#7d3d29;border-top:12px solid #0F0E0C');
var a=DV(L,'left:190px;top:1030px;width:700px;height:300px;background:#C8944A;border:9px solid #0F0E0C;box-sizing:border-box;border-radius:14px;text-align:center;font-size:92px;line-height:1.05;padding-top:44px;color:#0F0E0C','Angka 2026<div class="mk-ou" style="font-size:38px;margin-top:10px">yang beneran kecapai</div>','mk-fr');
var b=DV(L,'left:290px;top:810px;width:500px;height:220px;background:#B84A2E;border:9px solid #0F0E0C;box-sizing:border-box;border-radius:14px;text-align:center;font-size:76px;line-height:200px;color:#FBF8F3','Target 2027','mk-fr');
var d=FIG(L,'@D@',430,450,195);var f=SV(L,630,440,150,380,'<path d="M10 374 V8" stroke="#0F0E0C" stroke-width="12" stroke-linecap="round"/><path id="fg25" d="M10 12 H140 L112 52 L140 92 H10z" fill="#F0C77E" stroke="#0F0E0C" stroke-width="7"/>');
L.on(function(t){var k=MK.pr(t,.15,.35),q=MK.pr(t,@A@-.3,.35);b.style.transform='translateY('+(-(1-k*k)*900)+'px)';a.style.boxShadow=t>@A@?'0 0 0 '+(14+6*Math.sin(t*6))+'px rgba(255,246,223,.7)':'none';var j=MK.E.out(MK.pr(t,.5,.4));d.style.opacity=f.style.opacity=j>0?1:0;d.style.transform='translateY('+(1-j)*-500+'px)';f.style.transform='translateY('+(1-j)*-500+'px)';SMILE('@D@',1);ARM('@D@','ra',-120+Math.sin(t*5)*8);ARM('@D@','la',30);cl.forEach(function(e,i){e.style.transform='translateX('+t*(10+i*6)+'px)'})});
@SUB@""", D=ud25, A=w25, SUB=sub(25, y=1440)), tr=True, dolly=.04)
ev(25, .45, 'stamp'); ev(25, w25, 'pop')
# 26 cadangan waktu dan biaya
w26w, w26s, w26b, w26d = T_(26, 'waktunya', 2.3, -.2), T_(26, 'separuh', 3.8, -.4), T_(26, 'biayanya', 4.7, -.2), T_(26, 'dua', 5.7, -.3)
scene(26, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#2f4a3a,#1a2b21)');DV(L,'left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 45%,rgba(240,199,126,.18),rgba(240,199,126,0) 60%)');
var h=DV(L,'left:96px;top:260px;font-size:120px;line-height:1;color:#F4EBD9','Kasih <span style="color:#F0C77E">cadangan</span>','mk-fr');IN(L,h,.1,'up');
function ROW(y,ic,ti,a,b,w1,w2,at,bt,pc){var r=DV(L,'left:0;top:'+y+'px;width:1080px;height:420px');OP(L,r,at,.25);
 SV(L,96,0,110,110,ic,100,100,r);DV(L,'left:230px;top:6px;font-size:64px;line-height:1;color:#F4EBD9',ti,'mk-fr',r);DV(L,'left:232px;top:76px;font-size:32px;color:#a9bfae','contoh','mk-ou',r);
 DV(L,'left:96px;top:140px;width:'+w1+'px;height:170px;background:#C8944A;border:7px solid #0F0E0C;box-sizing:border-box;border-radius:24px 0 0 24px;font-size:56px;line-height:156px;text-align:center;color:#0F0E0C',a,'mk-fr',r);
 var x=DV(L,'left:'+(89+w1)+'px;top:140px;width:'+w2+'px;height:170px;background:repeating-linear-gradient(45deg,#F4EBD9 0 22px,#F0C77E 22px 44px);border:7px solid #0F0E0C;box-sizing:border-box;border-radius:0 24px 24px 0;transform-origin:left','','',r);
 var y2=DV(L,'left:'+(89+w1+w2/2-140)+'px;top:324px;width:280px;text-align:center;font-size:50px;color:#F0C77E',b,'mk-fr',r);var p=DV(L,'left:'+(89+w1+w2/2-120)+'px;top:40px;width:240px;text-align:center;font-size:72px;line-height:1;color:#F0C77E',pc,'mk-fr',r);
 L.on(function(t){var k=MK.E.over(MK.pr(t,bt,.4));x.style.transform='scaleX('+k+')';y2.style.opacity=p.style.opacity=MK.pr(t,bt+.15,.25)})}
ROW(500,'<circle cx="50" cy="50" r="42" fill="#F4EBD9" stroke="#0F0E0C" stroke-width="7"/><path d="M50 24 V50 L68 62" fill="none" stroke="#B84A2E" stroke-width="8" stroke-linecap="round"/>','Waktu','6 bulan','+3 bulan',560,290,@A@,@B@,'+½');
ROW(930,'<ellipse cx="50" cy="74" rx="42" ry="15" fill="#8a6326" stroke="#0F0E0C" stroke-width="6"/><ellipse cx="50" cy="54" rx="42" ry="15" fill="#C8944A" stroke="#0F0E0C" stroke-width="6"/><ellipse cx="50" cy="34" rx="42" ry="15" fill="#F0C77E" stroke="#0F0E0C" stroke-width="6"/>','Biaya','Rp50 juta','+Rp10 juta',690,160,@E@,@F@,'+20%');
@SUB@""", A=w26w, B=w26s, E=w26b, F=w26d, SUB=sub(26)), tr=True, dolly=.02)
ev(26, w26s, 'slide'); ev(26, w26s + .3, 'pop'); ev(26, w26d, 'slide'); ev(26, w26d + .3, 'pop')
# 27 payung cadangan, hujan hal tak terduga
ud27 = FD('d27')
scene(27, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#4a5a66,#2b3740 65%)');DV(L,'left:0;top:1310px;width:1080px;height:610px;background:linear-gradient(#26323a,#131a1f);border-top:10px solid #0F0E0C');
var rn=[];for(var i=0;i<46;i++)rn.push(DV(L,'left:'+((i*83)%1100)+'px;top:0;width:5px;height:'+(50+i%4*16)+'px;border-radius:3px;background:#9fb6c2;opacity:.55'));
var d=FIG(L,'@D@',283,830,260);
var um=SV(L,190,520,700,560,'<path d="M350 90 V500 Q350 548 392 548 Q424 548 424 512" fill="none" stroke="#0F0E0C" stroke-width="18" stroke-linecap="round"/><path d="M20 290 Q50 40 350 40 Q650 40 680 290 Q625 235 570 290 Q515 235 460 290 Q405 235 350 290 Q295 235 240 290 Q185 235 130 290 Q75 235 20 290z" fill="#B84A2E" stroke="#0F0E0C" stroke-width="9" stroke-linejoin="round"/><path d="M350 40 Q230 120 240 290 Q295 235 350 290 Q405 235 460 290 Q470 120 350 40z" fill="#F0C77E" stroke="#0F0E0C" stroke-width="7"/><path d="M350 40 V6" stroke="#0F0E0C" stroke-width="16" stroke-linecap="round"/><text x="350" y="212" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="37" fill="#0F0E0C">cadangan</text>');
var W=['retur?','kurir libur?','harga naik?','akun error?','admin resign?','stok telat?'],X=[60,640,330,90,700,380];
W.forEach(function(w,i){var e=DV(L,'left:'+X[i]+'px;top:0;padding:12px 26px;border-radius:18px;background:#F4EBD9;border:5px solid #0F0E0C;font-size:42px;color:#0F0E0C;white-space:nowrap',w,'mk-ou');var a=i*.32-.5;L.on(function(t){var p=t-a,y=p*820+100,lim=(i==0||i==3)?600:(i==2||i==5)?470:600;var x=0,r=0,o=1;if(y>lim){var q=(y-lim)/820;x=(i==2?-1:i==5?1:X[i]<400?-1:1)*q*560;y=lim+q*q*900-q*260;r=(x>0?1:-1)*q*90}e.style.opacity=p>0&&y<1300?1:0;e.style.transform='translate('+x+'px,'+y+'px) rotate('+r+'deg)'})});
L.on(function(t){rn.forEach(function(e,i){var y=((t*1500+i*211)%1500);var x=(i*83)%1100;var under=x>200&&x<880&&y>560;e.style.transform='translateY('+y+'px)';e.style.opacity=under||y>1290?0:.5});SMILE('@D@',1);ARM('@D@','ra',-128);ARM('@D@','la',10);BOB('@D@',t,2);um.style.transform='rotate('+Math.sin(t*2)*1.5+'deg)'});
@SUB@""", D=ud27, SUB=sub(27)), tr=True, dolly=.04)
[ev(27, .3 + i * .4, 'tick') for i in range(5)]
# 28 pecah per tiga bulan: belok ketahuan dari Maret
w28t, w28m, w28r, w28d = T_(28, 'tiga', .9, -.2), T_(28, 'melenceng', 2.3, -.3), T_(28, 'maret', 4, -.2), T_(28, 'desember', 5.6, -.4)
scene(28, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:#E9D3B4');var ct='';for(var i=0;i<9;i++)ct+='<ellipse cx="'+(200+i*20)+'" cy="'+(600+i*30)+'" rx="'+(90+i*90)+'" ry="'+(60+i*80)+'"/>';SV(L,0,0,1080,1920,'<g fill="none" stroke="#D4B485" stroke-width="5">'+ct+'</g>');
DV(L,'left:0;top:1390px;width:1080px;height:530px;background:#4a2d1c;border-top:10px solid #0F0E0C');
var P='M160 1270 V420';SV(L,0,0,1080,1400,'<path d="M330 1290 V380" stroke="#0F0E0C" stroke-width="58" stroke-linecap="round"/><path d="M330 1290 V380" stroke="#FBF8F3" stroke-width="44" stroke-linecap="round"/><path d="M330 1280 V390" stroke="#C8944A" stroke-width="7" stroke-dasharray="26 22"/>');
[['Maret',1090],['Juni',870],['September',650],['Desember',430]].forEach(function(a,i){var e=SV(L,330,a[1],10,10,'<circle r="40" fill="'+(i==0?'#B84A2E':'#F0C77E')+'" stroke="#0F0E0C" stroke-width="8"/><text y="15" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="42" fill="'+(i==0?'#FBF8F3':'#0F0E0C')+'">'+(i+1)+'</text>');IN(L,e,@T@+i*.15,'pop');var l=DV(L,'left:60px;top:'+(a[1]-26)+'px;width:210px;text-align:right;font-size:'+(i>1?38:44)+'px;line-height:52px;color:#0F0E0C',a[0],'mk-ou');OP(L,l,@T@+i*.15)});
SV(L,270,268,130,120,'<path d="M60 116 V6" stroke="#0F0E0C" stroke-width="12" stroke-linecap="round"/><path d="M60 8 H150 L128 40 L150 70 H60z" fill="#B84A2E" stroke="#0F0E0C" stroke-width="6"/>');
MK.InkPath(L,{d:'M330 1280 C330 1200 400 1160 480 1090',color:'#B84A2E',w:16,at:@M@,dur:.7});
MK.InkPath(L,{d:'M480 1090 C520 1040 440 960 372 930',color:'#3d6b3a',w:16,at:@R@+.35,dur:.6});
var fr=MK.InkPath(L,{d:'M480 1090 C640 960 760 760 890 450',color:'#B84A2E',w:12,at:@E@-.3,dur:.8});
var g=SV(L,390,980,200,200,'<circle cx="86" cy="86" r="74" fill="rgba(255,255,255,.25)" stroke="#0F0E0C" stroke-width="16"/><path d="M142 142 L200 200" stroke="#0F0E0C" stroke-width="28" stroke-linecap="round"/>');IN(L,g,@R@,'pop');
CHIP(L,610,1080,'ketahuan di Maret',@R@+.1,{bg:'#3d6b3a',c:'#FBF8F3',fs:42});CHIP(L,610,370,'baru sadar',@E@+.1,{bg:'#B84A2E',c:'#FBF8F3',fs:42});
var h=DV(L,'left:480px;top:560px;width:500px;font-size:88px;line-height:1;color:#0F0E0C','Cek tiap<br><span style="color:#B84A2E">3 bulan</span>','mk-fr');IN(L,h,@T@,'up',{out:@E@-.5});
@SUB@""", T=w28t, M=w28m, R=w28r, E=w28d, SUB=sub(28, y=1440)), tr=True, dolly=.02)
[ev(28, w28t + i * .15, 'pop') for i in range(4)]; ev(28, w28m, 'scratch'); ev(28, w28r, 'chime'); ev(28, w28d - .3, 'scratch')
# 29 angkanya dari mana?
w29 = T_(29, 'angkanya', 2.8, -.2)
scene(29, R("""DV(L,'left:0;top:0;width:1080px;height:1920px;background:radial-gradient(90% 60% at 50% 50%,#D9703F,#B84A2E 45%,#6e2716 100%)');
var p=HP(L,170,540,740,860);TY(L,p.b,44,30,76,'Target 2027',null,{cls:'mk-fr'});CEK(L,p.b,44,192);TY(L,p.b,112,186,56,'Omzet naik 2x',null);CEK(L,p.b,44,302);TY(L,p.b,112,296,56,'Buka cabang baru',null);CEK(L,p.b,44,412);TY(L,p.b,112,406,56,'Tambah 5 produk',null);
MK.MarkerCircle(L,{x:470,y:856,w:170,h:60,at:@A@+.2,seed:9});
[['?',700,1130,150],['?',800,1010,110],['?',600,1190,90]].forEach(function(q,i){var e=DV(L,'left:'+q[1]+'px;top:'+q[2]+'px;font-size:'+q[3]+'px;line-height:1;color:#B84A2E',q[0],'mk-fr');IN(L,e,@A@+.3+i*.15,'pop',{r:[8,-10,14][i]})});
var a=DV(L,'left:0;top:280px;width:1080px;text-align:center;font-size:76px;line-height:1.05;color:#FBF8F3','Buka lagi target<br>yang udah kamu tulis','mk-fr'),b=DV(L,'left:0;top:290px;width:1080px;text-align:center;font-size:120px;line-height:1;color:#F0C77E','Angkanya<br>dari mana?','mk-fr');IN(L,b,@A@,'stamp');
L.headline=true;L.on(function(t){a.style.opacity=1-MK.pr(t,@A@-.15,.15);p.e.style.transform='translateY('+(1-MK.E.out(MK.pr(t,0,.5)))*500+'px) rotate('+Math.sin(t*1.3)*1.2+'deg)'});
@SUB@""", A=w29, SUB=sub(29)), tr=True, dolly=.05)
ev(29, w29, 'stamp'); ev(29, w29 + .3, 'scratch')
# 30 CTA: susun bareng, panah 2027 kena sasaran
ua30, ub30 = FD('a30'), F('b30', 'par', True)
w30p, w30t = T_(30, 'partner', .9, -.1), T_(30, 'bareng', 3.2, -.2)
scene(30, R("""KAMAR(L,{noshelf:true,nowin:true});DV(L,'left:0;top:0;width:1080px;height:1920px;background:radial-gradient(60% 40% at 50% 38%,rgba(255,244,214,.65),rgba(255,244,214,0))');
var tg=SV(L,540,700,10,10,TGT(210));
var a=FIG(L,'@A@',110,740,280),b=FIG(L,'@B@',690,740,280);
MEJA(L,150,1100,780);var q=LAP(L,420,950,240,{html:'<svg viewBox="0 0 220 130" width="212" height="126"><path d="M14 104 L60 80 L106 88 L152 50 L200 22" fill="none" stroke="#F0C77E" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>'});
ARW(L,545,700,'2027',@T@,{lx:60,ly:-150,c:'#3d6b3a'});
CHIP(L,96,300,'Kirim ke partner atau timmu',@P@,{bg:'#0F0E0C',c:'#F4EBD9',fs:58,cls:'mk-fr',m:'down'});
var pl=SV(L,0,0,130,110,'<path d="M0 50 L126 0 L84 106 L56 66z" fill="#FBF8F3" stroke="#0F0E0C" stroke-width="6" stroke-linejoin="round"/><path d="M126 0 L56 66 L60 100 L74 82" fill="#E0B981" stroke="#0F0E0C" stroke-width="5" stroke-linejoin="round"/>');
var cf=[];for(var i=0;i<26;i++)cf.push(DV(L,'left:540px;top:700px;width:18px;height:26px;border-radius:4px;background:'+['#B84A2E','#C8944A','#3d6b3a','#FBF8F3'][i%4]));
var hd=DV(L,'left:0;top:1500px;width:1080px;text-align:center;font-size:44px;color:#F0C77E','@aldysyahreza','mk-ou');OP(L,hd,@T@+1.2);
L.on(function(t){SMILE('@A@',1);SMILE('@B@',1);var y=t>@T@+.2;ARM('@A@','ra',y?-155+Math.sin(t*9)*10:-60);ARM('@A@','la',y?150:10);ARM('@B@','ra',y?-155+Math.sin(t*9+1)*10:-60);ARM('@B@','la',y?150:10);BOB('@A@',t*(y?3:1),y?6:2);BOB('@B@',t*(y?3:1)+1,y?6:2);
 var k=MK.pr(t,.2,1.1);pl.style.opacity=k>0&&k<1?1:0;pl.style.transform='translate('+(300+k*430)+'px,'+(900-Math.sin(k*Math.PI)*330)+'px) rotate('+(-20+k*50)+'deg)';
 cf.forEach(function(e,i){var p=t-@T@-.2,an=i*2.4,v=300+(i*67)%340;e.style.opacity=p>0&&p<2.6?Math.min(1,(2.6-p)*2):0;e.style.transform='translate('+Math.cos(an)*v*Math.min(p,1.3)+'px,'+(Math.sin(an)*v*p-240*p+430*p*p)+'px) rotate('+p*300+i*20+'deg)'})});
@SUB@""", A=ua30, B=ub30, P=w30p, T=w30t, SUB=sub(30)), tr=True, dolly=.03)
ev(30, .3, 'slide'); ev(30, w30p, 'pop'); ev(30, w30t + .15, 'stamp'); ev(30, w30t + .3, 'chime')
