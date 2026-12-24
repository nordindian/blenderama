let TM;const sc=id=>TM.scenes.find(s=>s.id==id);
const wt=(id,w,n=0)=>{const m=sc(id).words.filter(q=>q[0].toLowerCase().replace(/[^a-z0-9-]/g,'')==w);if(!m[n])throw Error('word '+id+' '+w);return m[n][1]};
const cam=(z,x,y,f)=>{g.save();g.translate(W/2,H/2);g.scale(z,z);g.translate(-W/2+x,-H/2+y);f();g.restore()};
const blink=T=>{const k=T%2.7;return k<.14?Math.sin(k/.14*Math.PI):0};
const skinA='#d99a63',skinB='#b97a4c',skinC='#e0a878';
// distance travelled with a stop at ts
const travel=(t,v,ts,d=.45)=>t<ts?v*t:v*ts+v*(d*(1-Math.pow(1-pr(t,ts,ts+d),2)))/2;
// ---------- captions
let CH;function chunks(){CH=[];for(const s of TM.scenes){let c=[];const push=()=>{if(c.length)CH.push(c);c=[]};s.words.forEach((w,i)=>{const L=c.map(q=>q[0]).join(' ').length+w[0].length;if(c.length&&(L>(W>H?30:17)||c.length>=(W>H?5:3)))push();c.push(w);if(/[.,?!]$/.test(w[0]))push()});push()}CH.forEach((c,i)=>{c.end=CH[i+1]?Math.min(CH[i+1][0][1],c[c.length-1][2]+.5):c[c.length-1][2]+.8;const ns=TM.scenes.find(q=>q.start>c[0][1]+.01);if(ns)c.end=Math.min(c.end,ns.start-.1)})}
function caps(T){const c=CH.find(c=>T>=c[0][1]-.02&&T<c.end-.02);if(!c)return;const wide=W>H,y=wide?1000:1475,p=back(pr(T,c[0][1]-.02,c[0][1]+.13));let sz=wide?66:96;g.font=`800 ${sz}px Baloo`;const ws=c.map(w=>w[0].replace(/\.\.\.$/,'…'));let sp=wide?17:24,tw=ws.reduce((a,w)=>a+g.measureText(w).width,0)+sp*(ws.length-1);const mx=wide?1500:860;if(tw>mx){sz*=mx/tw;sp*=mx/tw;tw=mx}
 at(W/2,y,.85+.15*p,0,()=>{g.font=`800 ${sz}px Baloo`;let x=-tw/2;ws.forEach((w,i)=>{const act=T>=c[i][1]-.02&&(i==c.length-1||T<c[i+1][1]-.02);const wd=g.measureText(w).width;txt(w,x,0,sz,act?'#ffd34d':'#fff4d6',{al:'left',st:'#120d1f',sw:wide?19:26});x+=wd+sp})})}
let noise,vig;function post(){if(!noise){noise=new OffscreenCanvas(256,256);const q=noise.getContext('2d'),d=q.createImageData(256,256);for(let i=0;i<65536;i++){const v=rnd(i)*255;d.data.set([v,v,v,13],i*4)}q.putImageData(d,0,0);vig=g.createRadialGradient(W/2,H*.45,Math.max(W,H)*.32,W/2,H*.47,Math.max(W,H)*.7);vig.addColorStop(0,'#06051400');vig.addColorStop(1,'#060514aa')}g.fillStyle=vig;g.fillRect(0,0,W,H);g.fillStyle=g.createPattern(noise,'repeat');g.fillRect(0,0,W,H)}
function render(T){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.filter='none';let s=TM.scenes[0];for(const q of TM.scenes)if(T>=q.start-.12)s=q;const u=T-s.start+.12,z=1+.07*(1-eo(pr(u,0,.28)));g.translate(W/2,H/2);g.scale(z,z);g.translate(-W/2,-H/2);SC[s.id](Math.max(T,s.start),Math.max(0,T-s.start));g.setTransform(1,0,0,1,0,0);post();caps(T)}

const ls=(id,i)=>sc(id).lines[i];
