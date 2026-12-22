/* 15주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W15)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W15||{};
/*COMMON*/
var X={},NR=D.NR||4,NC=D.NC||12,ST=D.start||[3,0],GO=D.goal||[3,11],GAP={},AN=D.anames||["위","오른쪽","아래","왼쪽"];
(D.gap||[]).forEach(function(g){GAP[g[0]+","+g[1]]=1});
function group(labels,cb,k0){var k=k0||0,bs=labels.map(function(l,i){return btn(l,function(){k=i;sync();cb(i)},"ghost")});function sync(){bs.forEach(function(b,i){b.classList.toggle("on",i===k)})}sync();return h("div",{class:"btns"},bs)}
function tcol(v,lo,hi){var t=Math.max(0,Math.min(1,(v-lo)/((hi-lo)||1)));return "rgba(13,148,136,"+(.08+.8*t).toFixed(2)+")"}
/* 격자 그리기: o.v 값 표, o.p 행동 표, o.paths [[경로, 색]] */
function grid(o){var cs=44,W_=NC*cs+4,H_=NR*cs+4,g="",lo=o.lo==null?-15:o.lo,hi=o.hi==null?0:o.hi;
 for(var r=0;r<NR;r++)for(var c=0;c<NC;c++){var x=2+c*cs,y=2+r*cs,gp=GAP[r+","+c]&&!o.nogap,v=o.v?o.v[r][c]:null;
  g+=E("rect",{x:x,y:y,width:cs-2,height:cs-2,rx:5,fill:gp?"#fecaca":(v!=null?tcol(v,lo,hi):"#f8fafc"),stroke:"#cbd5e1"});
  if(v!=null&&!gp)g+=E("text",{x:x+cs/2-1,y:y+14,"text-anchor":"middle","font-size":10,fill:"#334155"},fmt(v,0));
  if(o.p&&!gp&&!(r===GO[0]&&c===GO[1])){var a=o.p[r][c],dx=[0,1,0,-1][a],dy=[-1,0,1,0][a],cx=x+cs/2-1,cy=y+cs/2+5,L2=10;
   g+=E("line",{x1:cx-dx*L2,y1:cy-dy*L2,x2:cx+dx*L2,y2:cy+dy*L2,stroke:"#b45309","stroke-width":2.2})+E("circle",{cx:cx+dx*L2,cy:cy+dy*L2,r:3,fill:"#b45309"})}}
 g+=E("text",{x:2+ST[1]*cs+cs/2,y:2+ST[0]*cs+cs/2+6,"text-anchor":"middle","font-size":16,"font-weight":800,fill:"#0369a1"},"S")+E("text",{x:2+GO[1]*cs+cs/2,y:2+GO[0]*cs+cs/2+6,"text-anchor":"middle","font-size":16,"font-weight":800,fill:"#15803d"},"G");
 (o.paths||[]).forEach(function(pp){var d=pp[0].map(function(z,i){return (i?"L":"M")+(2+z[1]*cs+cs/2-1)+" "+(2+z[0]*cs+cs/2-1)}).join("");g+=E("path",{d:d,fill:"none",stroke:pp[1],"stroke-width":4,"stroke-linejoin":"round",opacity:.85})});
 return '<div style="width:'+W_+'px;max-width:100%;margin:0 auto">'+svg(W_,H_,g,o.lab||"공장 바닥 격자")+"</div>"}
