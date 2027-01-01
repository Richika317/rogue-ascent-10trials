import * as THREE from 'three';
// ポーズ駆動アニメーション（関節角は度。目標ポーズへ減衰追従させる）
const D=Math.PI/180;
export const mir=p=>{const o={};for(const k in p){let n=k.replace(/([RL])$/,m=>m==='R'?'L':'R');const v=p[k];o[n]=v&&v.n?{...v,n:v.n+'m'}:Array.isArray(v)?[v[0],-(v[1]||0),-(v[2]||0)]:v}return o};
export const BIPED={
 idle:{chest:[4,0,0],armR:[8,0,-14],foreR:[-28,0,0],handR:[22,0,0],armL:[4,0,14],foreL:[-32,0,0],legR:[-6,0,-4],shinR:[10,0,0],legL:[6,0,4],shinL:[8,0,0],arm2R:[-30,0,-70],fore2R:[-50,0,0],arm2L:[-30,0,70],fore2L:[-50,0,0],arm3R:[10,0,-45],fore3R:[-60,0,0],arm3L:[10,0,45],fore3L:[-60,0,0]},
 run:{chest:[20,0,0],head:[-10,0,0],armR:[45,0,-22],foreR:[-20,0,0],handR:[60,0,0],armL:[-20,0,16],foreL:[-70,0,0]},
 jump:{chest:[8,0,0],armR:[30,0,-55],foreR:[-30,0,0],handR:[50,0,0],armL:[10,0,60],foreL:[-30,0,0],legR:[-50,0,0],shinR:[75,0,0],legL:[10,0,0],shinL:[40,0,0]},
 glide:{chest:[42,0,0],hips:[20,0,0],armR:[40,0,-75],armL:[40,0,75],handR:[70,0,0],legR:[25,0,0],shinR:[25,0,0],legL:[38,0,0],shinL:[12,0,0]},
 guard:{hips:[0,-22,0],chest:[8,0,0],armR:[-85,0,38],foreR:[-62,0,0],handR:[-25,0,55],armL:[-75,0,-15],foreL:[-70,0,0],legR:[-22,0,-8],shinR:[36,0,0],legL:[20,0,8],shinL:[22,0,0],Y:-.05},
 dodge:{hips:[30,0,0],chest:[38,0,0],armR:[50,0,-40],armL:[40,0,40],handR:[70,0,0],legR:[-70,0,0],shinR:[95,0,0],legL:[-30,0,0],shinL:[80,0,0],Y:-.22},
 cast:{chest:[-10,0,0],head:[-14,0,0],armR:[-165,0,-12],foreR:[-8,0,0],handR:[20,0,0],armL:[-20,0,40],foreL:[-50,0,0],legR:[-8,0,-5],legL:[10,0,5],arm2R:[-120,0,-60],arm2L:[-120,0,60],arm3R:[-60,0,-60],arm3L:[-60,0,60]},
 hurt:{chest:[-28,0,0],head:[-20,0,0],armR:[-30,0,-60],armL:[-30,0,60],foreR:[-40,0,0],foreL:[-40,0,0],legR:[-20,0,0],shinR:[30,0,0],legL:[15,0,0]},
 down:{hips:[-80,0,0],armR:[-20,0,-70],armL:[-20,0,70],legR:[-8,0,-8],legL:[0,0,8],Y:-.68},
 w1:{hips:[0,-38,0],chest:[4,-22,0],head:[0,40,0],armR:[-95,0,-85],foreR:[-45,0,0],handR:[45,0,0],armL:[-40,0,20],foreL:[-50,0,0],legR:[22,0,0],shinR:[16,0,0],legL:[-28,0,0],shinL:[28,0,0]},
 s1:{hips:[0,42,0],chest:[18,24,0],head:[0,-40,0],armR:[-62,0,58],foreR:[-6,0,0],handR:[82,0,0],armL:[40,0,40],foreL:[-30,0,0],legR:[-38,0,0],shinR:[36,0,0],legL:[34,0,0],shinL:[14,0,0]},
 s2:{hips:[0,-46,0],chest:[10,-28,0],head:[0,46,0],armR:[-98,0,-86],foreR:[-4,0,0],handR:[84,0,0],armL:[-60,0,20],foreL:[-40,0,0],legR:[28,0,0],shinR:[14,0,0],legL:[-38,0,0],shinL:[34,0,0]},
 w3:{chest:[-22,0,0],armR:[-198,0,-8],foreR:[-28,0,0],handR:[10,0,0],armL:[-190,0,14],foreL:[-30,0,0],legR:[-42,0,0],shinR:[66,0,0],legL:[10,0,0],Y:.08,arm2R:[-170,0,-40],arm2L:[-170,0,40],arm3R:[-150,0,-60],arm3L:[-150,0,60]},
 s3:{hips:[14,0,0],chest:[46,0,0],head:[-34,0,0],armR:[-46,0,6],foreR:[-4,0,0],handR:[72,0,0],armL:[-46,0,-8],foreL:[-8,0,0],legR:[-52,0,0],shinR:[62,0,0],legL:[34,0,0],shinL:[34,0,0],Y:-.16,arm2R:[-50,0,-20],arm2L:[-50,0,20],arm3R:[-20,0,-30],arm3L:[-20,0,30]},
 wT:{hips:[0,-58,0],chest:[0,-14,0],head:[0,66,0],armR:[34,0,-26],foreR:[-104,0,0],handR:[150,0,0],armL:[-88,0,48],foreL:[-6,0,0],legR:[26,0,0],shinR:[30,0,0],legL:[-34,0,0],shinL:[42,0,0],Y:-.08},
 sT:{hips:[6,34,0],chest:[18,18,0],head:[0,-46,0],armR:[-88,0,34],foreR:[0,0,0],handR:[88,0,0],armL:[46,0,34],foreL:[-20,0,0],legR:[-52,0,0],shinR:[50,0,0],legL:[44,0,0],shinL:[8,0,0],Y:-.12},
 spinW:{hips:[0,-60,0],chest:[0,-26,0],armR:[-90,0,-96],handR:[84,0,0],armL:[-90,0,96],legR:[10,0,-10],legL:[-12,0,10],shinR:[20,0,0],shinL:[20,0,0],Y:-.08},
 spin:{chest:[8,0,0],armR:[-90,0,-86],foreR:[0,0,0],handR:[86,0,0],handL:[86,0,0],armL:[-90,0,86],legR:[-10,0,-14],legL:[10,0,14],shinR:[30,0,0],shinL:[26,0,0]},
 both:{chest:[-16,0,0],armR:[-96,0,-88],armL:[-96,0,88],foreR:[-20,0,0],foreL:[-20,0,0],handR:[60,0,0],handL:[60,0,0],legR:[-6,0,-10],legL:[-6,0,10],arm2R:[-110,0,-70],arm2L:[-110,0,70],arm3R:[-80,0,-80],arm3L:[-80,0,80]},
 cross:{chest:[26,0,0],head:[-20,0,0],armR:[-78,0,52],armL:[-78,0,-52],foreR:[-8,0,0],foreL:[-8,0,0],handR:[84,0,0],handL:[84,0,0],legR:[-30,0,0],shinR:[34,0,0],legL:[22,0,0],shinL:[20,0,0],arm2R:[-60,0,10],arm2L:[-60,0,-10],arm3R:[-40,0,10],arm3L:[-40,0,-10],Y:-.08},
 roar:{chest:[-24,0,0],head:[-26,0,0],armR:[-28,0,-68],armL:[-28,0,68],foreR:[-56,0,0],foreL:[-56,0,0],legR:[-14,0,-14],legL:[-14,0,14],shinR:[26,0,0],shinL:[26,0,0],arm2R:[-60,0,-90],arm2L:[-60,0,90],arm3R:[0,0,-80],arm3L:[0,0,80]},
 dash:{hips:[28,0,0],chest:[30,0,0],head:[-40,0,0],armR:[62,0,-30],foreR:[-4,0,0],handR:[84,0,0],armL:[62,0,30],handL:[84,0,0],legR:[-44,0,0],shinR:[60,0,0],legL:[46,0,0],shinL:[26,0,0]},
 broken:{chest:[52,0,0],head:[34,0,0],armR:[-46,0,-10],armL:[-46,0,10],foreR:[-6,0,0],foreL:[-6,0,0],handR:[40,0,0],legR:[-84,0,-8],shinR:[118,0,0],legL:[-8,0,8],shinL:[86,0,0],Y:-.36,arm2R:[-20,0,-20],arm2L:[-20,0,20],arm3R:[-10,0,-14],arm3L:[-10,0,14]},
 cling:{chest:[-10,0,0],armR:[-170,0,0],armL:[-150,0,20],legR:[-60,0,0],shinR:[80,0,0],legL:[-30,0,0],shinL:[70,0,0]},
};
Object.assign(BIPED,{
 // 大技: 地面をなぎ払う・跳んで避ける技のかまえ / 場ぜんぶを打つ技のかまえ
 lowW:{hips:[10,-52,0],chest:[30,-22,0],head:[-22,50,0],armR:[-20,0,-78],foreR:[-20,0,0],handR:[70,0,0],armL:[-60,0,30],foreL:[-40,0,0],legR:[-46,0,-10],shinR:[88,0,0],legL:[-20,0,14],shinL:[72,0,0],Y:-.3},
 lowS:{hips:[12,60,0],chest:[34,28,0],head:[-26,-50,0],armR:[-48,0,50],foreR:[-4,0,0],handR:[74,0,0],armL:[40,0,60],foreL:[-20,0,0],legR:[-60,0,-14],shinR:[70,0,0],legL:[34,0,24],shinL:[30,0,0],Y:-.3},
 judge:{chest:[-20,0,0],head:[-22,0,0],armR:[-172,0,-22],foreR:[-6,0,0],handR:[6,0,0],armL:[-172,0,22],foreL:[-6,0,0],legR:[-4,0,-6],legL:[4,0,6],Y:.05,arm2R:[-150,0,-50],arm2L:[-150,0,50],arm3R:[-100,0,-70],arm3L:[-100,0,70]},
 judgeS:{hips:[8,0,0],chest:[30,0,0],head:[-16,0,0],armR:[-40,0,-52],foreR:[-4,0,0],handR:[70,0,0],armL:[-40,0,52],foreL:[-4,0,0],legR:[-34,0,-10],shinR:[44,0,0],legL:[10,0,10],shinL:[34,0,0],Y:-.12,arm2R:[-30,0,-60],arm2L:[-30,0,60],arm3R:[0,0,-60],arm3L:[0,0,60]},
});
// 振ったあと、勢いで流れてから戻る
const fol=(p,k=1.22)=>{const o={};for(const n in p){const v=p[n];o[n]=Array.isArray(v)?[v[0]*(n.startsWith('leg')||n.startsWith('shin')?1:.94),(v[1]||0)*k,(v[2]||0)*k]:v}return o};
for(const k of ['s1','s2','sT','cross','lowS']){BIPED[k+'f']=fol(BIPED[k]);BIPED[k].N={n:k+'f',t:.1,r:9}}
for(const k of ['w1','s1','s2','wT','sT','s1f','s2f','sTf'])BIPED[k+'m']=mir(BIPED[k]);
// 岩の巨体: 腕は太く長いので小さめに振り、脚は短く重く。拳のわざは専用
export const GOLEM={stub:.5};for(const n in BIPED){const o={};for(const j in BIPED[n]){const v=BIPED[n][j];if(!Array.isArray(v)){o[j]=j==='Y'?v*.5:v;continue}const a=j.startsWith('arm'),f=j.startsWith('fore'),h=j.startsWith('hand'),l=/^(leg|shin)/.test(j);if(/[23][RL]$/.test(j))continue;const k=h?.12:l?.5:f?.55:a?.86:.8;o[j]=[v[0]*k,(v[1]||0)*k,(v[2]||0)*(a?.5:l?.4:k)]}GOLEM[n]=o}
Object.assign(GOLEM,{idle:{chest:[3,0,0],armR:[-4,0,-1],foreR:[-5,0,0],armL:[-4,0,1],foreL:[-5,0,0]},
 knuW:{hips:[-4,-30,0],chest:[-12,-26,0],head:[6,44,0],armR:[62,0,-26],foreR:[-58,0,0],armL:[-52,0,10],foreL:[-30,0,0],legR:[12,0,-4],shinR:[8,0,0],legL:[-16,0,4],shinL:[14,0,0]},
 knuS:{hips:[10,30,0],chest:[28,26,0],head:[-24,-44,0],armR:[-88,0,14],foreR:[6,0,0],armL:[30,0,12],foreL:[-14,0,0],legR:[-20,0,-4],shinR:[18,0,0],legL:[16,0,4],shinL:[6,0,0],Y:-.1}});
// オークキング: 構えは原画のまま。大斧は立てて持っているので、腕を前へ倒すと刃が前へ振り下ろされる
export const ORC={stub:.6};for(const n in BIPED){const o={};for(const j in BIPED[n]){const v=BIPED[n][j];if(!Array.isArray(v)){o[j]=j==='Y'?v*.5:v;continue}if(/[23][RL]$/.test(j))continue;const k=/^(leg|shin)/.test(j)?.55:/^(arm|fore)/.test(j)?.4:/^hand/.test(j)?0:.85;o[j]=[v[0]*k,(v[1]||0)*k,(v[2]||0)*k*.7]}ORC[n]=o}
Object.assign(ORC,{idle:{chest:[2,0,0],armR:[-3,0,0],armL:[-3,0,0]},run:{chest:[16,0,0],head:[-8,0,0],armR:[14,0,-10],foreR:[-24,0,0],armL:[20,0,8]},
 w1:{hips:[-2,-34,0],chest:[-6,-30,0],head:[4,50,0],armR:[-46,0,-34],foreR:[-26,0,0],handR:[-14,0,0],armL:[-10,0,10],legR:[12,0,-3],shinR:[10,0,0],legL:[-16,0,3],shinL:[16,0,0]},
 s1:{hips:[8,34,0],chest:[22,32,0],head:[-14,-46,0],armR:[8,0,30],foreR:[34,0,0],handR:[28,0,0],armL:[44,0,24],legR:[-22,0,-3],shinR:[22,0,0],legL:[18,0,3],shinL:[8,0,0]},
 w1m:{hips:[4,40,0],chest:[12,38,0],head:[-6,-60,0],armR:[2,0,46],foreR:[10,0,0],handR:[-10,0,30],armL:[34,0,20],legR:[-16,0,0],shinR:[20,0,0],legL:[12,0,0],shinL:[14,0,0]},
 s1m:{hips:[2,-38,0],chest:[8,-34,0],head:[-2,56,0],armR:[-10,0,-46],foreR:[30,0,0],handR:[40,0,-10],armL:[-14,0,16],legR:[16,0,0],shinR:[8,0,0],legL:[-20,0,0],shinL:[22,0,0]},
 w3:{hips:[-6,0,0],chest:[-20,-8,0],head:[4,6,0],armR:[-92,0,-6],foreR:[-22,0,0],handR:[-20,0,0],armL:[-74,0,-6],foreL:[-14,0,0],legR:[-20,0,0],shinR:[34,0,0],legL:[10,0,0],shinL:[8,0,0],Y:.04},
 s3:{hips:[14,6,0],chest:[40,10,0],head:[-34,-10,0],armR:[4,0,18],foreR:[24,0,0],handR:[36,0,0],armL:[16,0,6],foreL:[10,0,0],legR:[-30,0,0],shinR:[36,0,0],legL:[22,0,0],shinL:[16,0,0],Y:-.14},
 spinW:{hips:[0,-54,0],chest:[4,-28,0],head:[0,60,0],armR:[-14,0,-50],foreR:[20,0,0],handR:[50,0,0],armL:[-10,0,20],Y:-.08},
 spin:{chest:[14,0,0],armR:[0,0,-62],foreR:[26,0,0],handR:[62,0,0],armL:[-20,0,40],legR:[-10,0,-6],legL:[10,0,6]},
 roarW:{hips:[10,0,0],chest:[30,0,0],head:[26,0,0],armR:[10,0,10],foreR:[-10,0,0],armL:[-20,0,-24],foreL:[-20,0,0],legR:[-20,0,0],shinR:[36,0,0],legL:[-10,0,0],shinL:[30,0,0],Y:-.12},
 roar:{hips:[-6,0,0],chest:[-22,0,0],head:[-20,-6,0],armR:[-16,0,-42],foreR:[-16,0,0],armL:[-10,0,44],foreL:[-20,0,0],legR:[-6,0,-4],shinR:[8,0,0],legL:[-4,0,4],shinL:[8,0,0]},
 dash:{hips:[18,0,0],chest:[26,0,0],head:[-34,0,0],armR:[30,0,-20],foreR:[-20,0,0],armL:[-30,0,-10],foreL:[-40,0,0],legR:[-30,0,0],shinR:[36,0,0],legL:[28,0,0],shinL:[16,0,0]},
 wT:{hips:[6,-20,0],chest:[16,-14,0],head:[-14,30,0],armR:[24,0,-20],foreR:[-26,0,0],armL:[-30,0,-10],foreL:[-30,0,0],legR:[14,0,0],shinR:[24,0,0],legL:[-20,0,0],shinL:[30,0,0],Y:-.08},
 broken:{hips:[10,0,0],chest:[42,0,0],head:[30,0,0],armR:[20,0,14],foreR:[16,0,0],handR:[20,0,0],armL:[30,0,-6],foreL:[20,0,0],legR:[-40,0,-3],shinR:[64,0,0],legL:[-6,0,3],shinL:[46,0,0],Y:-.24}});
