// ゲージが砕けて減る: 元のローグアセント(stage/gauges.js)と同じ
// 減った所が その場で細い破片に砕けて飛ぶ → うすい赤が1秒残る → さっと縮む
const HOLD=1,SLIDE=.45,now=()=>window.__gt??performance.now()/1000,R=Math.random,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
export class Shatter{
  // geo(): {map(u,t)→[x,y](画面), nor(u)→[x,y](破片が飛ぶ向き), L:長さpx, H:太さpx, box}
  constructor(root,geo){this.geo=geo;this.c=document.createElement('canvas');this.c.className='gzc';root.append(this.c);this.x=this.c.getContext('2d');this.reset()}
  reset(v=1){this.v=v;this.old=null;this.S=[];if(this.live){this.x.setTransform(1,0,0,1,0,0);this.x.clearRect(0,0,this.c.width,this.c.height);this.c.style.display='none'}this.live=false}
  size(){const k=innerWidth+'x'+innerHeight+devicePixelRatio;if(this.k===k&&this.g)return;const g=this.geo();if(!(g.L>4))return;this.k=k;this.g=g;const d=this.d=Math.min(2,devicePixelRatio||1),[x,y,w,h]=g.box,s=this.c.style;this.c.width=w*d;this.c.height=h*d;s.left=x+'px';s.top=y+'px';s.width=w+'px';s.height=h+'px'}
  scatter(b,a){const g=this.g,w=Math.max(1,(a-b)*g.L),n=Math.min(38,Math.max(7,Math.ceil(w/3))),st=(a-b)/n,t=now();
    for(let i=0;i<n;i++){const u=b+st*i,e=st+.6/g.L,P=i%2?[[.16,0],[1,.12],[1,1],[0,1]]:[[0,0],[1,0],[.76,1],[0,.85]],q=P.map(p=>g.map(u+e*p[0],p[1])),c=[0,1].map(k=>(q[0][k]+q[1][k]+q[2][k]+q[3][k])/4);
      this.S.push({c,p:q.map(z=>[z[0]-c[0],z[1]-c[1]]),dx:(i/n-.5)*64+R()*50-25,dy:26+R()*64,sp:(R()*440-220)*Math.PI/180,n:g.nor(u),t:t+R()*.042,T:.36+R()*.165})}
    if(this.S.length>260)this.S.splice(0,this.S.length-260);if(!this.live){this.live=true;this.c.style.display='block'}}
  lose(from,to){const t=now(),o=this.old,k=o?cl((t-o.t-HOLD)/SLIDE):1;this.old={e:o?from+(o.e-from)*(1-k)**2:from,t};this.scatter(to,from)}
  // v: 今の値 0..1  layer: 残り本数(減ったら その本の残りを全部砕く)
  tick(v,layer=0){this.size();if(!this.g)return;const la=this.la??layer;this.la=layer;
    if(layer<la){if(this.v>.002)this.scatter(0,this.v);this.old=null;this.v=1}else if(layer>la){this.v=v;this.old=null}
    if(v>this.v){this.v=v;this.old=null}else if((this.v-v)*this.g.L>=2||v<=0&&this.v>0){this.lose(this.v,v);this.v=v}
    if(this.live)this.draw()}
  draw(){const n=now(),x=this.x,d=this.d,g=this.g,[bx,by]=g.box;x.setTransform(d,0,0,d,0,0);x.clearRect(0,0,g.box[2],g.box[3]);x.translate(-bx,-by);
    const o=this.old;if(o){const k=cl((n-o.t-HOLD)/SLIDE),e=this.v+(o.e-this.v)*(1-k)**2;if(k>=1||e<=this.v)this.old=null;else{const m=Math.max(1,Math.ceil((e-this.v)*g.L/9)),A=[],B=[];for(let i=0;i<=m;i++){const u=this.v+(e-this.v)*i/m;A.push(g.map(u,0));B.push(g.map(u,1))}
      const M=B.map((q,i)=>[(q[0]+A[i][0])/2,(q[1]+A[i][1])/2]),f=(P,Q,c)=>{x.fillStyle=c;x.beginPath();P.forEach((q,i)=>i?x.lineTo(...q):x.moveTo(...q));for(let i=Q.length-1;i>=0;i--)x.lineTo(...Q[i]);x.fill()};x.globalAlpha=.86;f(A,B,'#e98a90');f(A,M,'#ffbdb8')}}
    this.S=this.S.filter(s=>n-s.t<s.T);
    for(const s of this.S){const k=cl((n-s.t)/s.T),a=cl(k/.47),b=cl((k-.47)/.53),X=s.dx*(a+.6*b),Y=s.dy*a+((62-s.dy)*-1-s.dy)*b*(g.down?0:1)+(g.down?s.dy*b:0),r=s.sp*(a+b),z=1-.88*b,[nx,ny]=s.n,cx=s.c[0]+X*-ny+Y*nx,cy=s.c[1]+X*nx+Y*ny,C=Math.cos(r)*z,Q=Math.sin(r)*z;
      const P=s.p.map(([p,q])=>[cx+p*C-q*Q,cy+p*Q+q*C]),W=()=>{x.beginPath();P.forEach((q,i)=>i?x.lineTo(...q):x.moveTo(...q));x.closePath()};x.globalAlpha=1-b;
      W();x.lineJoin='round';x.strokeStyle='#ff3a2d44';x.lineWidth=7*z;x.stroke();x.strokeStyle='#ff9c3155';x.lineWidth=3*z;x.stroke();const G=x.createLinearGradient(...P[0],...P[2]);G.addColorStop(0,'#fff');G.addColorStop(.54,'#ff3538');G.addColorStop(1,'#170a2c');x.fillStyle=G;x.fill()}
    x.globalAlpha=1;if(!this.S.length&&!this.old){this.live=false;this.c.style.display='none'}}
}
const T28=Math.tan(28*Math.PI/180);
export const barGeo=(el,skew=T28)=>()=>{const r=el.getBoundingClientRect(),k=r.height*skew,w=r.width-k,p=110;return{down:1,nor:()=>[0,1],map:(u,t)=>[r.left+k*(1-t)+u*w,r.top+t*r.height],L:w,H:r.height,box:[r.left-p,Math.max(0,r.top-30),r.width+p*2,260]}};
export const arcGeo=(path,wide=15)=>()=>{const m=path.getScreenCTM();if(!m)return{L:0};const N=path.getTotalLength(),s=m.a,at=l=>{const q=path.getPointAtLength(l);return[q.x*m.a+m.e,q.y*m.d+m.f]},c=[120*m.a+m.e,120*m.d+m.f],b=path.ownerSVGElement.getBoundingClientRect(),p=110,un=u=>{const[x,y]=at(u*N),dx=x-c[0],dy=y-c[1],l=Math.hypot(dx,dy)||1;return[x,y,dx/l,dy/l]};
  return{nor:u=>un(u).slice(2),map:(u,t)=>{const[x,y,a,b]=un(cl(u)),o=(.5-t)*wide*s;return[x+a*o,y+b*o]},L:N*s,H:wide*s,c,box:[b.left-p,b.top-p,b.width+p*2,b.height+p*2]}};