function curve(series,o){o=o||{};var Wd=560,Hd=220,pl=46,pb=26,lo=o.lo==null?-150:o.lo,hi=o.hi==null?0:o.hi,n=0,g="";series.forEach(function(s){n=Math.max(n,s[2].length)});
 var Xf=function(i){return pl+(Wd-pl-10)*i/Math.max(1,n-1)},Yf=function(v){return 10+(Hd-pb-10)*(1-(Math.max(lo,Math.min(hi,v))-lo)/(hi-lo))};
 [lo,(lo+hi)/2,hi].forEach(function(t){g+=E("line",{x1:pl,y1:Yf(t),x2:Wd-10,y2:Yf(t),stroke:"#e2e8f0"})+E("text",{x:pl-6,y:Yf(t)+4,"text-anchor":"end","font-size":10,fill:"#64748b"},fmt(t,0))});
 series.forEach(function(s){g+=E("path",{d:s[2].map(function(v,i){return (i?"L":"M")+Xf(i).toFixed(1)+" "+Yf(v).toFixed(1)}).join(""),fill:"none",stroke:s[1],"stroke-width":2.2})});
 g+=E("text",{x:(Wd+pl)/2,y:Hd-4,"text-anchor":"middle","font-size":11,fill:"#64748b"},o.xl||"에피소드(10번씩 평균)");
 return h("div",{},[h("div",{html:'<div style="width:'+Wd+'px;max-width:100%;margin:0 auto">'+svg(Wd,Hd,g,"학습 곡선")+"</div>"}),legend(series.map(function(s){return s[0]}),series.map(function(s){return s[1]}))])}
function step(s,a,gap){var r=Math.min(NR-1,Math.max(0,s[0]+[-1,0,1,0][a])),c=Math.min(NC-1,Math.max(0,s[1]+[0,1,0,-1][a]));
 if(gap&&GAP[r+","+c])return [ST.slice(),-100,false];return [[r,c],-1,r===GO[0]&&c===GO[1]]}
var SHORT=[[3,0]].concat([0,1,2,3,4,5,6,7,8,9,10,11].map(function(c){return [2,c]})).concat([[3,11]]);
var SAFE=[[3,0],[2,0],[1,0],[0,0]].concat([1,2,3,4,5,6,7,8,9,10,11].map(function(c){return [0,c]})).concat([[1,11],[2,11],[3,11]]);

/* 1 리턴과 할인율 */
X.mdp=function(p){var res=h("div",{class:"res"});var g=slider("할인율 γ",.5,1,.01,1,function(v){return fmt(v,2)},run);p.append(h("div",{class:"ctls"},[g.el]),res);g.init();
 function ret(n,gm){var s=0;for(var t=0;t<n;t++)s+=-Math.pow(gm,t);return s}
 function run(){var gm=g.get(),a=ret(13,gm),b=ret(17,gm);res.innerHTML="";
  res.append(h("div",{html:grid({paths:[[SHORT,"#ea580c"],[SAFE,"#0891b2"]],lab:"두 길"})}),legend(["틈 옆 최단 길(13걸음)","위로 돌아가는 길(17걸음)"],["#ea580c","#0891b2"]),
   bars([["틈 옆 최단 길",-a,"orange",fmt(a,2)],["위로 돌아가는 길",-b,"cyan",fmt(b,2)]],Math.max(-a,-b)*1.1),
   kv([["작은 숫자 예 (−1, −1, 10), γ = 0.9",fmt(D.ret?D.ret.toy:6.2,2)],["γ = "+fmt(gm,2)+"에서 두 길 차이",fmt(a-b,2)]]),
   verdict("한 걸음마다 −1이면 짧은 길의 리턴이 더 큽니다(막대 길이 = 잃는 점수). γ를 낮추면 먼 걸음의 벌점을 덜 세어 두 길의 차이가 줄어듭니다. 틈에 한 번 빠지면 −100이라, 미끄러질 수 있다면 셈이 달라집니다(6단계).",true))}
 run()};

/* 2 가치 반복 */
X.vi=function(p){var res=h("div",{class:"res"}),VH=D.vh||[];var it=slider("반복 횟수",0,VH.length-1,1,VH.length-1,function(v){return v+"회"},run);p.append(h("div",{class:"ctls"},[it.el]),res);it.init();
 function run(){var i=it.get(),V=VH[i];res.innerHTML="";
  res.append(h("div",{html:grid({v:V,p:i===VH.length-1?D.pv:null,lab:"가치 표"})}),
   kv([["출발점 가치",fmt(V[ST[0]][ST[1]],0)],["반복",i+"회"]]),
   verdict(i<13?"아직 도착점 근처만 가치가 정해졌습니다. 출발점까지 소식이 닿으려면 13걸음만큼 반복해야 합니다.":"수렴했습니다. 각 자리 숫자 = G까지 남은 걸음 수의 음수. 화살표는 가치가 가장 큰 이웃 쪽 — 틈 바로 위를 따라가는 최단 길입니다.",i>=13))}
 run()};