export const BEAST={
 idle:{neck:[0,0,0],head:[8,0,0],tail1:[18,0,0],tail2:[8,0,0],tail3:[-6,0,0],wingR:[0,10,28],wingL:[0,-10,-28],wing2R:[0,0,-50],wing2L:[0,0,50]},
 crouch:{hips:[8,0,0],neck:[26,0,0],head:[-24,0,0],legFR:[-30,0,0],shinFR:[62,0,0],legFL:[-30,0,0],shinFL:[62,0,0],legBR:[26,0,0],shinBR:[-46,0,0],legBL:[26,0,0],shinBL:[-46,0,0],Y:-.14,tail1:[36,0,0]},
 dash:{hips:[-4,0,0],neck:[30,0,0],head:[-18,0,0],legFR:[-70,0,0],shinFR:[10,0,0],legFL:[-58,0,0],shinFL:[10,0,0],legBR:[64,0,0],shinBR:[8,0,0],legBL:[54,0,0],shinBL:[8,0,0],tail1:[-12,0,0],wingR:[0,40,20],wingL:[0,-40,-20]},
 rear:{hips:[-46,0,0],chest:[-10,0,0],neck:[36,0,0],head:[14,0,0],legFR:[-40,0,-14],shinFR:[66,0,0],legFL:[-64,0,14],shinFL:[60,0,0],legBR:[34,0,0],shinBR:[16,0,0],legBL:[34,0,0],shinBL:[16,0,0],Y:.14,jaw:[26,0,0],wingR:[0,-10,-26],wingL:[0,10,26]},
 stomp:{hips:[10,0,0],chest:[8,0,0],neck:[30,0,0],head:[-10,0,0],legFR:[-14,0,-8],legFL:[-14,0,8],shinFR:[10,0,0],shinFL:[10,0,0],jaw:[22,0,0],Y:-.1,wingR:[0,0,44],wingL:[0,0,-44]},
 clawW:{hips:[-14,24,0],chest:[-8,20,0],neck:[0,-24,0],legFR:[-110,0,-30],shinFR:[50,0,0],jaw:[20,0,0],Y:.04},
 clawS:{hips:[6,-28,0],chest:[6,-24,0],neck:[10,30,0],legFR:[-60,0,44],shinFR:[4,0,0],jaw:[26,0,0]},
 clawWm:{hips:[-14,-24,0],chest:[-8,-20,0],neck:[0,24,0],legFL:[-110,0,30],shinFL:[50,0,0],jaw:[20,0,0],Y:.04},
 clawSm:{hips:[6,28,0],chest:[6,24,0],neck:[10,-30,0],legFL:[-60,0,-44],shinFL:[4,0,0],jaw:[26,0,0]},
 roar:{hips:[-10,0,0],neck:[-34,0,0],head:[-12,0,0],jaw:[36,0,0],tail1:[-20,0,0],tail2:[-14,0,0],wingR:[0,-14,-24],wingL:[0,14,24],wing2R:[0,0,20],wing2L:[0,0,-20]},
 breath:{hips:[-6,0,0],neck:[12,0,0],head:[4,0,0],jaw:[42,0,0],legFR:[-16,0,-12],legFL:[-16,0,12],wingR:[0,-10,-16],wingL:[0,10,16],wing2R:[0,0,10],wing2L:[0,0,-10]},
 tailW:{hips:[4,-40,0],tail1:[0,-40,0],tail2:[0,-30,0],tail3:[0,-30,0],neck:[0,40,0]},
 fly:{hips:[-6,0,0],neck:[20,0,0],legFR:[30,0,0],shinFR:[40,0,0],legFL:[30,0,0],shinFL:[40,0,0],legBR:[50,0,0],legBL:[50,0,0],wingR:[0,0,-20],wingL:[0,0,20],wing2R:[0,0,20],wing2L:[0,0,-20]},
 broken:{hips:[4,0,8],neck:[46,0,0],head:[26,0,10],jaw:[16,0,0],legFR:[-74,0,-14],shinFR:[96,0,0],legFL:[-74,0,14],shinFL:[96,0,0],legBR:[-64,0,-14],shinBR:[96,0,0],legBL:[-64,0,14],shinBL:[96,0,0],Y:-.3,tail1:[30,0,0],wingR:[0,30,50],wingL:[0,-30,-50]},
};
BEAST.hurt=BEAST.crouch;BEAST.cast=BEAST.roar;
export const BIRD={
 idle:{head:[6,0,0],armR:[0,0,10],armL:[0,0,-10],foreR:[0,0,-14],foreL:[0,0,14],legR:[40,0,0],legL:[40,0,0],shinR:[30,0,0],shinL:[30,0,0]},
 w1:{hips:[-34,-24,0],neck:[20,0,0],armR:[0,0,-66],armL:[0,0,66],foreR:[0,0,-20],foreL:[0,0,20],legR:[-20,0,0],legL:[-20,0,0]},
 s1:{hips:[26,34,0],neck:[-10,0,0],armR:[0,60,44],armL:[0,-60,-44],foreR:[0,30,20],foreL:[0,-30,-20],legR:[-50,0,0],legL:[-50,0,0]},
 dash:{hips:[30,0,0],neck:[34,0,0],head:[14,0,0],armR:[0,-42,14],armL:[0,42,-14],foreR:[0,-26,0],foreL:[0,26,0],legR:[70,0,0],legL:[70,0,0]},
 crouch:{hips:[-20,0,0],neck:[10,0,0],armR:[0,-10,-50],armL:[0,10,50],legR:[-30,0,0],legL:[-30,0,0]},
 roar:{hips:[-36,0,0],neck:[-6,0,0],jaw:[36,0,0],armR:[0,0,-36],armL:[0,0,36],foreR:[0,0,-26],foreL:[0,0,26]},
 broken:{hips:[18,0,26],neck:[60,0,0],head:[30,0,0],armR:[0,-20,60],armL:[0,20,-20],foreR:[0,0,20],foreL:[0,0,-60],Y:-.42},
};
Object.assign(BIRD,{w1m:mir(BIRD.w1),s1m:mir(BIRD.s1),s2:mir(BIRD.s1),w3:BIRD.crouch,s3:BIRD.s1,lowW:BIRD.crouch,lowS:BIRD.s1,judge:BIRD.w1,judgeS:BIRD.roar,both:BIRD.roar,cross:BIRD.s1,cast:BIRD.roar,spinW:BIRD.w1,spin:BIRD.s1,wT:BIRD.crouch,sT:BIRD.dash,hurt:BIRD.w1});
Object.assign(BEAST,{w1:BEAST.clawW,s1:BEAST.clawS,w1m:BEAST.clawWm,s1m:BEAST.clawSm,s2:BEAST.clawSm,w3:BEAST.rear,s3:BEAST.stomp,lowW:BEAST.tailW,lowS:BEAST.stomp,judge:BEAST.rear,judgeS:BEAST.roar,both:BEAST.roar,cross:BEAST.stomp,spinW:BEAST.tailW,spin:BEAST.stomp,wT:BEAST.crouch,sT:BEAST.dash});

// 指: [曲げ 0=伸ばす 1=にぎる, 開き(度), 親指の曲げ, 人さし指だけの曲げ(省くと曲げと同じ)]
export const GRIP={relax:[.34,2,.25],soft:[.5,1,.4],open:[.03,9,-.25],claw:[.42,13,.1],fist:[1.12,0,1],hold:[1,0,1],loose:[.6,3,.3],point:[1.05,1,.9,.04],push:[-.06,5,-.1],pray:[.12,0,.1]};
const LEFT=[[/^(k[24]|tame|im[UC])/,'hold'],[/^ct/,'loose'],[/^guardX/,'fist'],[/^guard/,'push'],[/^(shield|bash|raiseS|rush0?|run)/,'fist'],[/^(w3|s3)/,'fist'],[/^(hurt|down)/,'claw'],[/^(cast|raise2?|throwd|circ|parry)/,'open'],[/^(jump|fall|dodge|land|stop)/,'loose'],[/^heal/,'pray'],[/^win/,'fist'],[/^a\d/,'soft']];
const LEFTE=[[/^(e\d|raise2?$|throwd|run|jump|fall|land|stop|glide|adash)/,'hold'],[/^guardX/,'fist'],[/^guard/,'push'],[/^shield/,'push'],[/^(a\ds|cast|raise2?|throwd|circ|parry|s3|w3)/,'open'],[/^a\df/,'loose'],[/^a\dw/,'soft'],[/^(hurt|down)/,'claw'],[/^run/,'loose'],[/^(jump|fall|dodge|land|stop|twirl)/,'loose'],[/^heal/,'pray'],[/^win/,'hold']];
const X=(a,b)=>new THREE.Vector3().crossVectors(a,b).normalize();
function hands(r,k){if(!k.nodes.fgR11)return null;const H={},P=n=>k.nodes[n].getWorldPosition(new THREE.Vector3());
  for(const S of 'RL'){const w=P('palm'+S),b=[1,2,3,4].map(i=>P('fg'+S+i+1)),m=b[1].clone().add(b[2]).multiplyScalar(.5),d=m.clone().sub(w).normalize(),ts=b[0].clone().sub(b[3]);ts.addScaledVector(d,-ts.dot(d)).normalize();
    const pn=X(ts,d).multiplyScalar(S==='R'?1:-1),t0=P('fg'+S+'01'),t=P('fg'+S+'02').sub(t0).normalize();let tw=0;
    if(S==='R'){ // 柄が指のつけ根を横切るように、手のひらを前腕の軸まわりにひねり、柄を手の中へ寄せる
      const f=new THREE.Vector3(0,0,1);f.addScaledVector(d,-f.dot(d)).normalize();tw=Math.atan2(X(ts,f).dot(d)*Math.sqrt(Math.max(0,1-ts.dot(f)**2)),ts.dot(f));
      const g=m.clone().sub(w).addScaledVector(d,.001).addScaledVector(pn,.0166).applyAxisAngle(d,tw).add(w),hq=k.nodes.handR.getWorldQuaternion(new THREE.Quaternion()).invert(),bn=k.nodes.weaponR.parent;bn.position.copy(g.sub(P('handR')).applyQuaternion(hq));}
    H[S]={tw,d,pn,curl:X(d,pn),th:X(t,pn.clone().multiplyScalar(.75).addScaledVector(ts,-.65)),c:[0,1,2,3,4].map(()=>[.3,0])};}
  return H}
const _a=new THREE.Quaternion(),_b=new THREE.Quaternion();
const CURL=[0,72,92,52],HOLD=[0,43,71,58];   // 柄の太さに合わせた握り
function fingers(r,dt){const T=r.t,staff=r.k.grip==='staff',n=r.name;
  for(const S of 'RL'){const h=r.hand[S];let g;if(S==='R')g=r.twt||Math.sin(r.fl||0)**2>.06||Math.abs((r.gt||0)-(r.gs||0))>.08?GRIP.loose:GRIP.hold;else{g=GRIP.relax;for(const [re,v] of (staff?LEFTE:LEFT))if(re.test(n)){g=GRIP[v];break}}
    const Q=r.k.q['palm'+S];r.n['palm'+S].quaternion.copy(Q.p).multiply(_a.setFromAxisAngle(h.d,h.tw)).multiply(Q.q);
    for(let i=0;i<5;i++){const c=h.c[i],still=g===GRIP.hold?.018:.055;
      let t=i===0?g[2]:i===1&&g[3]!==undefined?g[3]:g[0]*(g[0]>.9?1:[0,.72,.92,1.06,1.2][i]);t+=Math.sin(T*1.25-i*.75+(S==='R'?0:2))*still+Math.max(0,Math.sin(T*.43-i*.22+(S==='R'?1:0))-.86)*(g===GRIP.hold?-.5:1.2);
      const k=1-Math.exp(-dt*Math.max(9,Math.min(26,r.rate*.8))*(.75+i*.12));c[0]+=(t-c[0])*k;c[1]+=((i?(i-2.5)*g[1]:0)-c[1])*k;
      for(let j=1;j<4;j++){const N='fg'+S+i+j,o=r.n[N];if(!o)break;const q=r.k.q[N];
        if(i===0)_a.setFromAxisAngle(h.th,c[0]*(j===1?34:46)*D);
        else{_a.setFromAxisAngle(h.curl,c[0]*(S==='R'||g===GRIP.hold?HOLD:CURL)[j]*D);if(j===1&&c[1])_a.premultiply(_b.setFromAxisAngle(h.pn,c[1]*D*(S==='R'?1:-1)))}
        o.quaternion.copy(q.p).multiply(_a).multiply(q.q)}}}}
// 関節ごとの追従の速さ: 腰→胸→腕→手の順に少しずつ遅れて動く
const LAG={hips:1.18,chest:1.06,up:1.0,arm:1,fore:.88,hand:.80,head:.8,leg:1.1,shin:1.05,neck:.9,tail:.6};
const cl=(v,a,b)=>v<a?a:v>b?b:v;
// ダッシュの1周(9.4コマ): [着地からのコマ, ももの角度(前+), ひざの曲げ]
export const SPRINT=[[0,44,32.3],[1,34,55.9],[2,22,53.5],[3,7,41.9],[4,-14,25],[5,-28,3],[6.3,-60,14],[7.6,-68,44],[9,-56,88],[10.5,-28,122],[12,14,126],[14,72,104],[15.6,72,58],[16.8,60,28]],DAR=[[25.7,33.9,-26.5,-0.0,-60.1,-39.4,80,21.8,59.9],[15.2,40.7,-37.9,0.2,-38.3,-27.5,85.3,7.2,59.1],[5.7,55,-43.7,0.2,-30.6,-14.1,85.7,-7.3,50.3]];   // 参考動画(1歩9コマ): 0着地 1沈む 3すれ違い 5蹴る 7空中 9かかとが高く上がる 14ひざを突き出す
const dash=(u,DASH=SPRINT,DP=18)=>{const n=DASH.length,t=((u%1)+1)%1*DP;let i=n-1;while(i>0&&DASH[i][0]>t)i--;const g=q=>{const m=((q%n)+n)%n,w=Math.floor(q/n);return[DASH[m][0]+w*DP,DASH[m][1],DASH[m][2]]},a=g(i-1),b=g(i),c=g(i+1),d=g(i+2),h=c[0]-b[0],x=(t-b[0])/h,x2=x*x,x3=x2*x;return[1,2].map(e=>{const m0=(c[e]-a[e])/(c[0]-a[0]),m1=(d[e]-b[e])/(d[0]-b[0]);return(2*x3-3*x2+1)*b[e]+(x3-2*x2+x)*h*m0+(3*x2-2*x3)*c[e]+(x3-x2)*h*m1})};
// 軽い走り(エルフィン): 参考動画から測った [コマ, もも(前+), ひざの曲げ]。上体は立て, 足を後ろへ軽く跳ね上げる
const JOG=[[0,36,28],[2,28,36],[4,14,48],[6,-10,34],[8,-32,20],[9.5,-39,40],[11,-24,80],[12.5,12,106],[14.5,48,104],[15.9,56,60]];   // 着地の直前: ひざが1コマで30度のびて カクついていたので, のび始めを少し早く・着地のひざを20→28度に(ugoki_check.py)
// 両手で持った杖ごと左右へ振る腕の角度: 右寄り / 中央 / 左寄り (ikstaff.py)
const SR={"a":[-29.9,21.7,-25.4,-85,33.6,-11.9,28.9,19.8,39.3,-72.6,26.9,-33.5,-93.9,31,4.1,40.1,56.5,7.4],"b":[-34.4,25.1,-21,-69.7,45.1,-11.6,14.3,5.8,25.7,-76.5,30.1,-39.3,-106.6,14.1,8.7,44.5,52.3,16.1],"c":[-41.1,33.4,-33.5,-75.6,8.1,16.4,23.1,18.8,13.3,-72.1,32.7,-26.9,-104.3,19.6,0.7,49.8,59.6,-8]};
// ダッシュの足首 [コマ, 床に合わせる割合, つま先を伸ばす角度]
// 毎回ちがう なめらかなゆれ(パーリンノイズ 1次元, およそ −1〜1): 同じ波のくり返しに見せない
const yg=(i,s)=>{const v=Math.sin(i*127.1+s*311.7)*43758.5453;return (v-Math.floor(v))*2-1},yura=(x,s)=>{const i=Math.floor(x),f=x-i,u=f*f*f*(f*(f*6-15)+10);return ((yg(i,s)*f)*(1-u)+(yg(i+1,s)*(f-1))*u)*2.4};
// 走りの腰の高さ [真ん中, ゆれ幅]: すれ違いで一番低く, 空中で一番高い なめらかな波
export const RUNH=[.768,.032];
const DZ=globalThis.DZ||[5,6,8];   // 腰の傾きを胸と肩で打ち消し, 頭を真ん中に保つ(左右のぶれ1cm以下)
const TOE=[[0,.45,0],[1.2,1,0],[3,1,0],[5,.15,22],[7,0,42],[12,0,36],[15,0,2],[17,.2,-6],[18,.45,0]];
// 走りの足のすべり: 0=前のまま 1=足を床に止める(IK。今の設定) 2=接地を短くする
const ASHI=()=>globalThis.ASHI??1;
const sm=x=>{x=cl(x,0,1);return x*x*(3-2*x)};
const BALL=.10,SOLE=.115;   // 足首から 指のつけ根まで: 前へ / 下へ
const warp=u=>{const c=(globalThis.ASP||ASPD)[ASHI()===1?0:1][1][7]||0;return u+c*Math.sin(u*Math.PI*2)/(Math.PI*2)};   // 接地の間を速く, ふりもどしをゆっくり
const ASPD=[[[.531,.074,.42,.26,1,38.4,.906],[.531,.074,.42,.26,1,38.4,.906]],[[.5,.194,.399,.264,.524,31.3,.905],[.5,.194,.399,.264,.524,31.3,.905]]];   // [ア,イ][ダッシュ,軽い走り]=[接地の長さm, 入り, 出, 始めの前後, 床と同じ速さの割合, かかとの上がり, のびきりの手前]
// 重い剣: 走る間, 剣の手を 体のはずみから切りはなす。手の場所と剣の向きを ゆっくり追わせ(重さの遅れ), 腕は2本の骨の計算で合わせる。体は動いても 剣はほとんどぶれない
const OMO=.42;   // 追いつくまでの時間(秒)。大きいほど重い
function omoi(R,k,dt){
  const G=R.k.root.parent,Z=R._om||(R._om={H:new THREE.Vector3(),K:new THREE.Vector3(),A:new THREE.Vector3(),a:new THREE.Vector3(),b:new THREE.Vector3(),P:new THREE.Vector3(),Q:new THREE.Quaternion(),q:new THREE.Quaternion(),w:new THREE.Quaternion(),r:new THREE.Quaternion(),g:new THREE.Quaternion(),i:new THREE.Matrix4(),t:0,w0:0});
  const L=R.n.armR,N=R.n.foreR,F=R.n.handR;G.updateMatrixWorld(true);Z.i.copy(G.matrixWorld).invert();G.getWorldQuaternion(Z.g);Z.g.invert();
  const pos=(o,v)=>o.getWorldPosition(v).applyMatrix4(Z.i),turn=(o,q)=>{o.parent.getWorldQuaternion(Z.w).premultiply(Z.g);o.quaternion.premultiply(Z.w).premultiply(q).premultiply(Z.w.invert())};
  pos(L,Z.H);pos(N,Z.K);pos(F,Z.A);F.getWorldQuaternion(Z.q).premultiply(Z.g);
  if(!Z.on){Z.on=1;Z.P.copy(Z.A);Z.Q.copy(Z.q);Z.t=0}
  Z.t+=dt;const e=1-Math.exp(-dt/Math.min(OMO,.06+Z.t*.6));Z.P.lerp(Z.A,e);Z.Q.slerp(Z.q,e);   // 走り始めは すぐ形に入り, だんだん重く
  const T=Z.A.clone().lerp(Z.P,k),TQ=Z.q.clone().slerp(Z.Q,k),ot=globalThis.OT||[.06,-.12,0,12];if(R.k.grip==='sword'&&R.n.weaponR){   // 47章: 手を 少し体の近く・低くし, 剣先を12度上げる(手首が 小指がわへ折れない)
    T.x+=ot[0]*k;T.y+=ot[1]*k;T.z+=ot[2]*k;const d=new THREE.Vector3(0,0,1).applyQuaternion(R.n.weaponR.quaternion).applyQuaternion(TQ),x=d.clone().cross(Z.a.set(0,1,0));if(x.length()>.1)TQ.premultiply(Z.r.setFromAxisAngle(x.normalize(),ot[3]*D*k))}
  const l1=Z.a.copy(Z.K).sub(Z.H).length(),l2=Z.b.copy(Z.A).sub(Z.K).length(),full=l1+l2,so=full*.93,lim=full*.995;
  Z.a.copy(T).sub(Z.H);let d=Z.a.length();if(d>so){const q=so+(lim-so)*(1-Math.exp(-(d-so)/(lim-so)));T.copy(Z.H).addScaledVector(Z.a,q/d);d=q}
  const d0=Z.b.copy(Z.A).sub(Z.H).length(),f=x=>Math.acos(cl((l1*l1+l2*l2-x*x)/(2*l1*l2),-1,1));
  Z.a.copy(Z.K).sub(Z.H);Z.b.copy(Z.A).sub(Z.K);Z.a.cross(Z.b);if(Z.a.length()>1e-5){turn(N,Z.r.setFromAxisAngle(Z.a.normalize(),f(d0)-f(d)));L.updateMatrixWorld(true)}
  pos(F,Z.A);turn(L,Z.r.setFromUnitVectors(Z.a.copy(Z.A).sub(Z.H).normalize(),Z.b.copy(T).sub(Z.H).normalize()));L.updateMatrixWorld(true);
  F.parent.getWorldQuaternion(Z.w).premultiply(Z.g).invert();F.quaternion.copy(Z.w.multiply(TQ));F.updateMatrixWorld(true)}
