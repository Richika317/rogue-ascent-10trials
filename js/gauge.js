// ゲージが砕けて減る: 減った分が白く光る → 赤くなって ひびが入る → ガラスのように割れて飛びちる
const R=(a,b)=>a+(b-a)*Math.random(),HOLD=.34,now=()=>window.__gt??performance.now()/1000;
const mix=(a,b,k)=>{const h=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16)),p=h(a),q=h(b);return`rgb(${p.map((v,i)=>Math.round(v+(q[i]-v)*k)).join()})`};
export class Shatter{
  // geo(): {map(u,t)→[x,y](画面), L:長さpx, H:太さpx, box:[x,y,w,h]}  shake: ゆらす要素
  constructor(root,geo,shake,o={}){this.geo=geo;this.el=shake;this.o=o;this.c=document.createElement('canvas');this.c.className='gzc';root.append(this.c);this.x=this.c.getContext('2d');this.reset()}
  reset(v=1){this.v=v;this.P=[];this.S=[];this.clear()}
  clear(){if(this.live){this.c.width=this.c.width;this.c.style.display='none'}this.live=false}
  size(){const k=innerWidth+'x'+innerHeight+devicePixelRatio;if(this.k===k&&this.g)return;const g=this.geo();if(!(g.L>4))return;this.k=k;this.g=g;const d=this.d=Math.min(2,devicePixelRatio||1),[x,y,w,h]=g.box,s=this.c.style;this.c.width=w*d;this.c.height=h*d;s.left=x+'px';s.top=y+'px';s.width=w+'px';s.height=h+'px'}
  // a→b の間を ぎざぎざの三角に割る
  cut(a,b,col,pow){const g=this.g,H=g.H,n=Math.max(1,Math.min(26,Math.round((b-a)*g.L/(H*.62)))),C=[],t=now();
    for(let i=0;i<=n;i++){const e=i===0||i===n?.0:.34,w=(b-a)/n;C.push([[a+w*(i+R(-e,e)),0],[a+w*(i+R(-e,e)),R(.3,.7)],[a+w*(i+R(-e,e)),1]])}
    for(let i=0;i<n;i++){const[p,q,r]=C[i],[s,u,w]=C[i+1],flip=Math.random()<.5,A=flip?[[p,s,q],[s,u,q],[q,u,w],[q,w,r]]:[[p,s,u],[p,u,q],[q,u,r],[u,w,r]];for(const T of A)this.P.push({T:T.map(k=>g.map(k[0],k[1])),m:(T[0][1]+T[1][1]+T[2][1])/3,u:(T[0][0]+T[1][0]+T[2][0])/3,col,pow,t,h:HOLD+R(0,.05)})}
    if(this.P.length>420)this.P.splice(0,this.P.length-420).forEach(p=>this.fly(p));this.wake()}
  wake(){if(!this.live){this.live=true;this.c.style.display='block';this.last=now()}}
  fly(p){if(this.S.length>340)return;const[a,b,c]=p.T,cx=(a[0]+b[0]+c[0])/3,cy=(a[1]+b[1]+c[1])/3,f=this.o.out?this.o.out(cx,cy):[0,0],k=.7+p.pow;
    this.S.push({x:cx,y:cy,p:p.T.map(q=>[q[0]-cx,q[1]-cy]),vx:(R(-130,150)+f[0]*150)*k,vy:(R(-190,40)+f[1]*150)*k,a:0,w:R(-9,9),f:R(0,6),fw:R(7,17),t:0,T:R(.6,1.05),col:p.col,m:p.m,s:R(1,1.45)});
    if(Math.random()<.55)this.S.push({x:cx,y:cy,d:R(.7,2),vx:R(-190,210)*k+f[0]*110,vy:R(-230,60)*k+f[1]*110,t:0,T:R(.35,.8),col:'#fff'})}
  burst(){for(const p of this.P){p.h=0;p.pow=Math.max(p.pow,.7)}}
  shake(k){const e=this.el;if(e.animate)e.animate([{translate:'0 0'},{translate:`${5*k}px ${-3*k}px`},{translate:`${-5*k}px ${2*k}px`},{translate:`${3*k}px ${2*k}px`},{translate:'0 0'}],{duration:230})}
  // v: 今の値 0..1  col: ゲージの色  layer: 残り本数(減ったら その本ぶんを全部砕く)
  tick(v,col,layer=0){this.size();if(!this.g)return;const la=this.la??layer;this.la=layer;
    if(layer<la){if(this.v>.002)this.cut(0,this.v,this.col??col,1);this.burst();this.shake(1);this.o.onBreak?.();this.v=1}else if(layer>la)this.v=v;
    if(v>=this.v)this.v=v;else{const d=(this.v-v)*this.g.L;if(d>=3||v<=0){const pw=Math.min(1,(this.v-v)*3.2);this.cut(v,this.v,col,pw);if(d>this.g.L*.05)this.shake(.35+pw*.65);this.v=v}}
    this.col=col;if(this.live)this.draw()}
  draw(){const n=now(),dt=Math.min(.05,Math.max(0,n-this.last)),x=this.x,d=this.d,[bx,by]=this.g.box;this.last=n;x.setTransform(d,0,0,d,0,0);x.clearRect(0,0,this.g.box[2],this.g.box[3]);x.translate(-bx,-by);x.lineJoin='round';
    this.P=this.P.filter(p=>{if(n-p.t>=p.h){if(n-(this.sn??-9)>.3)this.o.onFly?.();this.sn=n;this.fly(p);return false}return true});
    for(const p of this.P){const e=n-p.t,k=e/HOLD;x.beginPath();p.T.forEach((q,i)=>i?x.lineTo(...q):x.moveTo(...q));x.closePath();x.fillStyle=e<.07?'#fff':mix(e<.13?'#ff8a7a':'#d01838','#6a0820',Math.min(1,k*.7+p.m*.35));x.fill();x.lineWidth=e<.07?.6:.5+k*1.1;x.strokeStyle=e<.07?'#fff':`rgba(255,235,235,${Math.min(1,.15+k*1.1)})`;x.stroke()}
    this.S=this.S.filter(s=>(s.t+=dt)<s.T);
    for(const s of this.S){const k=s.t/s.T;s.vy+=780*dt;s.vx*=1-dt*1.2;s.x+=s.vx*dt;s.y+=s.vy*dt;x.globalAlpha=k<.55?1:1-(k-.55)/.45;
      if(s.d){x.fillStyle='#fff';const r=s.d*(1-k*.6);x.fillRect(s.x-r/2,s.y-r*1.6,r,r*3.2);x.fillRect(s.x-r*1.6,s.y-r/2,r*3.2,r);continue}
      s.a+=s.w*dt;s.f+=s.fw*dt;const c=Math.cos(s.f),q=s.s*(1-k*.25),C=Math.cos(s.a),Q=Math.sin(s.a);x.beginPath();s.p.forEach(([px,py],i)=>{px*=q*(.25+.75*Math.abs(c));py*=q;const X=s.x+px*C-py*Q,Y=s.y+px*Q+py*C;i?x.lineTo(X,Y):x.moveTo(X,Y)});x.closePath();
      const gl=Math.max(0,1-Math.abs(c-.86)*7);x.fillStyle=gl>.1?mix(s.col,'#ffffff',.35+gl*.65):mix(s.col,c<0?'#200410':'#ffffff',c<0?.42:.28*(1-s.m)+.08);x.fill();x.lineWidth=.9;x.strokeStyle='rgba(255,255,255,.85)';x.stroke()}
    x.globalAlpha=1;if(!this.P.length&&!this.S.length)this.clear()}
}
const T28=Math.tan(28*Math.PI/180);
export const barGeo=(el,skew=T28)=>()=>{const r=el.getBoundingClientRect(),k=r.height*skew,w=r.width-k,p=70;return{map:(u,t)=>[r.left+k*(1-t)+u*w,r.top+t*r.height],L:w,H:r.height,box:[r.left-p,Math.max(0,r.top-60),r.width+p*2,300]}};
export const arcGeo=(path,wide=15)=>()=>{const m=path.getScreenCTM();if(!m)return{L:0};const N=path.getTotalLength(),s=m.a,at=l=>{const q=path.getPointAtLength(l);return[q.x*m.a+m.e,q.y*m.d+m.f]},c=[120*m.a+m.e,120*m.d+m.f],b=path.ownerSVGElement.getBoundingClientRect(),p=90;
  return{map:(u,t)=>{const[x,y]=at(u*N),dx=x-c[0],dy=y-c[1],l=Math.hypot(dx,dy)||1,o=(.5-t)*wide*s;return[x+dx/l*o,y+dy/l*o]},L:N*s,H:wide*s,c,box:[b.left-p,b.top-p,b.width+p*2,b.height+p*2]}};
