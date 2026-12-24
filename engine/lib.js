// InfoCapsule4U character + scene library (canvas 2D). Size comes from the page: anim.html?ep=<episode>&w=1080&h=1920
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||1080),H=+(Q.get('h')||1920);const cv=document.getElementById('c');cv.width=W;cv.height=H;let g=cv.getContext('2d');
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t;
const pr=(t,a,b)=>clamp((t-a)/(b-a)),io=x=>x*x*(3-2*x),eo=x=>1-Math.pow(1-x,3);
const back=x=>{const c=1.9;return x<=0?0:x>=1?1:1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const rnd=s=>{let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const P=f=>{const p=new Path2D();f(p);return p};
const RIM='#ffcf96';
function inner(p,dx,dy,col,a=1){g.save();g.clip(p);const q=new Path2D();q.rect(-5000,-5000,10000,10000);q.addPath(p,new DOMMatrix().translate(dx,dy));g.globalAlpha*=a;g.fillStyle=col;g.fill(q,'evenodd');g.restore()}
// flat fill + shade on far side + rim on lit side
function S(p,fill,o={}){g.fillStyle=fill;g.fill(p);if(o.shade!==0)inner(p,-(o.sx??-9),-(o.sy??-7),'#0d0a26',o.shade??.22);if(o.rim!==0)inner(p,o.rx??-3,o.ry??3,o.rc??RIM,o.rim??.75)}
function at(x,y,s,r,f){g.save();g.translate(x,y);g.rotate(r||0);if(Array.isArray(s))g.scale(s[0],s[1]);else g.scale(s,s);f();g.restore()}
function glow(x,y,r,col,a=1){g.save();g.globalCompositeOperation='screen';g.globalAlpha*=clamp(a);const k=g.createRadialGradient(x,y,0,x,y,r);k.addColorStop(0,col);k.addColorStop(.35,col+'77');k.addColorStop(.7,col+'1c');k.addColorStop(1,col+'00');g.fillStyle=k;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
const rr=(x,y,w,h,r)=>P(p=>p.roundRect(x,y,w,h,r));
const circ=(x,y,r)=>P(p=>p.arc(x,y,r,0,7));
const ell=(x,y,a,b,r=0)=>P(p=>p.ellipse(x,y,a,b,r,0,7));
function lg(x0,y0,x1,y1,...c){const k=g.createLinearGradient(x0,y0,x1,y1);c.forEach((q,i)=>k.addColorStop(i/(c.length-1),q));return k}
function line(pts,w,col,cap='round'){g.strokeStyle=col;g.lineWidth=w;g.lineCap=cap;g.lineJoin='round';g.beginPath();pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.stroke()}
function txt(s,x,y,sz,col,o={}){g.font=`${o.w||800} ${sz}px Baloo`;g.textAlign=o.al||'center';g.textBaseline='middle';if(o.st){g.lineJoin='round';g.lineWidth=o.sw||sz*.2;g.strokeStyle=o.st;g.strokeText(s,x,y)}g.fillStyle=col;g.fillText(s,x,y)}
// bent limb a->joint->b with smooth elbow, returns outline
function limb(a,j,b,w0,w1,w2){const n=22,pts=[];const q=(u,v,t)=>[lerp(u[0],v[0],t),lerp(u[1],v[1],t)];const k=.62;const j1=q(a,j,k),j2=q(b,j,k);
 for(let i=0;i<=n;i++)pts.push(q(a,j1,i/n));for(let i=1;i<=n;i++){const t=i/n;pts.push(q(q(j1,j,t),q(j,j2,t),t))}for(let i=1;i<=n;i++)pts.push(q(j2,b,i/n));
 const N=pts.length,L=[],R=[];for(let i=0;i<N;i++){const u=pts[Math.max(0,i-1)],v=pts[Math.min(N-1,i+1)];const an=Math.atan2(v[1]-u[1],v[0]-u[0]);const f=i/(N-1),w=f<.5?lerp(w0,w1,f*2):lerp(w1,w2,f*2-1);L.push([pts[i][0]+Math.sin(an)*w,pts[i][1]-Math.cos(an)*w]);R.push([pts[i][0]-Math.sin(an)*w,pts[i][1]+Math.cos(an)*w])}
 const A0=Math.atan2(pts[1][1]-a[1],pts[1][0]-a[0]),A1=Math.atan2(b[1]-pts[N-2][1],b[0]-pts[N-2][0]);
 return P(p=>{p.moveTo(...L[0]);L.forEach(q=>p.lineTo(...q));p.arc(b[0],b[1],w2,A1-Math.PI/2,A1+Math.PI/2);R.reverse().forEach(q=>p.lineTo(...q));p.arc(a[0],a[1],w0,A0+Math.PI/2,A0+Math.PI*1.5);p.closePath()})}
function ik(a,b,l1,l2,s){let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.min(Math.hypot(dx,dy),l1+l2-.5);const an=Math.atan2(dy,dx),c=Math.acos(clamp((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1));return[a[0]+Math.cos(an+s*c)*l1,a[1]+Math.sin(an+s*c)*l1]}
function hand(x,y,r,rot,skin,o={}){at(x,y,r/16,rot,()=>{S(P(p=>{p.moveTo(-12,-13);p.bezierCurveTo(4,-19,24,-15,29,-7);p.bezierCurveTo(33,2,27,13,14,15);p.bezierCurveTo(0,18,-12,15,-14,8);p.closePath()}),skin,o);S(P(p=>{p.moveTo(-6,-10);p.bezierCurveTo(2,-25,14,-26,17,-19);p.bezierCurveTo(16,-12,8,-8,4,-4);p.closePath()}),skin,o);line([[17,-5],[27,-3]],1.6,'#00000040');line([[15,3],[26,4]],1.6,'#00000040')})}
// side-profile head facing +x. origin = head centre
function head(o={}){const sk=o.skin||'#d99a63',hr=o.hair||'#2a1c22',m=o.mood||0,bl=o.blink||0;
 S(P(p=>{p.moveTo(-34,22);p.lineTo(22,48);p.bezierCurveTo(16,75,20,95,26,118);p.lineTo(-44,118);p.bezierCurveTo(-34,90,-38,60,-34,22)}),sk,{shade:.35,rim:.3});
 S(P(p=>{p.moveTo(26,-66);p.bezierCurveTo(46,-56,50,-42,49,-28);p.bezierCurveTo(46,-20,50,-14,56,-6);p.bezierCurveTo(63,3,69,8,65,13);p.bezierCurveTo(61,17,54,15,53,18);p.bezierCurveTo(60,23,59,27,53,29);p.bezierCurveTo(59,32,57,38,51,40);p.bezierCurveTo(49,45,54,50,49,58);p.bezierCurveTo(42,69,24,68,10,62);p.bezierCurveTo(-14,54,-30,40,-38,14);p.lineTo(-46,-50);p.closePath()}),sk,{rx:-3.5,ry:1.5,...o.lit});
 g.fillStyle='#ff6a4a22';g.fill(ell(26,20,14,9));
 // eye
 g.save();const e=P(p=>{p.moveTo(24,-9);p.quadraticCurveTo(35,-22+bl*12,46,-10);p.quadraticCurveTo(36,-1,24,-9)});g.fillStyle='#fff6e6';g.fill(e);g.clip(e);g.fillStyle='#2b1a14';g.fill(ell(39+(o.look||0),-10+(o.lookY||0),6,7.5));g.fillStyle='#fff';g.fill(circ(41+(o.look||0),-13,1.9));g.restore();
 line([[23,-10],[34,-17+bl*7],[46,-11]],3.2,'#2b1a14');line([[21,-30-m*5+(m<0?0:0)],[34,-35-m*7],[48,-29-m*(-1)*3]],5.5,hr);
 // mouth
 if(o.open)S(ell(47,29,8,4+o.open*7),'#5b1f22',{rim:0,shade:0});else line([[38,30-(o.smile||0)*4],[46,29],[53,28]],3,'#8a4a35');
 S(ell(-18,4,11,16,-.15),sk,{rim:.35});line([[-20,-3],[-14,4],[-20,10]],2.4,'#8a4a3580');
 if(o.helmet){S(P(p=>{p.moveTo(46,-38);p.bezierCurveTo(46,-100,-10,-112,-50,-92);p.bezierCurveTo(-92,-70,-92,0,-70,34);p.bezierCurveTo(-50,44,-32,40,-28,26);p.bezierCurveTo(-32,0,-18,-22,6,-28);p.lineTo(46,-32);p.closePath()}),o.helmet,{rim:1,rx:-4,ry:4});S(P(p=>{p.moveTo(38,-52);p.quadraticCurveTo(66,-50,72,-34);p.lineTo(40,-32);p.closePath()}),'#20203a',{rim:.4});line([[-26,24],[0,60],[22,64]],5,'#20203a');line([[-74,-20],[-40,-48],[20,-58]],7,'#ffffff55')}
 else{S(P(p=>{p.moveTo(38,-60);p.bezierCurveTo(40,-88,8,-104,-22,-98);p.bezierCurveTo(-66,-94,-86,-52,-74,-8);p.bezierCurveTo(-70,18,-56,34,-42,34);p.bezierCurveTo(-34,26,-36,10,-30,-2);p.bezierCurveTo(-26,-14,-14,-14,-8,-4);p.bezierCurveTo(-2,-16,-6,-34,6,-46);p.bezierCurveTo(16,-54,28,-52,38,-60)}),hr,{rim:.6,rc:'#e0a070',ry:4});
  if(o.beard)S(P(p=>{p.moveTo(-12,6);p.bezierCurveTo(-6,24,12,30,30,26);p.bezierCurveTo(40,18,50,18,56,19);p.bezierCurveTo(50,24,42,24,38,30);p.bezierCurveTo(44,36,52,36,53,39);p.bezierCurveTo(56,54,50,66,38,69);p.bezierCurveTo(10,70,-18,54,-28,26);p.closePath()}),hr,{rim:.3});
  if(o.cap){S(P(p=>{p.moveTo(-84,-52);p.bezierCurveTo(-96,-100,-40,-124,10,-118);p.bezierCurveTo(48,-114,60,-90,48,-62);p.closePath()}),o.cap,{rim:.9});S(rr(-80,-68,130,20,5),'#1a1a2c',{rim:.3});S(P(p=>{p.moveTo(34,-62);p.quadraticCurveTo(82,-60,90,-40);p.quadraticCurveTo(60,-46,30,-46);p.closePath()}),'#14142a',{rim:.6});g.fillStyle='#ffd166';g.fill(circ(26,-88,9))}}
}
function tyre(x,y,r,rot){at(x,y,1,0,()=>{S(circ(0,0,r),'#17152a',{rim:.5});S(circ(0,0,r*.58),'#8d93ad',{rim:.5});at(0,0,1,rot,()=>{for(let i=0;i<5;i++){g.rotate(Math.PI*2/5);S(rr(-3,-r*.55,6,r*.55,2),'#4b4f6b',{rim:0,shade:0})}});g.fillStyle='#2a2944';g.fill(circ(0,0,r*.16))})}
function beam(x,y,len,a){g.save();g.globalCompositeOperation='screen';g.globalAlpha*=a;g.fillStyle=lg(x,y,x+len,y,'#ffe2a088','#ffd98a00');g.beginPath();g.moveTo(x,y-14);g.lineTo(x+len,y-90);g.lineTo(x+len,y+120);g.lineTo(x,y+14);g.fill();g.restore();glow(x,y,90,'#ffdf9a',a)}
// ---------- vehicles (face right, origin = ground centre)
function scooter(o){const on=o.on??1;
 g.fillStyle='#00000066';g.fill(ell(0,8,250,16));
 if(on>0)beam(196,-232,620,on);
 S(limb([150,-54],[176,-140],[150,-262],11,10,10),'#8d93ad');
 tyre(-150,-54,54,o.rot);tyre(166,-54,54,o.rot);
 S(P(p=>{p.arc(166,-54,70,Math.PI*1.08,Math.PI*1.85);p.arc(166,-54,58,Math.PI*1.85,Math.PI*1.08,true);p.closePath()}),o.col,{});
 S(P(p=>{p.moveTo(-218,-150);p.bezierCurveTo(-200,-190,-120,-188,-40,-176);p.bezierCurveTo(-20,-150,-24,-96,0,-78);p.lineTo(70,-78);p.bezierCurveTo(100,-90,112,-170,132,-238);p.lineTo(182,-250);p.bezierCurveTo(190,-180,160,-96,112,-52);p.lineTo(-60,-50);p.bezierCurveTo(-80,-104,-150,-124,-206,-106);p.closePath()}),o.col,{rim:.9});
 S(P(p=>{p.moveTo(-212,-168);p.bezierCurveTo(-180,-204,-90,-196,-30,-186);p.bezierCurveTo(-20,-172,-30,-166,-50,-166);p.lineTo(-200,-158);p.closePath()}),'#1c1a33',{rim:.7});
 S(rr(-96,-150,58,60,10),'#1c1a33',{rim:.3});g.fillStyle=on>0?'#35e0c0':'#ff4d4d';g.fill(rr(-86,-138,38*(on>0?1:.35),12,4));if(on>0)glow(-68,-130,70,'#35e0c0',.7*on);else glow(-68,-130,60,'#ff4d4d',.7);
 S(P(p=>{p.moveTo(138,-262);p.bezierCurveTo(170,-282,206,-262,204,-228);p.bezierCurveTo(190,-212,160,-214,144,-226);p.closePath()}),o.col,{rim:1});g.fillStyle=on>0?'#fff3cf':'#4a4866';g.fill(ell(194,-236,9,16,-.2));
 S(limb([150,-262],[140,-284],[112,-290],8,7,8),'#1c1a33');
 g.fillStyle=on>0?'#ff5a4a':'#5a2433';g.fill(rr(-224,-148,16,22,5));if(on>0)glow(-218,-138,80,'#ff4433',.7);
 // rider
 const b=o.bob||0;at(-70,-196+b,1,0,()=>{
  S(limb([0,0],[128,-22],[120,108],36,28,18),o.pants||'#2b2f52');S(P(p=>{p.moveTo(98,100);p.lineTo(142,100);p.bezierCurveTo(150,110,178,112,178,124);p.lineTo(98,124);p.closePath()}),'#e8e2d6',{rim:.7});
  S(P(p=>{p.moveTo(-38,16);p.bezierCurveTo(-52,-60,-40,-150,-6,-182);p.bezierCurveTo(24,-196,58,-176,62,-150);p.bezierCurveTo(56,-90,44,-40,44,10);p.bezierCurveTo(20,30,-20,30,-38,16)}),o.shirt||'#e2703a',{rim:.9});
  at(34+(o.hx||0),-262,.92,o.tilt||0,()=>head({helmet:o.helmet||'#f2c14e',skin:o.skin,mood:o.mood,open:o.open,look:o.look}));
  const hd=[180,-96-b];const e=ik([18,-150],hd,92,92,1);S(limb([18,-150],e,[lerp(e[0],hd[0],.8),lerp(e[1],hd[1],.8)],25,21,15),o.shirt||'#e2703a',{rim:.9});hand(hd[0]-8,hd[1],15,-.1,o.skin||'#d99a63')})}
function sitter(o){ // seated facing right, origin hip
 S(limb([0,0],[92,-8],[98,96],30,25,17),o.pants);S(P(p=>{p.moveTo(80,88);p.lineTo(118,88);p.quadraticCurveTo(146,98,146,108);p.lineTo(80,108);p.closePath()}),'#3a2a2e',{rim:.5});
 S(P(p=>{p.moveTo(-34,14);p.bezierCurveTo(-46,-50,-40,-120,-10,-146);p.bezierCurveTo(18,-158,46,-144,50,-120);p.bezierCurveTo(46,-70,40,-30,40,8);p.bezierCurveTo(16,26,-18,26,-34,14)}),o.shirt,{rim:.9});
 at(18+(o.hx||0),-212+(o.hy||0),.8,o.tilt||0,()=>head(o));
 const hd=o.hand||[70,-20];const e=ik([10,-118],hd,74,74,1);S(limb([10,-118],e,[lerp(e[0],hd[0],.86),lerp(e[1],hd[1],.86)],21,18,13),o.shirt,{rim:.9});hand(hd[0]-4,hd[1],13,o.hr||0,o.skin||'#c98a55')}
function rick(o){const on=o.on;g.fillStyle='#00000066';g.fill(ell(0,8,330,18));
 if(on>0)beam(268,-150,640,on);
 S(rr(-276,-480,14,380,5),'#2f6f73');S(rr(-300,-330,30,240,8),'#1f8f86',{rim:.7});
 // rear seat + passenger
 S(rr(-268,-262,34,120,12),'#7a2f3d');S(rr(-268,-164,140,44,12),'#93394a');
 at(-196,-178,.9,0,()=>sitter({...o.pass}));
 S(rr(-52,-476,12,380,5),'#2f6f73');
 S(rr(-26,-250,30,96,12),'#7a2f3d');S(rr(-26,-168,130,40,12),'#93394a');
 // battery box
 S(rr(-24,-130,122,46,8),'#1c1a33',{rim:.4});g.fillStyle=on>0?'#35e0c0':'#ff4d4d';for(let i=0;i<5;i++)if(on>0||i<1)g.fill(rr(-14+i*21,-120,15,26,3));glow(36,-107,120,on>0?'#35e0c0':'#ff4d4d',.55);
 at(32,-180,.9,0,()=>sitter({...o.drv}));
 // floor & skirt
 S(P(p=>{p.moveTo(-304,-100);p.lineTo(196,-100);p.lineTo(206,-62);p.lineTo(-150,-62);p.bezierCurveTo(-160,-104,-250,-104,-262,-62);p.lineTo(-304,-62);p.closePath()}),'#25a093',{rim:.9});
 g.fillStyle='#ffd166';g.fillRect(-300,-90,494,7);
 // front
 S(limb([210,-56],[222,-130],[196,-226],10,9,9),'#8d93ad');tyre(-206,-46,46,o.rot);tyre(226,-46,46,o.rot);
 S(P(p=>{p.moveTo(176,-240);p.bezierCurveTo(230,-246,270,-200,282,-116);p.bezierCurveTo(262,-122,224,-126,194,-96);p.lineTo(180,-96);p.closePath()}),'#25a093',{rim:1});g.fillStyle=on>0?'#fff3cf':'#4a4866';g.fill(ell(264,-152,10,20,-.2));
 g.fillStyle='#a9d8ff26';g.fill(P(p=>{p.moveTo(178,-240);p.lineTo(140,-476);p.lineTo(176,-476);p.lineTo(214,-238);p.closePath()}));line([[214,-238],[178,-476]],9,'#2f6f73');
 line([[186,-236],[160,-262],[134,-262]],9,'#1c1a33');
 at(0,-80,1,0,()=>{S(P(p=>{p.moveTo(-314,-396);p.bezierCurveTo(-310,-432,-250,-440,-60,-440);p.bezierCurveTo(100,-440,190,-436,214,-394);p.lineTo(210,-382);p.lineTo(-312,-382);p.closePath()}),'#ffc145',{rim:1});
 g.fillStyle='#d9483b';for(let i=0;i<17;i++)g.fill(P(p=>{const x=-310+i*30.5;p.moveTo(x,-383);p.lineTo(x+30,-383);p.lineTo(x+15,-362);p.closePath()}));});
 g.fillStyle=on>0?'#ff5a4a':'#5a2433';g.fill(rr(-312,-140,12,28,4));if(on>0)glow(-306,-126,90,'#ff4433',.7)}
function car(col,o={}){g.fillStyle='#00000066';g.fill(ell(0,8,250,14));beam(218,-92,420,o.on??1);S(P(p=>{p.moveTo(-236,-46);p.bezierCurveTo(-250,-120,-200,-128,-160,-132);p.bezierCurveTo(-110,-200,-70,-212,10,-212);p.bezierCurveTo(80,-212,110,-170,136,-134);p.bezierCurveTo(200,-126,232,-112,234,-46);p.closePath()}),col,{rim:.9});g.fillStyle='#121530';g.fill(P(p=>{p.moveTo(-134,-136);p.bezierCurveTo(-100,-184,-70,-194,-20,-194);p.lineTo(-20,-136);p.closePath()}));g.fill(P(p=>{p.moveTo(-6,-194);p.bezierCurveTo(60,-196,86,-168,108,-136);p.lineTo(-6,-136);p.closePath()}));tyre(-140,-42,42,o.rot||0);tyre(142,-42,42,o.rot||0);g.fillStyle='#fff3cf';g.fill(ell(222,-92,8,14))}
// ---------- backgrounds (cached + blurred)
const cache={};function layer(k,w,h,blur,f){if(!cache[k]){const a=new OffscreenCanvas(w,h),b=new OffscreenCanvas(w,h);const o=g;g=a.getContext('2d');f(w,h);g=b.getContext('2d');g.filter=blur?`blur(${blur}px)`:'none';g.drawImage(a,0,0);g=o;cache[k]=b}return cache[k]}
const wrap=(im,x,y)=>{const w=im.width;let o=((x%w)+w)%w-w;for(;o<W+200;o+=w)if(o+w>-200)g.drawImage(im,o,y)};
function bld(seed,n,w,h,hmin,hmax,col,win,wa){for(let i=0;i<n;i++){const bw=w/n,x=i*bw,hh=lerp(hmin,hmax,rnd(seed+i));g.fillStyle=col;g.fillRect(x,h-hh,bw+1,hh);if(rnd(seed+i*3)>.6)g.fillRect(x+bw*.3,h-hh-40,bw*.25,42);for(let a=0;a<Math.floor(bw/34)-1;a++)for(let b=0;b<hh/50-1;b++)if(rnd(seed+i*31+a*7+b*13)<wa){g.fillStyle=win[Math.floor(rnd(a+b*5+i)*win.length)];g.fillRect(x+20+a*34,h-hh+24+b*50,16,24)}}}
function gate(){ // India Gate-like arch silhouette
 g.beginPath();g.moveTo(-190,260);g.lineTo(-190,-400);g.lineTo(-206,-400);g.lineTo(-206,-430);g.lineTo(-170,-430);g.lineTo(-170,-500);g.lineTo(-120,-500);g.lineTo(-120,-530);g.lineTo(120,-530);g.lineTo(120,-500);g.lineTo(170,-500);g.lineTo(170,-430);g.lineTo(206,-430);g.lineTo(206,-400);g.lineTo(190,-400);g.lineTo(190,260);g.lineTo(84,260);g.lineTo(84,-250);g.arc(0,-250,84,0,Math.PI,true);g.lineTo(-84,260);g.closePath();g.fill()}
function sky(a='#17163a',b='#3a3168',c='#7a4a62'){g.fillStyle=lg(0,0,0,H,a,b,c,c);g.fillRect(-200,-200,W+400,H+400)}
function moon(x,y,r=58){glow(x,y,r*5,'#8fa0ff',.35);g.fillStyle='#e9e6f5';g.fill(circ(x,y,r));g.fillStyle='#cfcbe6';g.fill(circ(x-18,y-8,11));g.fill(circ(x+20,y+16,8));g.fill(circ(x+8,y-26,6))}
function street(sx,o={}){sky();for(let i=0;i<40;i++){g.fillStyle='#ffffff'+(rnd(i)>.5?'66':'33');g.fillRect(rnd(i+9)*W,rnd(i+50)*620,3,3)}moon(o.mx??820,o.my??300);
 const y=o.y??1230;
 wrap(layer('far',2160,900,7,(w,h)=>bld(3,14,w,h,240,620,'#2c2756',['#ffcf7a','#8fa0ff'],.16)),-sx*.12,y-900);
 wrap(layer('near',2160,700,4,(w,h)=>bld(41,11,w,h,140,400,'#1f1b42',['#ffb85a','#ffe0a0'],.22)),-sx*.35,y-700);
 if(o.gate){g.fillStyle='#8a6a78';const gx=(o.gx??540)-sx*.2;at(gx,y-262,1.2,0,()=>{g.filter='blur(4px)';gate();g.filter='none'});glow(gx,y-420,460,'#ff9d4d',.4)}
 g.fillStyle=lg(0,y,0,H,'#2b2748','#151327');g.fillRect(-200,y-6,W+400,H);g.fillStyle='#3a355c';g.fillRect(-200,y-10,W+400,16);
 g.fillStyle='#ffe9b855';const d=((sx%240)+240)%240;for(let i=-1;i<7;i++)g.fillRect(i*240-d,y+214,130,9);
 for(let i=0;i<4;i++){const L=760,x=((i*L-sx)%(L*3)+L*3)%(L*3)-400;S(rr(x,y-560,13,560,5),'#14122a',{rim:.4});S(rr(x,y-564,120,11,5),'#14122a',{rim:.4});glow(x+110,y-540,240,'#ffb45e',.75);g.fillStyle='#fff0cc';g.fill(rr(x+86,y-554,46,9,4));g.save();g.globalCompositeOperation='screen';g.fillStyle=lg(0,y-540,0,y+60,'#ffb45e30','#ffb45e00');g.beginPath();g.moveTo(x+90,y-545);g.lineTo(x+130,y-545);g.lineTo(x+290,y+60);g.lineTo(x-60,y+60);g.fill();g.restore()}}
function room(a='#231f46',b='#3b3160',floor=1330){g.fillStyle=lg(0,0,0,floor,a,b);g.fillRect(-200,-200,W+400,H+400);g.fillStyle=lg(0,floor,0,H,'#1d1a36','#100e20');g.fillRect(-200,floor,W+400,H);g.fillStyle='#00000033';g.fillRect(-200,floor,W+400,10)}
// ---------- UI bits
function phone(x,y,s,rot,ui,o={}){at(x,y,s,rot,()=>{glow(0,0,620,o.gc||'#6fb7ff',o.ga??.45);S(rr(-200,-410,400,820,54),'#0f0e1f',{rim:1,rx:-5,ry:5});const sc=rr(-182,-392,364,784,40);g.save();g.clip(sc);g.fillStyle=lg(0,-392,0,392,'#f4f1ff','#dcd8f3');g.fillRect(-182,-392,364,784);ui();g.restore();g.fillStyle='#0f0e1f';g.fill(rr(-50,-380,100,24,12))})}
function bt(x,y,s,col){at(x,y,s,0,()=>line([[-20,-22],[20,20],[0,42],[0,-42],[20,-20],[-20,22]],8,col))}
function toggle(x,y,s,v){at(x,y,s,0,()=>{g.fillStyle=v>.5?'#22c79a':'#ff4d4d';g.fill(rr(-60,-32,120,64,32));g.fillStyle='#fff';g.fill(circ(lerp(-28,28,v),0,25))})}
function lock(x,y,s,open,col){at(x,y,s,0,()=>{at(0,-20,1,0,()=>{at(open>0?-46:0,-30*open,1,-.35*open,()=>{const ox=open>0?46:0;line([[-46+ox,30],[-46+ox,-30]],22,'#aab0cc');g.strokeStyle='#aab0cc';g.lineWidth=22;g.beginPath();g.arc(ox,-30,46,Math.PI,0);g.stroke();line([[46+ox,-30],[46+ox,open>0?-6:30]],22,'#aab0cc')})});S(rr(-80,0,160,130,24),col,{rim:1,rx:-5,ry:5});g.fillStyle='#17152a';g.fill(circ(0,56,16));g.fill(rr(-7,60,14,36,5))})}
function finger(x,y,s,rot,skin='#c98a55',sl='#3b3f66'){at(x,y,s,rot,()=>{S(limb([70,420],[60,300],[52,190],70,62,56),sl,{rim:.8});S(P(p=>{p.moveTo(-14,190);p.bezierCurveTo(-24,130,0,96,40,92);p.bezierCurveTo(90,88,118,110,118,150);p.bezierCurveTo(120,190,100,226,60,230);p.bezierCurveTo(20,232,-6,222,-14,190)}),skin,{rim:.8,rx:-5});S(limb([22,140],[10,70],[0,16],22,20,16),skin,{rim:.9,rx:-4});g.fillStyle='#f3c9a0';g.fill(ell(-1,10,9,11));for(let i=0;i<3;i++)line([[52+i*24,112],[56+i*22,150]],3,'#00000030')})}
function warn(x,y,s,a){if(a<=0)return;at(x,y,s*back(a),0,()=>{glow(0,0,200,'#ff4d4d',.6);S(P(p=>{p.moveTo(0,-74);p.quadraticCurveTo(12,-74,20,-60);p.lineTo(80,46);p.quadraticCurveTo(86,64,66,66);p.lineTo(-66,66);p.quadraticCurveTo(-86,64,-80,46);p.lineTo(-20,-60);p.quadraticCurveTo(-12,-74,0,-74)}),'#ffc145',{rim:1});txt('!',0,12,96,'#3a1420')})}
function pill(s,x,y,sz,bg,fg,a=1,o={}){if(a<=0)return;at(x,y,back(a),o.rot||0,()=>{g.font=`800 ${sz}px Baloo`;const w=g.measureText(s).width+sz*1.2;S(rr(-w/2,-sz*.78,w,sz*1.5,sz*.5),bg,{rim:.7,shade:.15});txt(s,0,sz*.08,sz,fg)})}
// ---------- cast
function stranger(T,o={}){ // front, hooded, lit by phone
 const br=Math.sin(T*2)*4;at(540,1010+br,1.55,0,()=>{
 S(P(p=>{p.moveTo(-300,900);p.bezierCurveTo(-300,250,-250,130,-110,90);p.lineTo(110,90);p.bezierCurveTo(250,130,300,250,300,900);p.closePath()}),'#2c2a52',{rim:.5,rc:'#6fb7ff',rx:5,ry:4});
 S(P(p=>{p.moveTo(0,-250);p.bezierCurveTo(120,-250,168,-150,160,-30);p.bezierCurveTo(156,60,120,120,60,150);p.lineTo(-60,150);p.bezierCurveTo(-120,120,-156,60,-160,-30);p.bezierCurveTo(-168,-150,-120,-250,0,-250)}),'#37346a',{rim:.8,rc:'#6fb7ff',rx:4,ry:-3});
 g.fillStyle='#0f0d22';g.fill(P(p=>{p.ellipse(0,-20,116,150,0,0,7)}));
 const f=P(p=>{p.moveTo(-84,-70);p.bezierCurveTo(-92,20,-60,96,0,112);p.bezierCurveTo(60,96,92,20,84,-70);p.bezierCurveTo(60,-120,-60,-120,-84,-70)});g.save();g.clip(f);g.fillStyle=lg(0,-120,0,112,'#1c1836','#6b5570','#d9a98c');g.fillRect(-120,-150,240,300);
 const b=1-blink(T+.6);for(const s of[-1,1]){g.fillStyle='#e9f4ff';g.fill(ell(s*36,-14,19,11*b+1));g.fillStyle='#1b1230';g.fill(ell(s*36,-7+4*b,8,8*b));g.fillStyle='#9fd4ff';g.fill(ell(s*36-2,-4,3,3*b));line([[s*16,-34+4],[s*56,-44]],8,'#1b1230')}
 line([[0,-8],[-9,26],[6,30]],4,'#8a5a5a');line([[-26,62],[4,70+(o.sm||0)*3],[36,54-(o.sm||0)*10]],6,'#5b2a35');g.restore();inner(f,0,-6,'#9fd4ff',.5);
 line([[-40,150],[-46,250]],6,'#cfcbe6');line([[40,150],[46,236]],6,'#cfcbe6');
 // arms + phone (back view)
 S(limb([-250,700],[-215,500],[-100,372],74,62,40),'#2c2a52',{rim:.6,rc:'#6fb7ff',rx:-3,ry:4});S(limb([250,700],[215,500],[100,372],74,62,40),'#2c2a52',{rim:.6,rc:'#6fb7ff',rx:3,ry:4});
 glow(0,250,360,'#6fb7ff',.65+.06*Math.sin(T*9));S(rr(-74,190,148,270,26),'#15142b',{rim:1,rc:'#9fd4ff',rx:0,ry:5});g.fillStyle='#2a2944';g.fill(rr(-54,210,46,46,12));g.fillStyle='#0b0a18';g.fill(circ(-31,233,14));
 for(const s of[-1,1]){at(s*84,356,[s,1],0,()=>{for(let i=0;i<4;i++)S(limb([26,-36+i*30],[4,-40+i*30],[-26,-34+i*30],15,14,12),'#c4906c',{rim:.6,rc:'#9fd4ff',ry:3})})}
 })}