// 足首が 床の下へ しずまないように, 低い足だけ 上げる(立ち姿へ戻る時・とび上がる時。35章)
const YK=.112;
function yuka(R){
  if(/^(run|down|kneel|dead|heal|roll|dodge|win)/.test(R.name)&&!(R.qx>0&&R.name==='run'))return;const Z=R._yk||(R._yk={H:new THREE.Vector3(),K:new THREE.Vector3(),A:new THREE.Vector3(),T:new THREE.Vector3(),a:new THREE.Vector3(),b:new THREE.Vector3(),q:new THREE.Quaternion(),w:new THREE.Quaternion(),r:new THREE.Quaternion()});
  const pos=(n,o)=>R.n[n].getWorldPosition(o),turn=(o,q)=>{o.parent.getWorldQuaternion(Z.w);o.quaternion.premultiply(Z.w).premultiply(q).premultiply(Z.w.invert())};R.k.root.parent.updateMatrixWorld(true);
  for(const S of ['L','R']){pos('foot'+S,Z.A);if(Z.A.y>=YK||Z.A.y<-.4)continue;const L=R.n['leg'+S],N=R.n['shin'+S],F=R.n['foot'+S];pos('leg'+S,Z.H);pos('shin'+S,Z.K);F.getWorldQuaternion(Z.q);Z.T.copy(Z.A);Z.T.y=YK;
    const l1=Z.a.copy(Z.K).sub(Z.H).length(),l2=Z.b.copy(Z.A).sub(Z.K).length(),lim=(l1+l2)*.99;Z.a.copy(Z.T).sub(Z.H);let d=Z.a.length();if(d>lim){Z.T.copy(Z.H).addScaledVector(Z.a,lim/d);d=lim}
    const d0=Z.b.copy(Z.A).sub(Z.H).length(),fn=x=>Math.acos(cl((l1*l1+l2*l2-x*x)/(2*l1*l2),-1,1));Z.a.copy(Z.K).sub(Z.H);Z.b.copy(Z.A).sub(Z.K);Z.a.cross(Z.b);if(Z.a.length()<1e-4)continue;
    turn(N,Z.r.setFromAxisAngle(Z.a.normalize(),fn(d0)-fn(d)));L.updateMatrixWorld(true);pos('foot'+S,Z.A);turn(L,Z.r.setFromUnitVectors(Z.a.copy(Z.A).sub(Z.H).normalize(),Z.b.copy(Z.T).sub(Z.H).normalize()));L.updateMatrixWorld(true);
    F.parent.getWorldQuaternion(Z.w).invert();F.quaternion.copy(Z.w.multiply(Z.q));F.updateMatrixWorld(true)}}
// 攻撃で踏みこんだ足: 床に着いて止まりかけた足を その場所に止める(体が前へ進んでも すべらない)。遠くなりすぎたら 小さく踏みかえる
function tome(R,gr,dt){
  const Z=R._tm||(R._tm={R:{o:new THREE.Vector3(),l:new THREE.Vector3(),p:new THREE.Vector3(),on:0},L:{o:new THREE.Vector3(),l:new THREE.Vector3(),p:new THREE.Vector3(),on:0},H:new THREE.Vector3(),K:new THREE.Vector3(),A:new THREE.Vector3(),T:new THREE.Vector3(),a:new THREE.Vector3(),b:new THREE.Vector3(),q:new THREE.Quaternion(),w:new THREE.Quaternion(),r:new THREE.Quaternion()});
  const ok=gr&&R.clip&&/^[ke]\d$/.test(R.name),G=R.k.root.parent;if(!ok&&Z.R.o.lengthSq()+Z.L.o.lengthSq()<1e-5&&(Z.R.h||0)+(Z.L.h||0)-(Z.R.d||0)-(Z.L.d||0)<.004){Z.R.on=Z.L.on=0;Z.live=0;return}
  G.updateMatrixWorld(true);const pos=(n,o)=>R.n[n].getWorldPosition(o),turn=(o,q)=>{o.parent.getWorldQuaternion(Z.w);o.quaternion.premultiply(Z.w).premultiply(q).premultiply(Z.w.invert())};
  const hold=ok&&R.clip.t>HIT[R.name]-.03&&R.clip.t<R.clip.end-.12;   // 当てたあとの構え: 浮いている足も 床へ
  for(const S of ['L','R']){const f=Z[S];pos('foot'+S,Z.A);const dn=hold&&Z.A.y>.165?.165-Z.A.y:0;f.d=(f.d||0)+(dn-(f.d||0))*(1-Math.exp(-dt*(dn<(f.d||0)?34:18)));if(Math.abs(f.d)<.002)f.d=0;const v=Z.live?Math.hypot(Z.A.x-f.p.x,Z.A.z-f.p.z):9;f.p.copy(Z.A);
    // 留める・外すを 1コマごとに くり返すと 足が がくがくする(35章): 外したら .08秒は 留めない。当てたあとは 外さずに 床をすべらせる
    f.s=(f.s===undefined?9:f.s)+dt;
    if(ok){let ex=f.l.x-Z.A.x,ez=f.l.z-Z.A.z,e=Math.hypot(ex,ez);
      if(!f.on){if(f.s>.08&&(Z.A.y<.17||hold)&&v<.05){f.on=1;f.s=0;f.l.copy(Z.A).add(f.o)}}
      else if(hold&&v<.2){if(e>.09){const q=.09+(e-.09)*Math.exp(-dt*14);f.l.x=Z.A.x+ex/e*q;f.l.z=Z.A.z+ez/e*q}}
      else if(Z.A.y>.2&&!hold||v>.11||e>.30){f.on=0;f.s=0}}else if(f.on){f.on=0;f.s=0}
    if(f.on){f.o.set(f.l.x-Z.A.x,0,f.l.z-Z.A.z)}else f.o.multiplyScalar(Math.exp(-dt*13));
    const up=f.on||hold?0:Math.max(ok&&v<5&&v>.05&&Z.A.y<.24?Math.min(.08,(v-.05)*.9):0,Math.min(.05,f.o.length()*.3));f.h=(f.h||0)+(up-(f.h||0))*(1-Math.exp(-dt*(up>(f.h||0)?30:20)));   // 動く足は なめらかに 持ち上げて踏みかえる
    const m=f.o.length();if(m<.002&&f.h<.003&&!f.d)continue;
    pos('leg'+S,Z.H);pos('shin'+S,Z.K);Z.T.copy(Z.A).add(f.o);Z.T.y+=f.h;Z.T.y+=f.d;
    const L=R.n['leg'+S],N=R.n['shin'+S],F=R.n['foot'+S];F.getWorldQuaternion(Z.q);
    const l1=Z.a.copy(Z.K).sub(Z.H).length(),l2=Z.b.copy(Z.A).sub(Z.K).length(),so=(l1+l2)*.95,lim=(l1+l2)*.995;Z.a.copy(Z.T).sub(Z.H);let d=Z.a.length();if(d>so){const q=so+(lim-so)*(1-Math.exp(-(d-so)/(lim-so)));Z.T.copy(Z.H).addScaledVector(Z.a,q/d);d=q}
    const d0=Z.b.copy(Z.A).sub(Z.H).length(),fn=x=>Math.acos(cl((l1*l1+l2*l2-x*x)/(2*l1*l2),-1,1));
    Z.a.copy(Z.K).sub(Z.H);Z.b.copy(Z.A).sub(Z.K);Z.a.cross(Z.b);if(Z.a.length()<1e-4)continue;turn(N,Z.r.setFromAxisAngle(Z.a.normalize(),fn(d0)-fn(d)));L.updateMatrixWorld(true);
    pos('foot'+S,Z.A);turn(L,Z.r.setFromUnitVectors(Z.a.copy(Z.A).sub(Z.H).normalize(),Z.b.copy(Z.T).sub(Z.H).normalize()));L.updateMatrixWorld(true);
    F.parent.getWorldQuaternion(Z.w).invert();F.quaternion.copy(Z.w.multiply(Z.q));F.updateMatrixWorld(true)}
  Z.live=1}
// 手首: 剣の場所・向きは 変えずに, 手を 柄のまわりに回して 人の手首で持てる向きにする(手の甲がわへ 折れ返って 逆手に見えるのを なくす)。両刃なので 裏へ返しても 刃は同じ
const PI=Math.PI,TKT=globalThis.TKT0?{k3:[[0,206],[.10,212],[.145,234],[.18,226],[.215,200],[.22,195],[.26,155],[.50,120],[.65,108]],k3h:[[.03,212],[.095,234],[.13,226],[.165,200],[.17,195],[.21,155],[.45,120],[.60,108]],k4h:[[0,0],[.06,0],[.10,25],[.14,15],[.30,0],[.45,-30]]}:   // TKT0=前の表。今の表は 人の範囲から計算(46章 kaeshi_dp.py)
  {k3:[[0,-70],[.03,-42],[.06,-22],[.22,-20],[.25,0],[.28,10],[.65,10]],k3h:[[0,-25],[.03,-20],[.185,-20],[.22,0],[.25,10],[.60,10]],k1:[[0,0],[.06,-80],[.150,-85],[.198,-8],[.25,0],[.40,0]],k1h:[[0,-60],[.03,-82],[.068,-85],[.116,-8],[.17,0],[.30,0]],k4:[[0,10],[.265,5],[.30,12],[.325,15],[.42,-100],[.80,-98]],k4h:[[0,-60],[.04,-30],[.055,-30],[.10,-150],[.14,-150],[.20,-110],[.50,-105]]},
  TKS=globalThis.TKT0?{}:{k1:[[0,0],[.40,0]],k1h:[[0,0],[.40,0]],k4:[[0,0],[.32,0],[.40,-83],[.80,-78]],k4h:[[0,0],[.10,0],[.125,-10],[.19,-83],[.50,-77]]},hyT=(T,t)=>{let q=0;while(q<T.length&&T[q][0]<t)q++;return q<1?T[0][1]:q>=T.length?T[q-1][1]:T[q-1][1]+(T[q][1]-T[q-1][1])*sm((t-T[q-1][0])/(T[q][0]-T[q-1][0]))};   // TKS=剣そのものの回り: 振り下ろしたあとも 刃を下へ向けておく
