// 景色のゆがみ(変位マッピング): 強い一撃が当たった瞬間だけ, 当たった所から広がる輪で 画面を少しだけ曲げる。0.24秒で消える。使わない時は 計算しない
import * as THREE from 'three';import {ShaderPass} from '../lib/pp/ShaderPass.js';
const LIFE=.24,PV=new THREE.Vector3(),Q=new THREE.Vector3();
export function yugami(cam){
  const pass=new ShaderPass({uniforms:{tDiffuse:{value:null},c:{value:new THREE.Vector2(.5,.5)},as:{value:1},R:{value:0},w:{value:.05},a:{value:0}},
    vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse;uniform vec2 c;uniform float as,R,w,a;void main(){vec2 d=(u-c)*vec2(as,1.);float L=length(d),x=(L-R)/w;
 if(abs(x)>2.6||L<1e-4){gl_FragColor=texture2D(tDiffuse,u);return;}
 vec2 o=d/L*vec2(1./as,1.)*(x*exp(-x*x)*2.33*a);   // 輪の外は外へ, 内は内へ: レンズのように曲がる
 gl_FragColor=vec4(texture2D(tDiffuse,clamp(u-o*1.10,0.,1.)).r,texture2D(tDiffuse,clamp(u-o,0.,1.)).g,texture2D(tDiffuse,clamp(u-o*.90,0.,1.)).b,1.);}`});
  pass.enabled=false;let t=9,k=0,wait=0;
  return{pass,
    // p=当たった所, pw=強さ(0〜1)
    go(p,pw=1){if(wait>0||this.off)return;PV.copy(p);k=pw;t=0;wait=.45},
    step(dt){wait-=dt;if(t<LIFE)t+=dt},
    // 描く直前: 当たった所を画面の位置へ
    put(){const U=pass.uniforms,on=t<LIFE&&!this.off;pass.enabled=false;if(!this.wd&&!this.off){this.wd=1;U.a.value=0;pass.enabled=true;return}   // 最初の1枚で 先に準備(初めて当てた時に 引っかからないように)
      if(!on)return;Q.copy(PV).applyMatrix4(cam.matrixWorldInverse);const z=-Q.z;if(z<.5)return;Q.applyMatrix4(cam.projectionMatrix);if(Math.abs(Q.x)>1.3||Math.abs(Q.y)>1.3)return;
      const e=t/LIFE,s=.5/(z*Math.tan(cam.fov*Math.PI/360)),f=1-(1-e)**2.2;U.c.value.set(Q.x*.5+.5,Q.y*.5+.5);U.as.value=cam.aspect;U.R.value=(.7+2.9*f)*s*(.75+.25*k);const w=(.62+.55*f)*s;U.w.value=w;U.a.value=Math.min(.018,.27*w*k*(1-e)**1.2);   // ずらす量は 輪の幅の .43倍より小さく(こえると 絵が折り重なって ぐちゃっとなる)
      pass.enabled=true}}}