/* 3 Q-학습 — 브라우저에서 직접 */
X.ql=function(p){var res=h("div",{class:"res"}),Q,Rs,seed;
 var al=slider("학습률 α",.1,1,.05,.5,function(v){return fmt(v,2)},null),ep=slider("탐험 ε",0,.5,.01,.1,function(v){return fmt(v,2)},null);
 p.append(h("div",{class:"ctls"},[al.el,ep.el,btn("에피소드 10번 학습",function(){train(10)}),btn("100번",function(){train(100)}),btn("처음부터",reset,"ghost")]),res);al.init();ep.init();
 function rnd(){seed=(seed*16807)%2147483647;return seed/2147483647}
 function reset(){Q=[];for(var i=0;i<NR*NC;i++)Q.push([0,0,0,0]);Rs=[];seed=7;draw()}
 function pick(s){var q=Q[s[0]*NC+s[1]];if(rnd()<ep.get())return Math.floor(rnd()*4);var m=Math.max.apply(null,q),c=[];q.forEach(function(v,i){if(v===m)c.push(i)});return c[Math.floor(rnd()*c.length)]}
 function train(n){for(var e=0;e<n;e++){var s=ST.slice(),tot=0;for(var t=0;t<500;t++){var a=pick(s),o=step(s,a,true),s2=o[0],r=o[1],dn=o[2];tot+=r;
   var tg=dn?r:r+Math.max.apply(null,Q[s2[0]*NC+s2[1]]),q=Q[s[0]*NC+s[1]];q[a]+=al.get()*(tg-q[a]);s=s2;if(dn)break}Rs.push(tot)}draw()}
 function greedy(){var s=ST.slice(),path=[s];for(var t=0;t<60;t++){var q=Q[s[0]*NC+s[1]],a=q.indexOf(Math.max.apply(null,q)),o=step(s,a,true);s=o[0];path.push(s);if(o[2]||o[1]===-100)break}return path}
 function draw(){var V=[],Pm=[];for(var r=0;r<NR;r++){V.push([]);Pm.push([]);for(var c=0;c<NC;c++){var q=Q[r*NC+c];V[r].push(Math.max.apply(null,q));Pm[r].push(q.indexOf(Math.max.apply(null,q)))}}
  var path=greedy(),ok=path[path.length-1][0]===GO[0]&&path[path.length-1][1]===GO[1],avg=[];for(var i=0;i<Rs.length;i+=10){var sl=Rs.slice(i,i+10);avg.push(sl.reduce(function(a,b){return a+b},0)/sl.length)}
  res.innerHTML="";res.append(h("div",{html:grid({v:V,p:Rs.length?Pm:null,paths:Rs.length?[[path,"#ea580c"]]:[],lo:-30,lab:"Q 표"})}),
   avg.length>1?curve([["내 Q-학습","#ea580c",avg]]):h("p",{class:"note",text:"버튼을 눌러 학습을 시작하세요."}),
   kv([["학습한 에피소드",String(Rs.length)],["최근 10번 평균 보상",Rs.length?fmt(Rs.slice(-10).reduce(function(a,b){return a+b},0)/Math.min(10,Rs.length),1):"–"],["탐험 끄고 간 길",Rs.length?(ok?(path.length-1)+"걸음 도착":"도착 못 함"):"–"]]),
   verdict(!Rs.length?"아직 Q 표가 모두 0입니다.":ok?"Q 표만으로 G까지 갑니다. 노트북(α 0.5, ε 0.1, 500번)은 13걸음 최단 길을 찾았습니다.":"아직 표가 덜 찼습니다. 더 학습해 보세요.",ok))}
 reset()};