// 杖(48章): 杖は丸いので 手だけ 楽な向きに 持ちかえる(kaeshi_tsue.py で 人の範囲から計算)
const TKE=globalThis.TKE0?{}:{e1:[[0,-10],[0.047,-40],[0.147,-40],[0.197,-10],[0.297,-10]],e2:[[0,-10],[0.163,-10],[0.23,-50],[0.347,-50]],e3:[[0,-50],[0.063,-50],[0.18,-130],[0.213,-130],[0.263,-110],[0.313,-110],[0.33,-100]],e4:[[0,-90],[0.147,0],[0.18,0],[0.197,10],[0.23,10],[0.247,0],[0.763,0]],raise:[[0,20],[0.047,70],[0.08,90],[0.097,90],[0.163,40],[0.23,20],[0.263,0],[0.58,0]],raise2:[[0,20],[0.047,70],[0.08,90],[0.097,90],[0.163,40],[0.18,40],[0.213,20],[0.58,20]],throwd:[[0,20],[0.063,20],[0.13,50],[0.28,50],[0.297,40],[0.33,40],[0.413,0],[0.597,0]],rise:[[0,-30],[0.082,-60],[0.204,-60],[0.244,-90],[0.265,-90],[0.448,0],[0.48,0]],e2h:[[0,0],[0.021,0],[0.122,-50],[0.305,-50],[0.346,-30]],e4h:[[0,-10],[0.061,-10],[0.082,0],[0.549,0]],e3h:[[0.012,-70],[0.045,-100],[0.095,-130],[0.128,-130],[0.178,-110],[0.228,-110],[0.245,-100]]};
function tekubi(R,dt){
  const n=R.n,W=n.weaponR,H=n.handR,F=n.foreR,A=n.armR;if(!W||!R.hand||!A)return;const ken=R.k.grip==='sword';
  const V=()=>new THREE.Vector3(),Z=R._tk||(R._tk={ph:0,S:V(),E:V(),H:V(),G:V(),d:V(),h:V(),f:V(),a:V(),b:V(),c:V(),g:V(),E2:V(),H2:V(),q:new THREE.Quaternion(),r:new THREE.Quaternion(),w:new THREE.Quaternion(),u:new THREE.Quaternion(),k:new THREE.Quaternion(),s:new THREE.Quaternion()});
  if(R.twt||Math.abs(R.tw-Math.round(R.tw/(2*PI))*2*PI)>.05){Z.ph*=Math.exp(-dt*12);if(Math.abs(Z.ph)<.01)return}
  A.updateWorldMatrix(true,true);A.getWorldPosition(Z.S);F.getWorldPosition(Z.E);H.getWorldPosition(Z.H);W.getWorldPosition(Z.G);H.getWorldQuaternion(Z.q);W.getWorldQuaternion(Z.w);Z.d.set(0,0,1).applyQuaternion(Z.w).normalize();
  const l1=Z.a.copy(Z.E).sub(Z.S).length(),l2=Z.b.copy(Z.H).sub(Z.E).length();Z.g.copy(Z.G).sub(Z.H).applyQuaternion(Z.r.copy(Z.q).invert());Z.E2.copy(Z.E);Z.H2.copy(Z.H);
  const ang=(u,v)=>Math.acos(cl(u.dot(v),-1,1));let ph=Z.ph,de=0;const si=ken&&R.name==='win'&&R.clip?.056*sm((R.clip.t-1.66)/.16):0;   // 勝ち: 刺す時は 先が地面に入るまで 手を下げる
  
  for(let it=0;it<4;it++){
    Z.f.copy(Z.H2).sub(Z.E2).normalize();Z.h.set(0,1,0).applyQuaternion(Z.q);const m0=ang(Z.h,Z.f);
    Z.a.copy(Z.f).addScaledVector(Z.d,-Z.f.dot(Z.d));const al=Z.a.length();Z.b.copy(Z.h).addScaledVector(Z.d,-Z.h.dot(Z.d)).normalize();
    if(!it){   // 目標の回り方。型は 表(切る瞬間は 刃がまっすぐ=0か180度の近く, 返すのは おそい時だけ)。ほかの動きは 手首が66度に収まる 一番小さい回し方
      const p0=al>1e-3?Math.atan2(Z.c.crossVectors(Z.b,Z.a).dot(Z.d),Z.b.dot(Z.a)):0,cp=R.clip,T=cp&&(ken?TKT:TKE)[R.name];let g;
      if(T){if(Z.cp!==cp){Z.cp=cp;Z.o=Math.round((Z.ph/D-T[0][1])/360)*360}let q=0;while(q<T.length&&T[q][0]<cp.t)q++;g=(q<1?T[0][1]:q>=T.length?T[q-1][1]:T[q-1][1]+(T[q][1]-T[q-1][1])*sm((cp.t-T[q-1][0])/(T[q][0]-T[q-1][0])))+Z.o;g*=D}
      else if(ken&&R.name==='run'&&!cp&&!globalThis.TKT0){Z.cp=null;g=((globalThis.RP??55)+Math.round((Z.ph/D-(globalThis.RP??55))/360)*360)*D}   // 走り: 回しすぎると 手首が小指がわへ折れる(47章)
      else{Z.cp=null;const z0=Math.round(Z.ph/(2*PI))*2*PI,co=Math.cos(m0)-al*Math.cos(p0),q=(Math.cos(66*D)-co)/Math.max(al,.05),off=Math.acos(cl(q,-1,1)),sg=Math.abs(p0)>2.4&&Math.abs(Z.ph-z0)>.3?Math.sign(Z.ph-z0):Math.sign(p0),pa=sg*Math.sign(p0)<0?p0+sg*2*PI:p0;g=z0+(Math.abs(pa)>off?pa-sg*off:0)*sm((al-.08)/.2)}
      const rt=T?2900*D:1100*D;Z.ph+=cl((g-Z.ph)*(1-Math.exp(-dt*(T?45:22))),-rt*dt,rt*dt);if(!cp&&Math.abs(Z.ph)>PI*1.02)Z.ph-=Math.sign(Z.ph)*2*PI;ph=Z.ph;Z.L0=Z.a.copy(Z.H).sub(Z.S).length();
      if(globalThis.TKD)R._tkd=[m0/D,p0/D,al,Z.ph/D,0]}
    Z.r.setFromAxisAngle(Z.d,ph);Z.u.copy(Z.r).multiply(Z.q);Z.h.set(0,1,0).applyQuaternion(Z.u);const m1=ang(Z.h,Z.f);de=cl((m1/D-ken*4-30)*(ken?.92:.88),0,ken||!globalThis.TKE0?47:30)*D;   // 柄は 手のひらを ななめに 横切る
    if(de>1e-3){Z.c.crossVectors(Z.h,Z.f);if(Z.c.length()>1e-3)Z.u.premultiply(Z.r.setFromAxisAngle(Z.c.normalize(),de))}
    Z.H2.copy(Z.G).sub(Z.a.copy(Z.g).applyQuaternion(Z.u));Z.H2.y-=si;Z.a.copy(Z.H2).sub(Z.S);let L=Z.a.length();const mx=(l1+l2)*.996;if(L<Z.L0&&!si){const q=(Z.L0-L)*.8;Z.H2.addScaledVector(Z.a,q/L);L+=q;Z.a.copy(Z.H2).sub(Z.S)}Z.a.divideScalar(L);if(L>mx){L=mx;Z.H2.copy(Z.S).addScaledVector(Z.a,L)}
    const x=cl((l1*l1+L*L-l2*l2)/(2*L),-l1,l1);Z.b.copy(Z.E).sub(Z.S);Z.b.addScaledVector(Z.a,-Z.b.dot(Z.a));if(Z.b.length()<1e-4)Z.b.set(0,-1,0).addScaledVector(Z.a,Z.a.y);Z.b.normalize();Z.E2.copy(Z.S).addScaledVector(Z.a,x).addScaledVector(Z.b,Math.sqrt(Math.max(0,l1*l1-x*x)))}
  if(Math.abs(ph)<.002&&de<.002&&!si)return;
  const turn=(o,q)=>{o.parent.getWorldQuaternion(Z.k);o.quaternion.premultiply(Z.k).premultiply(q).premultiply(Z.k.invert())};
  turn(A,Z.r.setFromUnitVectors(Z.a.copy(Z.E).sub(Z.S).normalize(),Z.b.copy(Z.E2).sub(Z.S).normalize()));A.updateMatrixWorld(true);
  F.getWorldPosition(Z.E);H.getWorldPosition(Z.H);turn(F,Z.r.setFromUnitVectors(Z.a.copy(Z.H).sub(Z.E).normalize(),Z.b.copy(Z.H2).sub(Z.E).normalize()));F.updateMatrixWorld(true);
  F.getWorldQuaternion(Z.k);Z.r.copy(Z.k).invert().multiply(Z.u);let t=2*Math.atan2(Z.r.y,Z.r.w);t-=Math.round((t-(Z.tp||0))/(2*PI))*2*PI;if(Math.abs(t)>275*D)t-=Math.sign(t)*2*PI;Z.tp=t;if(globalThis.TKD&&R._tkd)R._tkd[4]=t/D;{const g=t*.62*sm(Math.abs(ph-Math.round(ph/(4*PI))*4*PI)/(60*D));Z.fa=Z.fa===undefined?g:Z.fa+cl(g-Z.fa,-2600*D*dt,2600*D*dt)}F.quaternion.multiply(Z.r.setFromAxisAngle(Z.a.set(0,1,0),Z.fa));F.updateMatrixWorld(true);
  F.getWorldQuaternion(Z.k).invert();H.quaternion.copy(Z.k.multiply(Z.u));H.updateMatrixWorld(true);
  // 剣: 向きは元のまま。手が裏へ返る時だけ 剣も半回転(両刃)
  const s=ken?ph/PI:0,b=Math.floor(s),ts=ken&&R.clip&&TKS[R.name];let ps=ts?hyT(ts,R.clip.t)*D:(b+sm((s-b-.22)/.56))*PI;
  {const m=ts||0;if(Z.pm!==undefined&&Z.pm!==m){let q=(Z.pl||0)-ps;q-=Math.round(q/PI)*PI;Z.po=q}Z.pm=m;Z.po=(Z.po||0)*Math.exp(-dt*12);ps+=Z.po;Z.pl=ps}   // 型が変わる時は つなぐ(両刃なので 半回転ちがいは 同じ)
  Z.w.premultiply(Z.r.setFromAxisAngle(Z.d,ps));W.parent.getWorldQuaternion(Z.k).invert();W.quaternion.copy(Z.k.multiply(Z.w));W.updateMatrixWorld(true)}
// 両手で持つ時(47章): 左腕が 体の前を横切りすぎる(人は135度まで)なら, 腕でなく 上半身を 剣の方へ回す。右手と剣の場所は できるだけ そのまま
function hineri(R,dt){
  if(!R.n.up||!R.n.chest||!R.n.palmL)return;const Z=R._hn||(R._hn=(()=>{const o={a:0};for(const k of 'SGHETuvwbc')o[k]=new THREE.Vector3();for(const k of ['q','r','p','C','U','h'])o[k]=new THREE.Quaternion();return o})()),cp=R.clip,P=R.set[R.name];let w=0;
  if(R.k.grip==='sword'&&cp&&P&&P.K&&P.K[0][1].H2!==undefined){const K=P.K,t=cp.t,g=k=>k[1].H2||0;let i=0;while(i<K.length&&K[i][0]<t)i++;w=sm(i>=K.length?g(K[K.length-1]):i===0?g(K[0])*sm(t/K[0][0]):g(K[i-1])+(g(K[i])-g(K[i-1]))*(t-K[i-1][0])/(K[i][0]-K[i-1][0]))}
  const n=R.n,U=n.up,W=n.weaponR,A=n.armR,F=n.foreR,H=n.handR;let go=0;
  if(w>.02){U.updateWorldMatrix(true,true);U.getWorldQuaternion(Z.U).multiply(Z.q.copy(R.k.q.up.q).invert());Z.C.copy(Z.U).invert();n.armL.getWorldPosition(Z.S);W.getWorldPosition(Z.G);Z.G.addScaledVector(Z.u.set(0,0,1).applyQuaternion(W.getWorldQuaternion(Z.q)),-.10);
    const l=Z.u.copy(n.foreL.getWorldPosition(Z.E)).sub(Z.S).length()+Z.v.copy(n.handL.getWorldPosition(Z.H)).sub(Z.E).length();Z.T.copy(Z.G).sub(Z.S);const ex=sm((Z.T.length()/l-.8)/.17);Z.T.applyQuaternion(Z.C).normalize();
    const up=Math.atan2(Math.hypot(Z.T.x,Z.T.z),-Z.T.y)/D,hd=Math.atan2(Z.T.z,Z.T.x)/D;let o=up>20&&up<165?(hd<-90?hd+360:hd)-(hy_(HA,up)-12):0;
    n.hips.getWorldQuaternion(Z.h).multiply(Z.q.copy(R.k.q.hips.q).invert());Z.q.copy(Z.h).invert().multiply(Z.U);const tn=2*Math.atan2(Z.q.y,Z.q.w)/D,tw=tn-Math.round(tn/360)*360;   // 胴のひねりは 右へ42度まで
    go=cl(o,0,Math.max(0,Math.min(34,42+tw)))*w*ex*D}
  Z.a+=(go-Z.a)*(1-Math.exp(-dt*22));if(Z.a<.004)return;
  U.updateWorldMatrix(true,true);const wq=(o,q)=>o.getWorldQuaternion(q),turn=(o,q)=>{wq(o.parent,Z.p);o.quaternion.premultiply(Z.p).premultiply(q).premultiply(Z.p.invert())};
  H.getWorldPosition(Z.H);wq(H,Z.h);wq(U,Z.U).multiply(Z.q.copy(R.k.q.up.q).invert());Z.u.set(0,1,0).applyQuaternion(Z.U);
  turn(n.chest,Z.r.setFromAxisAngle(Z.u,-Z.a*.45));n.chest.updateMatrixWorld(true);turn(U,Z.r.setFromAxisAngle(Z.u,-Z.a*.55));if(n.head)turn(n.head,Z.r.setFromAxisAngle(Z.u,Z.a*.8));U.updateMatrixWorld(true);
  // 右腕: 手を 元の場所・向きへ もどす(届かない分だけ 手前)
  A.getWorldPosition(Z.S);F.getWorldPosition(Z.E);H.getWorldPosition(Z.T);const l1=Z.v.copy(Z.E).sub(Z.S).length(),l2=Z.w.copy(Z.T).sub(Z.E).length();Z.b.copy(Z.H).sub(Z.S);const L=Math.min(Z.b.length(),(l1+l2)*.985);Z.b.normalize();
  const x=(l1*l1+L*L-l2*l2)/(2*L);Z.c.copy(Z.v).addScaledVector(Z.b,-Z.v.dot(Z.b));if(Z.c.length()<1e-4)Z.c.set(0,-1,0).addScaledVector(Z.b,Z.b.y);Z.c.normalize();Z.G.copy(Z.S).addScaledVector(Z.b,x).addScaledVector(Z.c,Math.sqrt(Math.max(0,l1*l1-x*x)));
  turn(A,Z.r.setFromUnitVectors(Z.v.normalize(),Z.w.copy(Z.G).sub(Z.S).normalize()));A.updateMatrixWorld(true);F.getWorldPosition(Z.E);H.getWorldPosition(Z.T);
  turn(F,Z.r.setFromUnitVectors(Z.v.copy(Z.T).sub(Z.E).normalize(),Z.w.copy(Z.S).addScaledVector(Z.b,L).sub(Z.E).normalize()));F.updateMatrixWorld(true);wq(F,Z.p).invert();H.quaternion.copy(Z.p.multiply(Z.h));H.updateMatrixWorld(true)}
// 杖の左手(48章): 今そえている所を持ったまま, 柄のまわりに φ 回して 手首と前腕が 楽な向きに 持ちかえる(TLE=kaeshi_tsue.py SIDE=L)。H2 が 0 の時は 離している
const TLE={e1:[[0,10],[0.03,30],[0.08,0],[0.28,0],[0.297,-10]],e2:[[0,-20],[0.03,-40],[0.047,-40],[0.113,0],[0.347,0]],e3:[[0,0],[0.013,0],[0.08,-40],[0.18,20],[0.313,20],[0.33,10]],e4:[[0,10],[0.23,10],[0.247,0],[0.763,0]],raise:[[0,0],[0.063,40],[0.097,40],[0.113,80],[0.13,90],[0.147,70],[0.263,0],[0.58,0]],raise2:[[0,0],[0.063,40],[0.097,40],[0.113,80],[0.13,90],[0.147,70],[0.263,0],[0.58,0]],throwd:[[0,0],[0.597,0]],e1h:[[0,0],[0.224,0]],e2h:[[0,0],[0.346,0]],e4h:[[0,0],[0.549,0]],e3h:[[0.012,-30],[0.095,20],[0.228,20],[0.245,10]]};
function hidari(R,dt){
  if(R.k.grip==='sword'||globalThis.HIDARI0||!R.n.palmL||!R.n.fgL41||!R.n.weaponR)return;const V=()=>new THREE.Vector3(),Z=R._hl||(R._hl=(()=>{const o={ph:0,w:0};for(const k of 'SEHGdhfabcgpxy')o[k]=V();for(const k of ['q','r','w4','u','k'])o[k]=new THREE.Quaternion();return o})());
  const cp=R.clip,P=R.set[R.name],T=cp&&TLE[R.name];let to=0;if(T&&P&&P.K&&P.K[0][1].H2!==undefined){const K=P.K,t=cp.t,g=k=>k[1].H2||0;let i=0;while(i<K.length&&K[i][0]<t)i++;to=i>=K.length?g(K[K.length-1]):i===0?g(K[0]):g(K[i-1])+(g(K[i])-g(K[i-1]))*(t-K[i-1][0])/(K[i][0]-K[i-1][0])}
  Z.w+=(to-Z.w)*(1-Math.exp(-dt*(to>Z.w?30:26)));{const g=T?hyT(T,cp.t)*D:0,rt=2600*D*dt;Z.ph+=cl((g-Z.ph)*(1-Math.exp(-dt*(T?45:16))),-rt,rt)}
  const w=sm(Z.w);if(w<.01)return;const A=R.n.armL,F=R.n.foreL,H=R.n.handL,W=R.n.weaponR;A.updateWorldMatrix(true,true);W.updateWorldMatrix(true,false);
  A.getWorldPosition(Z.S);F.getWorldPosition(Z.E);H.getWorldPosition(Z.H);H.getWorldQuaternion(Z.q);Z.d.set(0,0,1).applyQuaternion(W.getWorldQuaternion(Z.r)).normalize();
  R.n.palmL.getWorldPosition(Z.p);Z.a.copy(R.n.fgL11.getWorldPosition(Z.b)).add(R.n.fgL41.getWorldPosition(Z.c)).multiplyScalar(.5);Z.p.lerp(Z.a,.6);W.getWorldPosition(Z.G);Z.G.addScaledVector(Z.d,Z.a.copy(Z.p).sub(Z.G).dot(Z.d));   // 柄の上の 持っている所
  const l1=Z.a.copy(Z.E).sub(Z.S).length(),l2=Z.b.copy(Z.H).sub(Z.E).length();Z.g.copy(Z.H).sub(Z.G);{Z.c.copy(Z.p).sub(Z.G);const o=Z.c.length();if(o>.024)Z.g.addScaledVector(Z.c,-(1-.024/o)*w*w)}   // 浮いた分は 杖へ 寄せる
  Z.g.applyQuaternion(Z.r.copy(Z.q).invert());Z.x.copy(Z.E);Z.y.copy(Z.H);
  for(let it=0;it<4;it++){Z.f.copy(Z.y).sub(Z.x).normalize();Z.u.copy(Z.r.setFromAxisAngle(Z.d,Z.ph*w)).multiply(Z.q);Z.h.set(0,1,0).applyQuaternion(Z.u);const de=cl((Math.acos(cl(Z.h.dot(Z.f),-1,1))/D-30)*.92,0,47)*D*w;if(de>1e-3&&Z.c.crossVectors(Z.h,Z.f).length()>1e-3)Z.u.premultiply(Z.r.setFromAxisAngle(Z.c.normalize(),de));
    Z.y.copy(Z.g).applyQuaternion(Z.u).add(Z.G);Z.a.copy(Z.y).sub(Z.S);let L=Z.a.length();Z.a.divideScalar(L);const mx=(l1+l2)*.992;if(L>mx){L=mx;Z.y.copy(Z.S).addScaledVector(Z.a,L)}
    const x=cl((l1*l1+L*L-l2*l2)/(2*L),-l1,l1);Z.b.copy(Z.E).sub(Z.S);Z.b.addScaledVector(Z.a,-Z.b.dot(Z.a));if(Z.b.length()<1e-4)Z.b.set(0,-1,0).addScaledVector(Z.a,Z.a.y);Z.b.normalize();Z.x.copy(Z.S).addScaledVector(Z.a,x).addScaledVector(Z.b,Math.sqrt(Math.max(0,l1*l1-x*x)))}
  const turn=(o,q)=>{o.parent.getWorldQuaternion(Z.k);o.quaternion.premultiply(Z.k).premultiply(q).premultiply(Z.k.invert())};
  turn(A,Z.r.setFromUnitVectors(Z.a.copy(Z.E).sub(Z.S).normalize(),Z.b.copy(Z.x).sub(Z.S).normalize()));A.updateMatrixWorld(true);F.getWorldPosition(Z.E);H.getWorldPosition(Z.H);
  turn(F,Z.r.setFromUnitVectors(Z.a.copy(Z.H).sub(Z.E).normalize(),Z.b.copy(Z.y).sub(Z.E).normalize()));F.updateMatrixWorld(true);
  F.getWorldQuaternion(Z.k);Z.r.copy(Z.k).invert().multiply(Z.u);let t=2*Math.atan2(Z.r.y,Z.r.w);t-=Math.round(t/(2*PI))*2*PI;F.quaternion.multiply(Z.r.setFromAxisAngle(Z.a.set(0,1,0),t*.6*w*sm(Math.abs(Z.ph)/(40*D))));F.updateMatrixWorld(true);
  F.getWorldQuaternion(Z.k).invert();H.quaternion.copy(Z.k.multiply(Z.u));H.updateMatrixWorld(true)}
// 両手持ち: 型の H2(0〜1)の時, 左の手のひらを 柄(右手のすぐ下)に合わせる(IK)
function ryoute(R){
  const cp=R.clip,P=R.set[R.name];if(R.k.grip!=='sword'||!cp||!P||!P.K||P.K[0][1].H2===undefined||!R.n.palmL||!R.n.fgL21)return;
  const K=P.K,t=cp.t;let i=0;while(i<K.length&&K[i][0]<t)i++;const g=k=>k[1].H2||0;let w=i>=K.length?g(K[K.length-1]):i===0?g(K[0])*sm(t/K[0][0]):g(K[i-1])+(g(K[i])-g(K[i-1]))*(t-K[i-1][0])/(K[i][0]-K[i-1][0]);w=sm(w);if(w<.02)return;
  const Z=R._ry||(R._ry={S:new THREE.Vector3(),E:new THREE.Vector3(),H:new THREE.Vector3(),p:new THREE.Vector3(),m:new THREE.Vector3(),T:new THREE.Vector3(),a:new THREE.Vector3(),b:new THREE.Vector3(),q:new THREE.Quaternion(),w:new THREE.Quaternion(),r:new THREE.Quaternion()}),A=R.n.armL,F=R.n.foreL,H=R.n.handL,W=R.n.weaponR;
  A.updateWorldMatrix(true,true);W.updateWorldMatrix(true,false);const turn=(o,q)=>{o.parent.getWorldQuaternion(Z.w);o.quaternion.premultiply(Z.w).premultiply(q).premultiply(Z.w.invert())};
  // 左手の向き: 剣の柄を持ったまま 柄のまわりに回し, 前腕とまっすぐに近い向きにする(手首を 折らない)。前腕のねじれも 合わせ直す
  Z.u||(Z.u=new THREE.Quaternion(),Z.v=new THREE.Quaternion(),Z.g=new THREE.Vector3(),Z.d=new THREE.Vector3(),Z.h=new THREE.Vector3(),Z.f=new THREE.Vector3(),Z.c=new THREE.Vector3(),Z.G=new THREE.Vector3());
  H.getWorldQuaternion(Z.q);H.getWorldPosition(Z.H);R.n.palmL.getWorldPosition(Z.p).lerp(R.n.fgL21.getWorldPosition(Z.m),.6).sub(Z.H);Z.g.copy(Z.p).applyQuaternion(Z.r.copy(Z.q).invert());Z.u.copy(Z.q);
  W.getWorldPosition(Z.G);Z.d.set(0,0,1).applyQuaternion(W.getWorldQuaternion(Z.r)).normalize();Z.G.addScaledVector(Z.d,-.10);
  A.getWorldPosition(Z.S);const H0=Z.m.copy(Z.H),rest=Z.rest||(Z.rest=H.position.clone().normalize());
  for(let it=0;it<3;it++){
    F.getWorldPosition(Z.E);H.getWorldPosition(Z.H);Z.f.copy(Z.H).sub(Z.E).normalize();Z.h.copy(rest).applyQuaternion(Z.u);
    Z.a.copy(Z.f).addScaledVector(Z.d,-Z.f.dot(Z.d));Z.b.copy(Z.h).addScaledVector(Z.d,-Z.h.dot(Z.d));if(Z.a.length()>.12&&Z.b.length()>.12){Z.a.normalize();Z.b.normalize();Z.u.premultiply(Z.r.setFromAxisAngle(Z.d,Math.atan2(Z.c.crossVectors(Z.b,Z.a).dot(Z.d),Z.b.dot(Z.a))))}
    if(it===2){Z.h.copy(rest).applyQuaternion(Z.u);const m=Math.acos(cl(Z.h.dot(Z.f),-1,1)),de=cl((m/D-26)*.88,0,38)*D;if(de>1e-3&&Z.c.crossVectors(Z.h,Z.f).length()>1e-3)Z.u.premultiply(Z.r.setFromAxisAngle(Z.c.normalize(),de))}
    Z.v.copy(Z.q).slerp(Z.u,w);Z.T.copy(Z.G).sub(Z.p.copy(Z.g).applyQuaternion(Z.v));Z.T.lerp(H0,1-w);
    const l1=Z.a.copy(Z.E).sub(Z.S).length(),l2=Z.b.copy(Z.H).sub(Z.E).length(),lim=(l1+l2)*.992;Z.a.copy(Z.T).sub(Z.S);let d=Z.a.length();if(d>lim){Z.T.copy(Z.S).addScaledVector(Z.a,lim/d);d=lim}
    const d0=Z.b.copy(Z.H).sub(Z.S).length(),fn=x=>Math.acos(cl((l1*l1+l2*l2-x*x)/(2*l1*l2),-1,1));Z.a.copy(Z.E).sub(Z.S);Z.b.copy(Z.H).sub(Z.E);Z.a.cross(Z.b);if(Z.a.length()>1e-5){turn(F,Z.r.setFromAxisAngle(Z.a.normalize(),fn(d0)-fn(d)));A.updateMatrixWorld(true)}
    H.getWorldPosition(Z.H);turn(A,Z.r.setFromUnitVectors(Z.a.copy(Z.H).sub(Z.S).normalize(),Z.b.copy(Z.T).sub(Z.S).normalize()));A.updateMatrixWorld(true)}
  // 前腕: 曲げだけの向き + 手のひねりの6割
  Z.a.copy(rest).applyQuaternion(F.quaternion);Z.r.setFromUnitVectors(rest,Z.a);A.getWorldQuaternion(Z.w).multiply(Z.r).invert().multiply(Z.v);{let t=2*Math.atan2(Z.w.x*rest.x+Z.w.y*rest.y+Z.w.z*rest.z,Z.w.w);t-=Math.round((t-(Z.t0||0)*.5)/(2*PI))*2*PI;Z.t0=t;if(globalThis.TKD)R._ryt=t/D;Z.r.multiply(Z.w.setFromAxisAngle(rest,t*.6))}
  F.quaternion.slerp(Z.r,w);F.updateMatrixWorld(true);F.getWorldQuaternion(Z.w).invert();H.quaternion.copy(Z.w.multiply(Z.v));H.updateMatrixWorld(true)}
// ガードの左手(47章): 手のひらを 剣の腹(杖の裏)に 前向きに当て, 指は上。前は 手のひらが 横を向いていて 前腕が人の範囲より ねじれていた
function oshite(R,dt){
  if(!R.n.palmL||!R.n.fgL41||!R.n.weaponR)return;const Z=R._os||(R._os=(()=>{const o={w:0};for(const k of 'SEHTpdfhtxabcv')o[k]=new THREE.Vector3();for(const k of ['q','r','P','W','m'])o[k]=new THREE.Quaternion();o.M=new THREE.Matrix4();return o})());
  Z.w+=((R.name==='guard'?1:0)-Z.w)*(1-Math.exp(-dt*(R.name==='guard'?16:12)));const w=sm(Z.w);if(w<.01)return;
  const A=R.n.armL,F=R.n.foreL,H=R.n.handL,W=R.n.weaponR,G=R.k.root.parent;A.updateWorldMatrix(true,true);W.updateWorldMatrix(true,false);const turn=(o,q)=>{o.parent.getWorldQuaternion(Z.P);o.quaternion.premultiply(Z.P).premultiply(q).premultiply(Z.P.invert())};
  // 剣を 体の方へ引きよせる(手本: モンハンの大剣・FF7リバースのクラウド。ひじを曲げて 剣の後ろへ かくれる)
  {const pb=globalThis.OSD||(R.k.grip==='sword'?[.08,.035]:[.07,.03]),A=R.n.armR,F=R.n.foreR,H=R.n.handR;A.updateWorldMatrix(true,true);Z.f.set(0,0,1).applyQuaternion(G.getWorldQuaternion(Z.q));A.getWorldPosition(Z.S);F.getWorldPosition(Z.E);H.getWorldPosition(Z.H);H.getWorldQuaternion(Z.q);Z.T.copy(Z.H).addScaledVector(Z.f,-pb[0]*w);Z.T.y+=pb[1]*w;
    const l1=Z.a.copy(Z.E).sub(Z.S).length(),l2=Z.b.copy(Z.H).sub(Z.E).length();Z.c.copy(Z.T).sub(Z.S);const L=cl(Z.c.length(),Math.abs(l1-l2)+.02,(l1+l2)*.99);Z.c.normalize();const x=(l1*l1+L*L-l2*l2)/(2*L);Z.b.copy(Z.a).addScaledVector(Z.c,-Z.a.dot(Z.c));if(Z.b.length()<1e-4)Z.b.set(0,-1,0);Z.b.normalize();
    Z.v.copy(Z.S).addScaledVector(Z.c,x).addScaledVector(Z.b,Math.sqrt(Math.max(0,l1*l1-x*x)));turn(A,Z.r.setFromUnitVectors(Z.a.normalize(),Z.b.copy(Z.v).sub(Z.S).normalize()));A.updateMatrixWorld(true);F.getWorldPosition(Z.E);H.getWorldPosition(Z.H);
    turn(F,Z.r.setFromUnitVectors(Z.a.copy(Z.H).sub(Z.E).normalize(),Z.b.copy(Z.S).addScaledVector(Z.c,L).sub(Z.E).normalize()));F.updateMatrixWorld(true);F.getWorldQuaternion(Z.P).invert();H.quaternion.copy(Z.P.multiply(Z.q));H.updateMatrixWorld(true)}
  W.getWorldQuaternion(Z.W);Z.d.set(0,0,1).applyQuaternion(Z.W);Z.f.set(0,0,1).applyQuaternion(G.getWorldQuaternion(Z.q));Z.x.copy(Z.f).addScaledVector(Z.d,-Z.f.dot(Z.d)).normalize();   // 前向き
  if(R.k.grip==='sword'){Z.b.set(1,0,0).applyQuaternion(Z.W);if(Z.b.dot(Z.f)<0)Z.b.negate();Z.x.lerp(Z.b,.85).normalize()}
  Z.t.set(0,1,0);Z.t.addScaledVector(Z.x,-Z.t.dot(Z.x)).normalize();Z.t.applyAxisAngle(Z.x,(globalThis.OSA??(R.k.grip==='sword'?-35:0))*D);   // 指の向き(上。剣は 少し かたむけて 前腕とそろえる)
  // 今の手: 指 h, 手のひら c → 目標へ回す
  A.getWorldPosition(Z.S);F.getWorldPosition(Z.E);H.getWorldPosition(Z.H);H.getWorldQuaternion(Z.q);R.n.palmL.getWorldPosition(Z.p);R.n.fgL11.getWorldPosition(Z.a);R.n.fgL41.getWorldPosition(Z.b);Z.v.copy(Z.a).add(Z.b).multiplyScalar(.5);Z.h.copy(Z.v).sub(Z.p).normalize();Z.b.sub(Z.a).negate();Z.b.addScaledVector(Z.h,-Z.b.dot(Z.h)).normalize();Z.c.crossVectors(Z.h,Z.b);Z.b.negate();
  Z.m.setFromRotationMatrix(Z.M.makeBasis(Z.b,Z.h,Z.c));Z.a.crossVectors(Z.t,Z.x);Z.r.setFromRotationMatrix(Z.M.makeBasis(Z.a,Z.t,Z.x));Z.r.multiply(Z.m.invert());   // 今→目標
  Z.r.slerp(Z.m.identity(),1-w);Z.v.lerp(Z.p,.45).sub(Z.H).applyQuaternion(Z.r);   // 手首→手のひらの真ん中
  W.getWorldPosition(Z.T);const l0=Z.a.copy(Z.H).sub(Z.T).dot(Z.d),l=l0+((globalThis.OSC??(R.k.grip==='sword'?.25:.34))-l0)*w;Z.T.addScaledVector(Z.d,l).addScaledVector(Z.x,-(globalThis.OSB??.045)).sub(Z.v);Z.T.lerp(Z.H,1-w);Z.q.premultiply(Z.r);
  const l1=Z.a.copy(Z.E).sub(Z.S).length(),l2=Z.b.copy(Z.H).sub(Z.E).length();Z.c.copy(Z.T).sub(Z.S);const L=cl(Z.c.length(),Math.abs(l1-l2)+.02,(l1+l2)*.99);Z.c.normalize();const x=(l1*l1+L*L-l2*l2)/(2*L);Z.b.copy(Z.a).addScaledVector(Z.c,-Z.a.dot(Z.c));if(Z.b.length()<1e-4)Z.b.set(0,-1,0);Z.b.normalize();
  Z.p.set(0,-1,0);Z.p.addScaledVector(Z.c,-Z.p.dot(Z.c)).normalize().applyAxisAngle(Z.c,(globalThis.OSE??(R.k.grip==='sword'?55:20))*D);Z.b.lerp(Z.p,w);Z.b.addScaledVector(Z.c,-Z.b.dot(Z.c)).normalize();   // ひじは 曲げて下げる
  Z.v.copy(Z.S).addScaledVector(Z.c,x).addScaledVector(Z.b,Math.sqrt(Math.max(0,l1*l1-x*x)));turn(A,Z.r.setFromUnitVectors(Z.a.normalize(),Z.b.copy(Z.v).sub(Z.S).normalize()));A.updateMatrixWorld(true);F.getWorldPosition(Z.E);H.getWorldPosition(Z.H);
  turn(F,Z.r.setFromUnitVectors(Z.a.copy(Z.H).sub(Z.E).normalize(),Z.b.copy(Z.S).addScaledVector(Z.c,L).sub(Z.E).normalize()));F.updateMatrixWorld(true);F.getWorldQuaternion(Z.P).invert();H.quaternion.copy(Z.P.multiply(Z.q));H.updateMatrixWorld(true)}
// 人の腕(45章): 手と武器の場所・向きは 変えずに, ひじを 肩と手首を結ぶ線のまわりに回して, 前腕のねじれ・肩の回りを 人の動く範囲に入れる。範囲の中の時は 何もしない
const HB=[[0,-180],[12,-180],[20,-100],[60,-90],[90,-30],[164,-30],[173,-180]],HA=[[0,180],[12,180],[20,135],[150,135],[172,180]],hy_=(t,x)=>{let i=1;while(i<t.length-1&&x>t[i][0])i++;const a=t[i-1],b=t[i];return a[1]+(b[1]-a[1])*cl((x-a[0])/(b[0]-a[0]),0,1)};
// 足首(45章): 浮いている足が 人(約20度)より強く そり返る時は, つま先を下げる(けり足の形)
function ashikubi(R){
  const Z=R._ak||(R._ak={A:new THREE.Vector3(),K:new THREE.Vector3(),f:new THREE.Vector3(),c:new THREE.Vector3(),t:new THREE.Vector3(),q:new THREE.Quaternion(),r:new THREE.Quaternion(),w:new THREE.Quaternion()});if(/^(down|lie|dead)/.test(R.name))return;
  for(const S of 'LR'){const F=R.n['foot'+S],N=R.n['shin'+S];F.getWorldPosition(Z.A);const w=sm((Z.A.y-.15)/.07);if(w<=0)continue;N.getWorldPosition(Z.K);F.getWorldQuaternion(Z.q).multiply(Z.r.copy(R.k.q['foot'+S].q).invert());Z.f.set(0,0,1).applyQuaternion(Z.q);Z.K.sub(Z.A).negate().normalize();
    const an=PI/2-Math.acos(cl(Z.f.dot(Z.K),-1,1));let d=(-24*D-an)*w;if(d<=.01)continue;d=d<.12?d*d/.24+.0:d-.06;Z.c.crossVectors(Z.f,Z.K);if(Z.c.length()<1e-3)continue;Z.c.normalize();Z.t.set(0,-SOLE,BALL).applyQuaternion(Z.q);
    for(let i=0;i<8&&Z.A.y+Z.f.copy(Z.t).applyAxisAngle(Z.c,d).y<.004;i++)d*=.75;
    F.parent.getWorldQuaternion(Z.w);F.quaternion.premultiply(Z.w).premultiply(Z.r.setFromAxisAngle(Z.c,d)).premultiply(Z.w.invert());F.updateMatrixWorld(true)}}