/* 4 탐험 */
X.eps=function(p){var res=h("div",{class:"res"}),E=D.eps||{},BR=D.br||{};var ks=["0.0","0.05","0.1","0.3"],cols=["#0f766e","#0891b2","#ea580c","#dc2626"];
 p.append(res);
 res.append(curve(ks.filter(function(k){return E[k]}).map(function(k,i){return ["ε = "+k,cols[i],E[k].c]})),
  bars(ks.filter(function(k){return E[k]}).map(function(k,i){return ["ε = "+k+" 마지막 100번",-E[k].last,"",fmt(E[k].last,1)]}),220),
  h("p",{class:"note",text:"250번째 에피소드부터 틈을 덮은 뒤(새 최단 11걸음), 탐험을 끄고 간 걸음 수 — 시작값 다섯 번"}),
  kv([["ε = 0",(BR["0.0"]||[]).join(", ")],["ε = 0.1",(BR["0.1"]||[]).join(", ")]]),
  verdict("이 환경에서는 처음 Q를 0으로 둔 것만으로도 탐험이 일어나 ε = 0도 최단 길을 찾았고, ε가 클수록 학습 중 점수만 깎였습니다. 하지만 배치가 바뀌자 ε = 0은 옛 길을 고집했습니다 — 세상이 바뀔 수 있으면 조금은 계속 탐험해야 합니다.",true))};

/* 5 DQN */
X.dqn=function(p){var res=h("div",{class:"res"}),qn=D.qn||{};p.append(res);
 res.append(curve([["DQN(신경망)","#7c3aed",D.rd||[]],["Q 표","#ea580c",D.rq||[]]]),
  h("div",{html:grid({v:qn.v,p:qn.p,paths:qn.path?[[qn.path,"#7c3aed"]]:[],lo:-30,lab:"신경망이 낸 Q"})}),
  kv([["신경망 매개변수",(D.npar||0).toLocaleString()],["Q 표 크기",String(NR*NC*4)],["탐험 끄고 간 길",(D.lpd||0)+"걸음 "+(D.okd?"도착":"실패")]]),
  verdict("이 작은 격자에서는 표(192개)가 신경망("+(D.npar||0).toLocaleString()+"개)보다 훨씬 작고 빠릅니다. 신경망은 상태가 너무 많거나(카메라 사진처럼) 비슷한 상태끼리 배운 것을 나눠 써야 할 때 쓸모가 있습니다.",true))};

/* 6 담판 — SARSA 대 Q-학습 */
X.cliff=function(p){var res=h("div",{class:"res"}),DU=D.duel||{};p.append(group(["둘 다","Q-학습","SARSA"],run),res);
 function run(k){k=k||0;var q=DU.q||{},s=DU.sarsa||{},paths=[];if(k!==2)paths.push([q.path||SHORT,"#ea580c"]);if(k!==1)paths.push([s.path||SAFE,"#16a34a"]);res.innerHTML="";
  res.append(h("div",{html:grid({paths:paths,lab:"두 방식이 배운 길"})}),legend(["Q-학습(주판봇)","SARSA(초파리)"],["#ea580c","#16a34a"]),
   curve([["Q-학습","#ea580c",q.c||[]],["SARSA","#16a34a",s.c||[]]]),
   bars([["Q-학습 학습 중 평균",-(q.online||0),"red",fmt(q.online,1)],["SARSA 학습 중 평균",-(s.online||0),"green",fmt(s.online,1)]],60),
   kv([["틈에 빠진 에피소드 비율",fmt(q.falls,3)+" 대 "+fmt(s.falls,3)],["탐험 끄고 간 걸음(10번)","Q "+(q.lens||[]).join(", ")],["","SARSA "+(s.lens||[]).join(", ")]]),
   verdict("일하면서 배우는 동안(ε = 0.1)은 SARSA가 덜 잃습니다. 탐험을 끄고 비교하면 Q-학습의 길이 13걸음으로 더 짧고, SARSA는 열 번 중 두 번 한곳을 맴돌아 도착하지 못했습니다.",true))}
 run(0)};

document.addEventListener("DOMContentLoaded",function(){Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(p){var f=X[p.getAttribute("data-exp")];if(f)try{f(p)}catch(e){console.error(e)}})});
})();