function hito(R,dt){
  if(!R.n.palmL||!R.n.fgL41||!R.n.up)return;const Z=R._hi||(R._hi=(()=>{const o={L:{a:0,on:0,t:0},R:{a:0,on:0,t:0}};for(const k of 'SEHpnuvdefhtcxyz')o[k]=new THREE.Vector3();for(const k of ['q','w','r','C','F'])o[k]=new THREE.Quaternion();return o})());
  R.n.up.getWorldQuaternion(Z.C);Z.C.multiply(Z.F.copy(R.k.q.up.q).invert()).invert();   // 胸から見た向き
  for(const S of 'LR'){const s=S==='L'?1:-1,A=R.n['arm'+S],F=R.n['fore'+S],H=R.n['hand'+S],M=Z[S];A.updateWorldMatrix(false,true);
    A.getWorldPosition(Z.S);F.getWorldPosition(Z.E);H.getWorldPosition(Z.H);R.n['palm'+S].getWorldPosition(Z.p);R.n['fg'+S+'11'].getWorldPosition(Z.u);R.n['fg'+S+'41'].getWorldPosition(Z.v);
    const l1=Z.d.copy(Z.E).sub(Z.S).length();Z.e.copy(Z.H).sub(Z.E);const l2=Z.e.length();Z.d.divideScalar(l1);Z.e.divideScalar(l2);const el=Math.acos(cl(Z.d.dot(Z.e),-1,1));
    Z.n.copy(Z.H).sub(Z.S).normalize().applyQuaternion(Z.C);Z.t.copy(Z.u).sub(Z.v);Z.h.copy(Z.u).add(Z.v).multiplyScalar(.5).sub(Z.p).normalize();Z.t.addScaledVector(Z.h,-Z.t.dot(Z.h)).normalize();
    for(const k of 'deht')Z[k].applyQuaternion(Z.C);const d0=Z.x.copy(Z.d),e0=Z.y.copy(Z.e),D0=[d0.x,d0.y,d0.z,e0.x,e0.y,e0.z];
    Z.S.sub(R.n.up.getWorldPosition(Z.p)).applyQuaternion(Z.C);
    // 角度 a だけ ひじを回した時の [前腕のねじれ, 人の範囲からの はみ出し]
    const see=a=>{const d=Z.d.set(D0[0],D0[1],D0[2]).applyAxisAngle(Z.n,a),e=Z.e.set(D0[3],D0[4],D0[5]).applyAxisAngle(Z.n,a);Z.c.crossVectors(d,e).normalize();const f=Z.f.crossVectors(Z.c,e).normalize(),t=Z.z.copy(Z.t).applyQuaternion(Z.r.setFromUnitVectors(Z.h,e)),tw=Math.atan2(Z.p.crossVectors(f,t).dot(e),f.dot(t))*s;
      let x=Math.max(0,Math.abs(tw)/D-72)/14;x=x*x;const dv=Math.asin(cl(Z.h.dot(t),-1,1))/D,fx=Math.asin(cl(Z.p.crossVectors(t,e).dot(Z.h)*s,-1,1))/D;x+=(Math.max(0,dv-22,-40-dv)/14)**2+(Math.max(0,fx-62,-78-fx)/14)**2;   // 前腕のねじれ, 手首の横と前後
      const up=Math.atan2(Math.hypot(d.x,d.z),-d.y)/D;
      if(up>20){let h=Math.atan2(d.z,s*d.x)/D;const lo=hy_(HB,up),hi=hy_(HA,up),k=Math.sin(up*D);let o=Math.max(lo-h,h-hi,0);if(o>0)o=Math.min(o,h<0?Math.max(0,h+360-hi):Math.max(0,lo-(h-360)));x+=(o*k/12)**2}
      Z.f.copy(e).addScaledVector(d,-e.dot(d)).normalize();Z.f.applyQuaternion(Z.r.setFromUnitVectors(Z.p.set(0,-1,0),d).invert());const u=Math.atan2(-s*Z.f.x,Z.f.z)/D;x+=(Math.max(0,Math.abs(u)-85)/14)**2*Math.min(1,el/.6);   // 上腕の回り
      const ex=Z.S.x+d.x*l1,ez=Z.S.z+d.z*l1,ey=Z.S.y+d.y*l1,b=Math.hypot(ex/.17,ez/.14);if(ey<.16&&b<1)x+=((1-b)*5)**2;                                       // 胴の中へ入れない
      return [tw,x]};
    const t0=see(0),lie=/^(down|lie|dead|blow|roll|kneel)/.test(R.name),T2=2*PI;let g=Math.round(M.a/T2)*T2,best=t0[1];
    // えらぶ: はみ出し + 元の形からの離れ(ひじが伸びている時は 離れても見た目は同じなので 軽く) + 今の角度からの遠さ(ぐるっと回らない方)
    const w0=cl(Math.sin(el)*1.3,.3,1),wd=w0*w0;if(best>.02&&!lie&&el>.05){const c0=M.a,co=a=>see(a)[1]+((a-Math.round(a/T2)*T2)/(70*D))**2*wd+((a-c0)/(80*D))**2*.8;best=co(g);const LM=globalThis.HITOF?1e9:118*D,z9=Math.round(c0/T2)*T2;for(let i=-12;i<=12;i++){const a=c0+i*15*D;if(Math.abs(a-z9)>LM)continue;const c=co(a);if(c<best){best=c;g=a}}for(let w=8*D;w>.012;w/=2)for(const a of [g-w,g+w]){if(Math.abs(a-z9)>LM)continue;const c=co(a);if(c<best){best=c;g=a}}}
    const dg=g-(M.g===undefined?g:M.g),gg=g+(Math.abs(dg)<60*D?dg*.8:0);M.g=g;   // 先読み: 目標が動いている速さの分だけ 先をねらう
    const wk=cl(Math.sin(el)*1.3,.3,1),k=1-Math.exp(-dt*40/wk),rt=1500*D*dt/cl(Math.sin(el)*1.3,.2,1),v=cl((gg-M.a)*k,-rt,rt);M.a=M.on?M.a+v:g;M.on=1;{const z=Math.round(M.a/T2)*T2;if(Math.abs(M.a-z)<.004&&Math.abs(g-z)<1e-6){M.a=0;continue}}
    const t1=see(M.a);let dw=t1[0]-t0[0];dw-=Math.round(dw/(2*PI))*2*PI;   // ねじれが 減った分だけ 前腕も もどす
    Z.n.applyQuaternion(Z.q.copy(Z.C).invert());H.getWorldQuaternion(Z.w);const turn=(o,q)=>{o.parent.getWorldQuaternion(Z.F);o.quaternion.premultiply(Z.F).premultiply(q).premultiply(Z.F.invert())};
    turn(A,Z.r.setFromAxisAngle(Z.n,M.a));A.updateMatrixWorld(true);F.getWorldPosition(Z.E);H.getWorldPosition(Z.H);turn(F,Z.r.setFromAxisAngle(Z.e.copy(Z.H).sub(Z.E).normalize(),dw*s*.6));F.updateMatrixWorld(true);
    F.getWorldQuaternion(Z.F).invert();H.quaternion.copy(Z.F.multiply(Z.w));H.updateMatrixWorld(true)}}
// 当てたあとの反動が始まる時刻(秒)
const HIT={k1:.206,k2:.182,k3:.246,k4:.345,k4h:.15,ct:.25,imC:.16,e1:.226,e2:.30,e3:.195,e4:.37,e1h:.12,e2h:.18,e4h:.2};
// 踏んばり: ポーズの F2=[腰の高さ, 左足の前後, 左足の横, 左かかと, 右足の前後, 右足の横, 右かかと] の場所に 両足を必ず置く(IK)。型(K)の中では時刻で つなぐ
function fumi(R,gr,dt){
  const P=R.set[R.name]||{},cp=R.clip;let f=null,a=1;
  const hopy=R.k.root.position.y>.02;if(gr&&!hopy&&cp&&P.K){const K=P.K.filter(k=>k[1].F2),t=cp.t;if(K.length){let i=0;while(i<K.length&&K[i][0]<t)i++;const last=K[K.length-1];if(i>=K.length){f=last[1].F2;a=1-sm((t-last[0])/Math.max(.01,cp.end-last[0]))}else if(i===0)f=K[0][1].F2;else if(K[i][0]-K[i-1][0]>.09&&P.K.some(k=>!k[1].F2&&k[0]>K[i-1][0]&&k[0]<K[i][0])){f=t-K[i-1][0]<K[i][0]-t?K[i-1][1].F2:K[i][1].F2}else{const u=sm((t-K[i-1][0])/(K[i][0]-K[i-1][0]));f=K[i][1].F2.map((v,e)=>K[i-1][1].F2[e]+(v-K[i-1][1].F2[e])*u)}}}
  else if(gr&&P.F2)f=P.F2;
  const Z=R._fu||(R._fu={w:0,f:null,H:new THREE.Vector3(),K:new THREE.Vector3(),A:new THREE.Vector3(),T:new THREE.Vector3(),a:new THREE.Vector3(),b:new THREE.Vector3(),q:new THREE.Quaternion(),w4:new THREE.Quaternion(),r:new THREE.Quaternion(),g:new THREE.Quaternion(),i:new THREE.Matrix4()});
  const to=f?a:0;if(cp&&f)Z.w=Math.min(to,Z.w+dt*(P.BL?1/P.BL:14));else Z.w+=(to-Z.w)*(1-Math.exp(-dt*(f?26:16)));
  if(f){if(!Z.f||Z.w<.05)Z.f=f.slice();else{const e=cp?1:1-Math.exp(-dt*26);for(let i=0;i<9;i++)Z.f[i]=(Z.f[i]||0)+((f[i]||0)-(Z.f[i]||0))*e}}
  const w=Z.w;if(w<.01||!Z.f||!gr)return;const v=Z.f,G=R.k.root.parent,h=R.n.hips;
  G.updateMatrixWorld(true);Z.i.copy(G.matrixWorld).invert();G.getWorldQuaternion(Z.g);Z.g.invert();
  const pos=(n,o)=>R.n[n].getWorldPosition(o).applyMatrix4(Z.i),turn=(o,q)=>{o.parent.getWorldQuaternion(Z.w4).premultiply(Z.g);o.quaternion.premultiply(Z.w4).premultiply(q).premultiply(Z.w4.invert())};
  pos('legR',Z.H);pos('legL',Z.K);h.position.y+=(v[0]-(Z.H.y+Z.K.y)/2)*w;G.updateMatrixWorld(true);
  for(const S of ['L','R']){const k=S==='L'?1:4,L=R.n['leg'+S],N=R.n['shin'+S],F=R.n['foot'+S],pt=v[k+2]*D,c=Math.cos(Math.max(0,pt)),z=Math.sin(Math.max(0,pt));
    pos('leg'+S,Z.H);pos('shin'+S,Z.K);pos('foot'+S,Z.A);
    Z.T.set((S==='L'?1:-1)*v[k+1],SOLE*c+BALL*z+(v[S==='L'?7:8]||0),v[k]+BALL*(1-c)+SOLE*z);const ry=R.k.root.rotation.y;if(ry)Z.T.applyAxisAngle(Z.up||(Z.up=new THREE.Vector3(0,1,0)),ry);Z.T.lerp(Z.A,1-w);
    const l1=Z.a.copy(Z.K).sub(Z.H).length(),l2=Z.b.copy(Z.A).sub(Z.K).length(),lim=(l1+l2)*.985;Z.a.copy(Z.T).sub(Z.H);let d=Z.a.length();if(d>lim){Z.T.copy(Z.H).addScaledVector(Z.a,lim/d);d=lim}
    const d0=Z.b.copy(Z.A).sub(Z.H).length(),fn=x=>Math.acos(cl((l1*l1+l2*l2-x*x)/(2*l1*l2),-1,1));
    Z.a.copy(Z.K).sub(Z.H);Z.b.copy(Z.A).sub(Z.K);Z.a.cross(Z.b);if(Z.a.length()<1e-4||Z.a.x<0)Z.a.set(1,0,0);turn(N,Z.r.setFromAxisAngle(Z.a.normalize(),fn(d0)-fn(d)));L.updateMatrixWorld(true);
    pos('foot'+S,Z.A);turn(L,Z.r.setFromUnitVectors(Z.a.copy(Z.A).sub(Z.H).normalize(),Z.b.copy(Z.T).sub(Z.H).normalize()));L.updateMatrixWorld(true);
    // 足の裏: 床に平ら + かかとの上がり。つま先は 少し外
    const q0=Z.f0||(Z.f0={});F.getWorldQuaternion(Z.q).premultiply(Z.g);const e=new THREE.Euler(pt,(S==='L'?1:-1)*.16+(S==='R'?v[4]<-.2?-.35:0:v[1]<-.45?.35:0)+ry,0,'YXZ');
    Z.r.setFromEuler(e).multiply(R.k.fq?.[S]||(R.k.fq||(R.k.fq={}),R.k.fq[S]=flat(R,S)));Z.q.slerp(Z.r,w);F.parent.getWorldQuaternion(Z.w4).premultiply(Z.g).invert();F.quaternion.copy(Z.w4.multiply(Z.q));L.updateMatrixWorld(true)}
}
// 立ち姿の足の向き(床に平ら)を 骨の初めの形から取る
function flat(R,S){const q=new THREE.Quaternion();let c=R.n['foot'+S];const L=[];while(c&&c!==R.k.root.parent){L.unshift(c);c=c.parent}
  for(const o of L){const n=Object.keys(R.n).find(k=>R.n[k]===o),Q=n&&R.k.q&&R.k.q[n];q.multiply(Q&&R.j[n]?Q.p.clone().multiply(Q.q):o===R.k.root?new THREE.Quaternion():o.quaternion)}return q}
// 動きの変わり目: 形が変わった瞬間に 前の形とのずれを覚えて, 約0.13秒で消す(慣性でつなぐ)。手足が1コマでとばない
const KT=.13;
function kansei(R,gr,dt){
  const c=R._ks||(R._ks={o:Object.keys(R.j).filter(n=>R.n[n]&&n!=='weaponR'&&!n.startsWith('fg')).map(n=>({b:R.n[n],p:new THREE.Quaternion(),d:new THREE.Quaternion()})),hp:new THREE.Vector3(),hd:new THREE.Vector3(),t:9,q:new THREE.Quaternion(),I:new THREE.Quaternion()}),cp=R.clip||null,h=R.n.hips;
  c.m||(c.m=Object.fromEntries(Object.keys(R.j).filter(n=>/^(leg|shin|foot)/.test(n)).map(n=>[n,c.o.find(o=>o.b===R.n[n])])));const ev=c.on&&(c.n!==R.name||c.g!==gr||c.c!==cp)&&(R.rate<99||R.name==='land'||R.name==='idle'||R.name==='run');c.n=R.name;c.g=gr;c.c=cp;
  if(ev){c.t=0;c.KT=R.qx>0&&!/^(roll|dodge)/.test(R.name)?(/^(run|idle)$/.test(R.name)?.24:.2):KT;for(const o of c.o)o.d.copy(o.p).multiply(c.q.copy(o.b.quaternion).invert());c.hd.copy(c.hp).sub(h.position)}
  c.t+=dt;const kt=c.KT||KT,w=c.t<kt?(1-c.t/kt)**2:0;
  if(w>0){for(const o of c.o)o.b.quaternion.premultiply(c.q.copy(c.I).slerp(o.d,w));h.position.addScaledVector(c.hd,w)}
  if(c.on&&/^(land|idle|run|fall|jump|stop)$/.test(R.name)&&!cp)for(const o of c.o){const m=.52,a=o.p.angleTo(o.b.quaternion);if(a>m&&a<2.9)o.b.quaternion.copy(c.q.copy(o.p).slerp(o.b.quaternion,m/a))}
  if(c.on&&cp)for(const n of ['legR','legL','shinR','shinL','footR','footL']){const o=c.m[n];if(!o)continue;const a=o.p.angleTo(o.b.quaternion);if(a>.79)o.b.quaternion.copy(c.q.copy(o.p).slerp(o.b.quaternion,.79/a))}   // 型の脚: 1コマ45度まで
  for(const o of c.o)o.p.copy(o.b.quaternion);c.hp.copy(h.position);c.on=1}
function ashi(R,add,k){   // 腰の位置が決まったあとで, 足首の目標へ 脚を2本の骨の計算(IK)で合わせる
  const m=ASHI(),J=R.set.run.spr===2,G=R.k.root.parent,Z=R._ik||(R._ik={H:new THREE.Vector3(),K:new THREE.Vector3(),A:new THREE.Vector3(),T:new THREE.Vector3(),a:new THREE.Vector3(),b:new THREE.Vector3(),q:new THREE.Quaternion(),w:new THREE.Quaternion(),f:new THREE.Quaternion(),g:new THREE.Quaternion(),i:new THREE.Matrix4()});
  const D1=Math.PI*2/1.42,P=(globalThis.ASP||ASPD)[m===1?0:1][J?1:0],W=P[0]/D1,IN=P[1],OUT=P[2],zs=P[3],kz=P[4],PT=P[5],SO=P[6];   // D1: 1周期で進む長さ, W: 接地の長さ(1周期の割合)
  G.updateMatrixWorld(true);Z.i.copy(G.matrixWorld).invert();G.getWorldQuaternion(Z.g);
  const pos=(n,v)=>R.n[n].getWorldPosition(v).applyMatrix4(Z.i);
  const turn=(o,q)=>{o.parent.getWorldQuaternion(Z.w);Z.w.premultiply(Z.q.copy(Z.g).invert());o.quaternion.premultiply(Z.w).premultiply(q).premultiply(Z.w.invert())};   // 体の座標で q だけ回す
  const rq=new THREE.Quaternion();
  for(const S of ['R','L']){
    let u=R.ph/(Math.PI*2)+(S==='R'?0:.5);u=((u+.5)%1+1)%1-.5;   // 0=着地, -.5〜.5
    const L=R.n['leg'+S],N=R.n['shin'+S],F=R.n['foot'+S];pos('leg'+S,Z.H);pos('shin'+S,Z.K);pos('foot'+S,Z.A);Z.T.copy(Z.A);
    const w=(u<0?sm(1+u/IN):u<W?1:sm(1-(u-W)/OUT))*k;let pt=0;const pc=(add.LW?.['leg'+S]||0)+(add['shin'+S]||0)+(R.j['foot'+S].f?.[0]||0);
    if(w<=0)continue;
    {const x=cl(u/W,-.6,1.6),z=zs-x*W*D1*kz;pt=PT*sm((x-.3)/.7);const c=Math.cos(pt*D),s=Math.sin(pt*D);
      Z.T.y+=(SOLE*c+BALL*s-Z.A.y)*w;Z.T.z+=(z-BALL*c+SOLE*s-Z.A.z)*w}
    const l1=Z.a.copy(Z.K).sub(Z.H).length(),l2=Z.b.copy(Z.A).sub(Z.K).length(),full=l1+l2,lim=full*.995,so=full*SO;
    {const v=Z.a.copy(Z.T).sub(Z.H),d=v.length(),q=d>so?so+(lim-so)*(1-Math.exp(-(d-so)/(lim-so))):d;   // のびきる手前から なめらかに止める(ひざが急にのびない)
      if(q<d){const h=v.y,r=Math.hypot(v.x,v.z),e=q*q-h*h;if(e>0&&r>1e-4){const f=Math.sqrt(e)/r;Z.T.x=Z.H.x+v.x*f;Z.T.z=Z.H.z+v.z*f}else Z.T.copy(Z.H).add(v.setLength(q))}}
    F.getWorldQuaternion(Z.f);Z.f.premultiply(Z.q.copy(Z.g).invert());
    // ひざの角度
    const d=Z.a.copy(Z.T).sub(Z.H).length(),c1=cl((l1*l1+l2*l2-d*d)/(2*l1*l2),-1,1),d0=Z.b.copy(Z.A).sub(Z.H).length(),c0=cl((l1*l1+l2*l2-d0*d0)/(2*l1*l2),-1,1),dk=Math.acos(c0)-Math.acos(c1);
    Z.a.copy(Z.K).sub(Z.H);Z.b.copy(Z.A).sub(Z.K);Z.a.cross(Z.b);if(Z.a.length()<1e-4||Z.a.x<0&&Math.abs(Z.a.x)>.5*Z.a.length())Z.a.set(1,0,0);Z.a.normalize();
    turn(N,rq.setFromAxisAngle(Z.a,dk));L.updateMatrixWorld(true);
    pos('foot'+S,Z.A);Z.a.copy(Z.A).sub(Z.H).normalize();Z.b.copy(Z.T).sub(Z.H).normalize();turn(L,rq.setFromUnitVectors(Z.a,Z.b));L.updateMatrixWorld(true);
    // 足首: 向きをもどし, かかとの上がりをつける
    Z.f.premultiply(rq.setFromAxisAngle(Z.a.set(1,0,0),(pt-pc)*D*w));
    F.parent.getWorldQuaternion(Z.w);Z.w.premultiply(Z.q.copy(Z.g).invert()).invert();F.quaternion.copy(Z.w.multiply(Z.f));L.updateMatrixWorld(true)}
}
const toe=u=>{const t=((u%1)+1)%1*18;let i=0;while(TOE[i+1][0]<t)i++;const a=TOE[i],b=TOE[i+1],x=(t-a[0])/(b[0]-a[0]);return[a[1]+(b[1]-a[1])*x,a[2]+(b[2]-a[2])*x]};
export class Rig{
  constructor(k,set){this.k=k;this.n=k.nodes;this.set=set;this.bi=set!==BEAST&&set!==BIRD;this.girl=!!k.q;this.j={};this.rest={};this.y=0;this.yt=0;this.rate=10;this.t=Math.random()*9;this.spin=0;this.gy=0;this.tw=0;this.lv=0;this.roll=0;this.tq=new THREE.Quaternion();this.te=new THREE.Euler();this.tv=new THREE.Vector3();
    for(const n in this.n){const o=this.n[n];if(o.isMesh&&!o.name||k.q&&/^(weapon|fg|palm)/.test(n))continue;this.rest[n]=k.q?((k.rest0||(k.rest0={}))[n]||(k.rest0[n]=o.position.clone())).clone():o.position.clone();const m=n.match(/^(hips|chest|up$|arm|fore|hand|head|leg|shin|neck|tail)/);this.j[n]={c:[0,0,0],v:[0,0,0],t:[0,0,0],w:m?LAG[m[1]]:1,ch:n.match(/^(cape|scarf|rib[RL]|tail|hair)(\d)$/),s:[0,0],sv:[0,0]}}
    if(this.girl){if(k.base){this.wb=k.base.wb;this.ft=k.base.ft}else{k.root.updateMatrixWorld(true);this.wb=k.nodes.weaponR&&k.nodes.weaponR.quaternion.clone();this.ft=[];for(const f of ['shinR','shinL','hips']){const o=this.n[f];if(o){const w=o.getWorldPosition(new THREE.Vector3());w.y-=f==='hips'?.13:.055;w.z-=f==='hips'?0:.0;this.ft.push([o,null,f==='hips'?.13:.055])}}for(const f of ['footR','footL']){const o=this.n[f];if(!o)continue;const w=o.getWorldPosition(new THREE.Vector3());for(const z of [-.05,.13])this.ft.push([o,o.worldToLocal(new THREE.Vector3(w.x,0,w.z+z))])};k.base={wb:this.wb,ft:this.ft}}}
    this.hand=this.girl?(k.hands||(k.hands=hands(this,k))):null;this.pose('idle',99)}
  pose(name,rate=10){this.name=name;this.sq=(this.sq||0)+1;const p=this.set[name]||this.set.idle,q=this.set.idle;this.rate=rate;this.clip=null;
    if(p.K&&this.girl){const K=p.K,jn=new Set();for(const [,o] of K)for(const n in o)if(this.j[n])jn.add(n);const q4=v=>new THREE.Quaternion().setFromEuler(new THREE.Euler((v[0]||0)*D,(v[1]||0)*D,(v[2]||0)*D)),T=[0,...K.map(k=>k[0])],J={};
      for(const n of jn){const L=[q4(this.j[n].c)];for(const [,o] of K){const e=q4(o[n]||q[n]||[0,0,0]);if(o.B)e.slerp(q4(q[n]||[0,0,0]),o.B);L.push(e)}for(let i=1;i<L.length;i++)if(L[i].dot(L[i-1])<0)L[i].set(-L[i].x,-L[i].y,-L[i].z,-L[i].w);J[n]=L.map(e=>e.toArray())}
      const S={mx:[this.mo?.[0]||0],mz:[this.mo?.[1]||0],G:[this.gs||0],R:[this.rs||0],F:[this.fl||0]};if(p.Z)S.Q=[this.zq?this.zq.slice():[0,this.rest.hips.y+(this.gy||0),this.rest.hips.z+(this.mo?.[1]||0),this.rest.hips.x+(this.mo?.[0]||0)],...K.map(k=>k[1].Q)];for(const [,o] of K){const B1=1-(o.B||0);S.mx.push((o.M?.[0]||0)*B1);S.mz.push((o.M?.[1]||0)*B1);S.G.push((o.G||0)*B1+(q.G||0)*(1-B1));let r=(o.R||0)*D;const l=S.R[S.R.length-1];while(r-l>Math.PI/2)r-=Math.PI;while(r-l<-Math.PI/2)r+=Math.PI;S.R.push(r);S.F.push((o.F||0)*D)}
      this.clip={T,J,S,t:0,end:T[T.length-1],BL:p.BL||0};if(p.BL)for(const n in J)J[n][0]=J[n][0].slice()}
    for(const n in this.j){const v=p[n]||(name!=='idle'&&q[n])||0;const t=this.j[n].t;t[0]=v?v[0]:0;t[1]=v?v[1]||0:0;t[2]=v?v[2]||0:0;if(rate>=99){const j=this.j[n];for(let i=0;i<3;i++){j.c[i]=t[i];j.v[i]=0}}}
    this.yt=p.Y||0;this.twt=p.T||0;this.gt=p.G||0;this.rt=(p.R||0)*D;this.mt=p.M||[0,0];this.cl=p.C?p.C.slice():null;this.ct=0;this.nx=p.N?{...p.N}:null}
  update(dt,{speed=0,air=0,free=true,look=null,vel=null,turn=0,ground=false}={}){
    if(this.nx&&(this.nx.t-=dt)<=0){const q=this.nx;this.pose(q.n,q.r||10)}   // 振り抜き→戻し を自動でつなぐ
    if(this.cl){this.ct+=dt;while(this.cl.length&&this.ct>=this.cl[0][0]){const [d,r,o]=this.cl.shift();this.ct-=d;this.rate=r;for(const n in o){if(n==='M')this.mt=o.M;else if(n==='G')this.gt=o.G;else if(n==='T')this.twt=o.T;else if(n==='Y')this.yt=o.Y;else if(this.j[n]){const t=this.j[n].t,v=o[n];t[0]=v[0];t[1]=v[1]||0;t[2]=v[2]||0}}}}
    this.mo=this.mo||[0,0];for(const i of [0,1])this.mo[i]+=((this.mt?.[i]||0)-this.mo[i])*Math.min(1,dt*this.rate*.8);
    this.t+=dt;const T=this.t,a=1-Math.exp(-this.rate*dt),add={},G=this.girl;
    if(free&&speed>.5){
      const SP=this.name==='run'&&this.set.run?.spr||0;this.ph=(this.ph||0)+dt*Math.min(speed,14)*(SP?1.42:this.bi?1.3:1.1);const s=Math.sin(this.ph),c=Math.cos(this.ph),k=Math.min(1,speed/6)*(G&&this.name==='land'?0:1);
      if(this.bi){ // 前へ振り出す脚で膝を畳み、着地で伸ばす。腰と肩は逆にひねる
        const f0=Math.floor(this.ph/Math.PI-(SP?0:.62));if(f0!==this.fs){this.fs=f0;this.step=1}
        const kn=x=>{if(SP){x=x-Math.PI*2*Math.floor((x+Math.PI)/(Math.PI*2));return 12+116*Math.pow(Math.max(0,Math.cos((x-.5)*.8)),1.2)}return 17+Math.pow(Math.max(0,Math.cos(x+.45)),1.3)*88+Math.max(0,Math.sin(x-2.4))*10};
        const la=SP?63:G?39:46;add.legR=(-s*la-11)*k;add.legL=(s*la-11)*k;   // SP: 短距離走のフォーム
        add.shinR=kn(this.ph)*k;add.shinL=kn(this.ph+Math.PI)*k;const sb=this.set.stub;if(sb){for(const n of ['legR','legL','shinR','shinL'])add[n]*=sb}
        if(SP===2){
          const u=this.ph/(Math.PI*2),H=this.j.hips.c[0],leg=(S,o)=>{const q=dash(u+o);if(q[0]<0)q[0]*=.8;add['leg'+S]=(-q[0]-H)*k;(add.LW||(add.LW={}))['leg'+S]=-q[0]*k;add['shin'+S]=q[1]*k};leg('R',0);leg('L',.5);
          const w=p=>Math.cos((u-p)*Math.PI*2),A=w(.92),h=((u*2)%1+1)%1,b=Math.cos((h-.28)*Math.PI*2),fly=h>.74?Math.sin((h-.74)/.26*Math.PI):0;   // A: 右ひざが前(+1)。肩は腰と逆へ, 少し遅れてひねる
          const B=w(.96);add.hipsy=A*10*k;add.hipsz=(-A*4)*k;add.chesty=-B*11*k;add.upy=-B*10*k;add.heady=B*11*k;add.chestz=B*3*k;add.upz=B*4*k;add.chest=b*3*k;add.up=b*5*k;add.head=-b*5*k;add.Y=fly*.10*k;add.Y=0;add.hip=.775+RUNH[1]*Math.cos((h-.80)*Math.PI*2);
          const q=-w(1.0),x=[SR.a,SR.b,SR.c],N=['armR','foreR','handR','armL','foreL','handL'];for(let i=0;i<6;i++)for(let e=0;e<3;e++){const [l,m,r]=x.map(v=>v[i*3+e]);add[N[i]+['','y','z'][e]]=((r-l)/2*q+((r+l)/2-m)*q*q)*k}
          add.sp=1}
        else if(SP){ // 参考動画から測った1周: 着地→沈む→蹴る→浮く→足を下ろす
          const u=this.ph/(Math.PI*2),H=this.j.hips.c[0],leg=(S,o)=>{const q=dash(u+o);add['leg'+S]=(-q[0]-H)*k;(add.LW||(add.LW={}))['leg'+S]=-q[0]*k;add['shin'+S]=q[1]*k};leg('R',0);leg('L',.5);
          const w=p=>Math.cos((u-p)*Math.PI*2),A=w(.85),B=w(.88),L=w(.93),h=((u*2)%1+1)%1,fly=h>.58?Math.sin((h-.58)/.42*Math.PI):0,b=Math.cos((h-.2)*Math.PI*2);   // A: 右ひざが前(+1)。胸は腰と逆へひねる
          add.hipsy=A*16*k;add.hipsz=-A*DZ[0]*k;add.chesty=-B*14*k;add.upy=-B*12*k;add.chestz=A*DZ[1]*k;add.upz=A*DZ[2]*k;add.chest=b*5*k;add.up=b*10*k;add.head=-b*10*k;
          add.legRz=add.legLz=A*DZ[0]*k;add.armLz=-A*9*k;
          add.armL=(-A*80-32)*k;add.foreL=(-A*10)*k;add.handL=Math.sin(this.ph-.9)*8*k;   // 左腕: あごの前から腰の後ろまで
          const N=['armR','foreR','handR'];for(let i=0;i<3;i++)for(let e=0;e<3;e++){const [l,m,r]=DAR.map(v=>v[i*3+e]);add[N[i]+['','y','z'][e]]=((r-l)/2*B+((r+l)/2-m)*B*B)*k}   // 剣の腕: 右下へ伸ばし, 剣は腕の延長。体のひねりを打ち消してほとんど振らない
          add.armR+=(-b*15-Math.cos((h-.2)*Math.PI*2)*4)*k;   // 剣は重いので, 体の上下に少し遅れてふわっとついてくる
          add.hip=RUNH[0]+RUNH[1]*Math.cos((h-.80)*Math.PI*2);add.sp=1}
        else{add.hipsy=s*9*k;add.hipsz=(SP?c*3+1.5:c*3)*k;add.legRz=add.legLz=-c*3*k;add.chesty=-s*19*k;add.chestz=-c*2.5*k;add.chest=Math.cos(this.ph*2)*2.2*k;add.armL=-s*(SP?66:44)*k;add.foreL=(SP?-s*20:-Math.max(0,s)*26)*k;const sl=SP?Math.sin(this.ph-.4):s;add.armR=(SP?sl*27:s*(G?12:16))*k;add.foreR=(SP?sl*9:-Math.max(0,-s)*14)*k;add.Y=(SP?Math.pow(Math.abs(s),1.4)*.17:Math.abs(s)*.05)*k-(G?0:.03);if(G){add.handR=(SP?Math.sin(this.ph-.9)*-9:Math.sin(this.ph*2-.8)*5)*k;add.handL=Math.sin(this.ph-.9)*12*k;add.head=Math.cos(this.ph*2-.5)*-1.8*k;add.headz=-c*2*k}}}
      else if(this.set===BEAST){add.legFR=s*42*k;add.legFL=-s*42*k;add.legBR=-s*42*k;add.legBL=s*42*k;add.shinFR=Math.max(0,-c)*46*k;add.shinFL=Math.max(0,c)*46*k;add.shinBR=-Math.max(0,c)*30*k;add.shinBL=-Math.max(0,-c)*30*k;add.hips=Math.sin(this.ph*2)*3*k;add.neck=-Math.sin(this.ph*2-.6)*5*k;add.Y=Math.abs(c)*.05*k}
    }
    if(this.set===BIRD){const f=Math.sin(T*(this.flap||5.5));const m=this.name==='broken'?0:this.name==='dash'?.15:1;add.armRz=f*-26*m;add.armLz=f*26*m;add.foreRz=Math.sin(T*5.5-.8)*-22*m;add.foreLz=Math.sin(T*5.5-.8)*22*m;add.Y=-f*.05*m}
    const B=T*Math.PI/2,br=Math.sin(B)*1.6;   // 呼吸: 4秒で1回
    if(this.bi&&this.name==='idle'&&speed<.5){const w=yura(T*.30,1)*1.25,wl=yura((T-.35)*.30,1)*1.25;add.hipsz=w*1.6;add.chestz=-wl*2.2;add.legRz=-w*1.6;add.legLz=-w*1.6;add.armR=Math.sin(B-.55)*1.6+yura(T*.36,3)*1.2;add.armL=Math.sin(B-.75)*2+yura(T*.33,4)*2;add.foreL=Math.sin(B-1.15)*2+yura((T-.25)*.33,4)*2;add.chesty=yura(T*.21,2)*3.6;if(G){add.head=-Math.sin(B-.5)*.8+yura(T*.34,5)*1.9;add.headz=yura(T*.24,6)*2.4;const pl=this.gt?.15:.6;add.armR*=pl;add.handR=(Math.sin(B-1.0)*1.6+yura(T*.4,7)*2)*pl;add.handL=Math.sin(B-1.5)*2.2+yura(T*.37,8)*3.6;add.shinR=Math.max(0,w)*3;add.shinL=Math.max(0,-w)*3}}
    if(G&&this.name==='win'){this.wn=this.clip&&this.clip.t<this.clip.end-.25?0:Math.min(1,(this.wn||0)+dt*.9);const k=sm(this.wn),b=Math.sin(B),w=yura(T*.30,1);add.chest=b*.9*k;add.up=Math.sin(B-.30)*1.1*k;add.head=(-Math.sin(B-.5)*1.2+yura(T*.26,5)*1.7)*k;add.headz=yura(T*.27,6)*.7*k;add.heady=yura(T*.2,2)*3*k;add.hipsz=w*.3*k;add.chestz=-w*.3*k;add.legRz=add.legLz=-w*.7*k;add.armL=Math.sin(B-.65)*1.8*k;add.armLz=Math.sin(B-.4)*1.2*k;add.foreL=Math.sin(B-1.0)*2.4*k;add.handL=(Math.sin(B-1.35)*2+yura(T*.35,8)*1.6)*k}
    if(G){this.lv+=(cl(speed-(this.ls||0),-1,1)*18-this.lv)*Math.min(1,dt*7);this.ls=speed;this.roll+=(cl(-turn*2.6,-16,16)-this.roll)*Math.min(1,dt*9);add.hips=(add.hips||0)+this.lv;add.hipsz=(add.hipsz||0)+this.roll}
    const cp=this.clip;if(cp){cp.t=Math.min(cp.end,cp.t+dt*(this.cs||1));const T=cp.T;let i=0;while(i<T.length-2&&cp.t>T[i+1])i++;const h=T[i+1]-T[i],u=h>0?(cp.t-T[i])/h:1,u2=u*u,u3=u2*u,a=2*u3-3*u2+1,b=u3-2*u2+u,c=-2*u3+3*u2,d=u3-u2;
      const at=L=>{const f=k=>{if(k<=0||k>=T.length-1)return L[0].length?L[0].map(()=>0):0;const w=T[k+1]-T[k-1];return L[0].length?L[k].map((_,e)=>(L[k+1][e]-L[k-1][e])/w):(L[k+1]-L[k-1])/w},m0=f(i),m1=f(i+1);return L[0].length?L[i].map((v,e)=>a*v+b*h*m0[e]+c*L[i+1][e]+d*h*m1[e]):a*L[i]+b*h*m0+c*L[i+1]+d*h*m1};
      const bw=cp.BL?sm(cp.t/cp.BL):1;for(const n in cp.J){const L=cp.J[n];if(bw<1){const s0=L[0];L[0]=L[1];const q=at(L);L[0]=s0;this.tq.set(...q).normalize();(this.tq2||(this.tq2=new THREE.Quaternion())).set(...s0).normalize();this.tq.copy(this.tq2.slerp(this.tq,bw))}else this.tq.set(...at(L)).normalize();this.te.setFromQuaternion(this.tq);const j=this.j[n];j.c[0]=this.te.x/D;j.c[1]=this.te.y/D;j.c[2]=this.te.z/D;j.v[0]=j.v[1]=j.v[2]=0}
      const as=L=>{if(bw>=1)return at(L);const z=L[0];L[0]=L[1];const v=at(L);L[0]=z;return z.length?z.map((e,i)=>e+(v[i]-e)*bw):z+(v-z)*bw};this.mo[0]=as(cp.S.mx);this.mo[1]=as(cp.S.mz);this.gs=this.gt=as(cp.S.G);this.rs=this.rt=as(cp.S.R);this.fl=as(cp.S.F);this.mt=[...this.mo];if(cp.S.Q)this.zq=as(cp.S.Q)}
    const ZQ=cp&&cp.S.Q?this.zq:null;if(ZQ){ground=false;this.k.root.rotation.x=this.zr=ZQ[0]*D;look=null}else if(this.zq){   // 倒れる・起きる型から 出る時: 腰の場所を ふつうの立ち方へ 引きつぐ
      if(this.k.root.rotation.x===this.zr)this.k.root.rotation.x=0;
      {const c=this._ks,r=this.k.root,h=c&&c.o.find(o=>o.b===this.n.hips);if(h){const X=this.tv.set(1,0,0).clone();h.p.premultiply(this.tq.setFromAxisAngle(X,this.zr-r.rotation.x));c.hp.applyAxisAngle(X,this.zr).sub(r.position).applyAxisAngle(X,-r.rotation.x)}}   // 体のかたむきも とばないように 引きつぐ
      this.gy=this.zq[1]-this.rest.hips.y;this.mo[0]=this.zq[3]-this.rest.hips.x;this.mo[1]=this.zq[2]-this.rest.hips.z;this.zq=null;this.ph=.56*Math.PI*2;this.qx=.34}this.qx=Math.max(0,(this.qx||0)-dt);   // qx: 起き上がりの途中で走り出す時は, 左足で けり出す所から 走りを始め, 腰と足を ゆっくり つなぐ
    if(G&&cp&&HIT[this.name]){const t=cp.t-HIT[this.name];if(t>0){const e=Math.exp(-6.5*t),q=Math.sin(15*t)*e,r=Math.sin(12*t-.5)*e,b=/4/.test(this.name)?1.5:1;add.hips=(add.hips||0)+q*3*b;add.chest=(add.chest||0)+q*4*b;add.up=(add.up||0)+r*4*b;add.head=(add.head||0)-(q*5+r*3)*b;if(this.set.run.spr===1&&!/k4/.test(this.name)){add.armL=(add.armL||0)+r*13;add.foreL=(add.foreL||0)-Math.max(0,r)*14}}}   // 当てた反動: 体がゆれて 止まる
    const N=3,h=dt/N,spr=Math.min(72,this.rate*1.45);
    for(const n in this.j){const o=this.n[n],j=this.j[n],c=j.c,t=j.t,v=j.v;
      if(this.rate<99&&!(cp&&cp.J[n])){const w=spr*j.w,z=this.rate>30?1.5:1.62;for(let i=0;i<3;i++)for(let q=0;q<N;q++){v[i]+=(w*w*(t[i]-c[i])-z*w*v[i])*h;c[i]+=v[i]*h}}
      let x=c[0]+(add[n]||0),y=c[1]+(add[n+'y']||0),z=c[2]+(add[n+'z']||0);
      if(add.LW&&add.LW[n]!==undefined&&this.j.hips.f){ // 走り: 腰がひねれても, 足はまっすぐ前後に動く。ひざとつま先は進む向き(ごくわずかに内)
        const h=this.j.hips.f,sg=n==='legR'?1:-1,q=this._lq||(this._lq=[new THREE.Quaternion(),new THREE.Quaternion()]),e=this.te;q[0].setFromEuler(e.set(h[0]*D,h[1]*D,h[2]*D)).invert();q[1].setFromEuler(e.set(add.LW[n]*D,sg*2*D,sg*(this.set.run.spr===1?8.6:4)*D,'ZYX'));e.setFromQuaternion(q[0].multiply(q[1]),'XYZ');x=e.x/D;y=e.y/D;z=e.z/D;e.order='XYZ'}
      if(n==='chest')x+=br;
      if(G&&this.name!=='win'&&!ZQ){if(add.LW){}else if(n==='legR')y+=8;else if(n==='legL')y-=8;else if(n==='footR')y+=6;else if(n==='footL')y-=6}   // 少し内また
      if(n==='head'&&look!==null&&this.name!=='down'&&this.name!=='kneel'){y=cl(look/D-this.j.hips.c[1]-(add.hipsy||0)-this.j.chest.c[1]-(add.chesty||0)-(this.j.up?this.j.up.c[1]+(add.upy||0):0)-(this.spin?(this.spinA||0)/D:0),-62,62);j.hy=(j.hy||0)+(y-(j.hy||0))*Math.min(1,dt*(this.name==='ct'?70:12));y=j.hy;x-=(this.j.chest.c[0]+(this.j.up?this.j.up.c[0]:0))*.55}
      if(G&&!ZQ&&(n==='footR'||n==='footL')){const S=n[4],hx=this.j.hips.c[0]+(add.hips||0)+this.j['leg'+S].c[0]+(add['leg'+S]||0)+this.j['shin'+S].c[0]+(add['shin'+S]||0);const SQ=free&&speed>.5&&this.name==='run'&&this.set.run.spr===1;if(SQ){const q=toe(this.ph/(Math.PI*2)+(S==='R'?0:.5));x=cl(-hx,-42,42)*q[0]+q[1]}else x=ground?(free&&speed>.5?cl(-hx*.55+26*cl((add['shin'+S]-28)/24,0,1),-26,44):cl(-hx,-42,42)):26}
      const ch=j.ch;
      if(ch&&G&&vel){ // 髪と裾: 速度と向きの変化を受けて、止まると揺り戻す
        const i=+ch[2],H=ch[1]==='hair',f1=i===1?3.6:2.1;let tx=cl(vel.f,-5,13)*f1*(H?1:.95)+cl(-vel.u,-6,14)*(i===1?4.2:2.4)+Math.min(9,Math.abs(turn))*2.2,tz=cl(-vel.s,-11,11)*f1*.95;tx=cl(tx,i===1?-9:-14,58);
        const w=(H?10.5:9)-i*1.5,zt=.42;for(let q=0;q<N;q++){j.sv[0]+=(w*w*(tx-j.s[0])-2*zt*w*j.sv[0])*h;j.s[0]+=j.sv[0]*h;j.sv[1]+=(w*w*(tz-j.s[1])-2*zt*w*j.sv[1])*h;j.s[1]+=j.sv[1]*h}
        const m=2+Math.min(7,Math.abs(vel.f)*.6);j.s[0]=cl(j.s[0],i===1?-12:-22,70);x+=j.s[0]-(!H&&i===1&&this.j.up?(this.j.up.c[0]+(add.up||0)+(add.chest||0))*.95:0)-(this.j.hips.c[0]*(i===1?.7:0)+(H&&i===1?this.j.chest.c[0]*.6:0));z+=j.s[1]+Math.sin(T*1.9-i*.8+(H?0:1))*m*.8;x+=Math.sin(T*2.6-i*.9+(H?.6:0))*m*.7}
      else if(ch){const i=+ch[2],w=Math.sin(T*(ch[1]==='tail'?2.2:5)-i*.9);
        if(ch[1]==='tail'){y+=w*8+(this.lag||0)*8}
        else{const L=Math.min(62,speed*(i===1?5.4:2.4)+(air>0?air*2.2:0));x+=(i===1?6:2)*(G?0:1)+L*(ch[1]==='hair'?(G?.95:.5):1)+w*(4+speed*.6);z+=(ch[1]==='scarf'?Math.sin(T*3.1-i)*9:Math.sin(T*2.3-i*.6)*3)}}
      if(n.startsWith('petal')){const i=+n[5];x+=Math.sin(T*1.6+i)*3;z+=Math.cos(T*1.4+i*2)*3}
      if(n==='gear')z=T*60;else if(n==='gear2')z=-T*98;else if(n==='halo')z=T*14;else if(n==='halo2')z=-T*9;
      if(G){const Q=this.k.q[n];if(n==='hips'&&this.spin)y+=(this.spinA||0)/D;j.f=[x,y,z];o.quaternion.copy(Q.p).multiply(this.tq.setFromEuler(this.te.set(x*D,y*D,z*D))).multiply(Q.q)}else o.rotation.set(x*D,y*D,z*D)}
    if(G&&this.j.head){const run=free&&speed>.5&&this.name==='run'&&this.set.run.spr>0,cut=run||look!==null&&/^(k\d|e\d|throwd|raise)/.test(this.name)&&cp;this.hw=(this.hw||0)+((cut?1:0)-(this.hw||0))*Math.min(1,dt*(cut?34:9));   // 斬っている間は, 体がどれだけ回っても顔は敵へ
      if(this.hw>.01){const H=this._hq||(this._hq=[0,1,2,3].map(()=>new THREE.Quaternion())),e=this.te,q=n=>{const v=this.j[n]&&this.j[n].f||[0,0,0];return H[3].setFromEuler(e.set(v[0]*D,v[1]*D,v[2]*D))};
        H[0].copy(q('hips')).multiply(q('chest')).multiply(q('up')).invert();const zt=(this.j.chest.f[2]+(this.j.up?this.j.up.f[2]:0))*.35;H[1].setFromEuler(e.set(5*D,cl(look||0,-1.1,1.1),run?0:zt*D,'YXZ'));e.order='XYZ';H[0].multiply(H[1]);
        const an=2*Math.acos(Math.min(1,Math.abs(H[0].w))),mx=80*D;if(an>mx)H[0].copy(H[2].identity().slerp(H[0],mx/an));
        H[1].copy(q('head')).slerp(H[0],this.hw);const Q=this.k.q.head;this.n.head.quaternion.copy(Q.p).multiply(H[1]).multiply(Q.q)}}
    if(this.k.slide){this.gs=this.gs===undefined||this.rate>=99?this.gt:this.gs+(this.gt-this.gs)*Math.min(1,dt*Math.max(7,this.rate*.9));this.k.slide.position.z=this.k.g0+this.gs;this.rs=this.rs===undefined||this.rate>=99?this.rt:this.rs+(this.rt-this.rs)*Math.min(1,dt*Math.max(6,this.rate*.8));this.k.roll.rotation.z=this.rs}
    if(this.hand)fingers(this,dt);
    this.y+=(this.yt-this.y)*a;const hp=this.n.hips;
    if(hp&&G){this.tv.set(this.mo[0],(ground?0:this.y)+(add.Y||0)+this.gy,this.mo[1]).applyQuaternion(this.k.q.hips.p);hp.position.copy(this.rest.hips).add(this.tv);
      // 足の裏を床にそろえる(膝を曲げたら腰が下がる)
      if(ground&&add.hip){const k=Math.min(1,speed/6);this.gy+=(add.hip-.854-.0*k-this.gy)*Math.min(1,dt*(this.qx>0?26-18*Math.min(1,this.qx/.2):26))}else if(ground&&this.ft.length){const r=this.k.root;r.updateMatrixWorld(true);let mn=9;for(const [o,p,d] of this.ft){if(p){this.tv.copy(p);o.localToWorld(this.tv)}else{o.getWorldPosition(this.tv);this.tv.y-=d}r.parent&&(this.tv.y-=r.parent.position.y);mn=Math.min(mn,this.tv.y)}this.gy=cl(this.gy-(mn-(add.Y||0))*Math.min(1,dt*(add.sp||this.clip&&this.clip.t<this.clip.end?60:32)),-.75,.25)}else this.gy*=Math.exp(-9*dt);
      if(ground&&this.clip&&!add.hip){this.tv.set(this.mo[0],(add.Y||0)+this.gy,this.mo[1]).applyQuaternion(this.k.q.hips.p);hp.position.copy(this.rest.hips).add(this.tv)}
      if(G&&this.name==='run'&&this.set.run?.spr===1&&ground&&this.k.root.parent&&!this.clip&&globalThis.OMOI!==0)omoi(this,sm((speed-1.5)/4.5),dt);else if(this._om)this._om.on=0;
      if(ASHI()&&ground&&add.sp&&this.name==='run'&&this.k.root.parent)ashi(this,add,sm((speed-1.5)/4.5))}   // 振りの間は, 同じコマのうちに足を床へ着ける
    else if(hp)hp.position.y=this.rest.hips.y+this.y+(add.Y||0)+(this.float?Math.sin(T*1.7)*.06:0);
    if(G&&this.wb){if(this.twt)this.tw+=this.twt*dt;else{const q=Math.round(this.tw/(2*Math.PI))*2*Math.PI;this.tw+=(q-this.tw)*Math.min(1,dt*16)}this.n.weaponR.quaternion.copy(this.wb).multiply(this.tq.setFromEuler(this.te.set(this.tw+(this.fl=cp?this.fl||0:(this.fl||0)+((this.set[this.name]?.F||0)*D-(this.fl||0))*(this.rate>=99?1:Math.min(1,dt*14))),0,0)))}
    if(ZQ&&hp){const a=-ZQ[0]*D,c=Math.cos(a),q=Math.sin(a),y=ZQ[1],z=ZQ[2];this.tv.set(ZQ[3]-this.rest.hips.x,y*c-z*q-this.rest.hips.y,y*q+z*c-this.rest.hips.z).applyQuaternion(this.k.q.hips.p);hp.position.copy(this.rest.hips).add(this.tv)}
    for(let i=0;i<6;i++){const o=this.n['book'+i];if(!o)break;const q=T*.6+i*Math.PI/3,r=this.bookR||.8;o.position.set(Math.cos(q)*r,1.05+Math.sin(T*1.5+i*1.7)*.2,Math.sin(q)*r);o.rotation.set(.3,-q+1.57,0)}
    if(this.spin){this.spinA=(this.spinA||0)+this.spin*(Math.abs(this.spin)>99?D:1)*dt;if(hp&&!G)hp.rotation.y+=this.spinA}else this.spinA=0;
    if(G&&this.k.root.parent){fumi(this,ground,dt);if(globalThis.TOME!==0)tome(this,ground,dt)}
    if(G&&globalThis.KANSEI!==0)kansei(this,ground,dt);if(G&&this.k.root.parent&&globalThis.YUKA!==0)yuka(this);if(G){if(globalThis.TEKUBI!==0)tekubi(this,dt);if(globalThis.HITO!==0)hineri(this,dt);ryoute(this);hidari(this,dt);const c=this._ks;if(c)for(const n of ['armL','foreL','handL']){const o=c.a||(c.a={});const e=o[n]||(o[n]=c.o.find(q=>q.b===this.n[n]));if(e)e.p.copy(e.b.quaternion)}}
    if(G&&globalThis.HITO!==0&&this.k.root.parent){ashikubi(this);oshite(this,dt);hito(this,dt)}
    if(this.k.cape)this.k.cape.step(dt,vel,turn);if(this.k.tassel)this.k.tassel(dt);
  }
}
