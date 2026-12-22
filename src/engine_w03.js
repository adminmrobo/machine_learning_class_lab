/* 3주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W03)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W03||{};
/*COMMON*/
var X={};
function pv(c,x){var s=0;for(var i=0;i<c.length;i++)s=s*x+c[i];return s}
function sig(u){return 1/(1+Math.exp(-u))}
/* 산점도 + 선들: pts [[x,y,색]], lines [[fn,색,굵기,점선]], segs [[x1,y1,x2,y2,색]] */
function plot(o){var W=600,H=320,x0=56,y0=14,w=520,hh=260,xr=o.xr,yr=o.yr,Xf=function(v){return x0+w*(v-xr[0])/(xr[1]-xr[0])},Yf=function(v){return y0+hh-hh*(v-yr[0])/(yr[1]-yr[0])},g="";
 g+=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"none",stroke:"#cbd5e1"});
 for(var t=0;t<=4;t++){var vx=xr[0]+(xr[1]-xr[0])*t/4,vy=yr[0]+(yr[1]-yr[0])*t/4;g+=E("text",{x:Xf(vx),y:y0+hh+16,"text-anchor":"middle","font-size":11,fill:"#64748b"},fmt(vx,o.dx==null?0:o.dx))+E("text",{x:x0-6,y:Yf(vy)+4,"text-anchor":"end","font-size":11,fill:"#64748b"},fmt(vy,o.dy==null?0:o.dy))}
 if(o.zero&&yr[0]<0)g+=E("line",{x1:x0,y1:Yf(0),x2:x0+w,y2:Yf(0),stroke:"#94a3b8","stroke-dasharray":"4 3"});
 var cl='<clipPath id="pc'+(o.id||0)+'"><rect x="'+x0+'" y="'+y0+'" width="'+w+'" height="'+hh+'"/></clipPath><g clip-path="url(#pc'+(o.id||0)+')">';
 (o.segs||[]).forEach(function(s){cl+=E("line",{x1:Xf(s[0]),y1:Yf(s[1]),x2:Xf(s[2]),y2:Yf(s[3]),stroke:s[4],"stroke-width":2.4})});
 (o.lines||[]).forEach(function(L){var d="",n=160;for(var i=0;i<=n;i++){var x=xr[0]+(xr[1]-xr[0])*i/n,y=L[0](x);y=Math.max(yr[0]-(yr[1]-yr[0]),Math.min(yr[1]+(yr[1]-yr[0]),y));d+=(i?"L":"M")+Xf(x).toFixed(1)+" "+Yf(y).toFixed(1)}cl+=E("path",{d:d,fill:"none",stroke:L[1],"stroke-width":L[2]||2.6,"stroke-dasharray":L[3]||""})});
 cl+="</g>";g+=cl;
 (o.pts||[]).forEach(function(q){g+=E("circle",{cx:Xf(q[0]).toFixed(1),cy:Yf(q[1]).toFixed(1),r:q[3]||4,fill:q[2]||"#0f766e",opacity:.85})});
 if(o.mark!=null)g+=E("line",{x1:Xf(o.mark),y1:y0,x2:Xf(o.mark),y2:y0+hh,stroke:"#111827","stroke-dasharray":"5 4"});
 g+=E("text",{x:x0+w,y:H-2,"text-anchor":"end","font-size":11,fill:"#475569"},o.xl||"")+E("text",{x:x0+4,y:y0+12,"font-size":11,fill:"#475569"},o.yl||"");
 return svg(W,H,g,o.label||"그래프")}
var P7=(D.x7||[]).map(function(x,i){return [x,D.y7[i],"#0f766e",5]});

/* 1 보간 대 회귀 */
X.interp=function(p){var res=h("div",{class:"res"});var s=slider("길이 x (cm)",5,48,.5,30,function(v){return fmt(v,1)+" cm"},run);p.append(h("div",{class:"ctls"},[s.el]),res);s.init();
 function run(){var x=s.get(),a=pv(D.interp,x),b=pv(D.line,x),out=x<D.x7[0]||x>D.x7[6];
  res.innerHTML=plot({xr:[5,48],yr:[-400,1400],pts:P7,lines:[[function(v){return pv(D.interp,v)},"#b91c1c"],[function(v){return pv(D.line,v)},"#ca8a04"]],mark:x,zero:1,xl:"길이(cm)",yl:"무게(g) — 빨강 6차 보간 · 노랑 회귀 직선",id:1});
  res.append(kv([["6차 보간 예측",fmt(a,1)+" g"],["회귀 직선 예측",fmt(b,1)+" g"]]),verdict(out?"학습한 7마리의 길이 범위(8.4~40cm) 밖입니다. 보간 곡선은 범위 밖에서 무너집니다.":"범위 안이라도 보간 곡선은 점 사이에서 출렁입니다.",!out&&Math.abs(a-b)<150))}
 run()};

/* 2 최소제곱 */
X.ols=function(p){var res=h("div",{class:"res"});
 var k=slider("기울기 w₁",0,60,.5,15,function(v){return fmt(v,1)},run),b=slider("절편 w₀",-1000,400,5,0,function(v){return fmt(v,0)},run);
 p.append(h("div",{class:"ctls"},[k.el,b.el,h("div",{class:"btns"},[btn("최소제곱으로",function(){k.set(Math.round(D.w1*2)/2);b.set(Math.round(D.w0/5)*5)})])]),res);k.init();b.init();
 function run(){var w1=k.get(),w0=b.get(),E2=0,segs=[];P7.forEach(function(q){var e=q[1]-(w1*q[0]+w0);E2+=e*e;segs.push([q[0],q[1],q[0],w1*q[0]+w0,e>0?"#ea580c":"#0369a1"])});
  res.innerHTML=plot({xr:[5,43],yr:[-300,1100],pts:P7,segs:segs,lines:[[function(v){return w1*v+w0},"#ca8a04"]],zero:1,xl:"길이(cm)",yl:"무게(g) — 주황 + 잔차 · 파랑 − 잔차",id:2});
  res.append(kv([["잔차 제곱합 E",Math.round(E2).toLocaleString()],["최소제곱의 E",Math.round(D.E7).toLocaleString()],["최소제곱 w₁, w₀",fmt(D.w1,2)+", "+fmt(D.w0,1)]]),verdict(E2<=D.E7*1.02?"최소제곱 직선 근처입니다. 잔차 부호가 양 끝 +, 가운데 − — 직선이 휘어진 관계를 못 따라갑니다.":"직선을 움직여 E를 줄여 보세요.",E2<=D.E7*1.02))}
 run()};

/* 3 예측과 평가 */
X.evaluate=function(p){var res=h("div",{class:"res"}),mode=0,b1=btn("예측 대 실제",function(){mode=0;run()},"ghost"),b2=btn("잔차(길이별)",function(){mode=1;run()},"ghost");p.append(h("div",{class:"btns"},[b1,b2]),res);
 function run(){b1.classList.toggle("on",mode===0);b2.classList.toggle("on",mode===1);var f=D.fit,T=D.te||[];
  if(mode===0){res.innerHTML=plot({xr:[-500,1700],yr:[0,1700],pts:T.map(function(t){var yp=f[0]*t[0]+f[1];return [yp,t[1],yp<0?"#b91c1c":"#0f766e"]}),lines:[[function(v){return v},"#94a3b8",1.5,"5 4"]],xl:"예측 무게(g)",yl:"실제 무게(g) — 점선 위면 완벽 · 빨강 = 음수 예측",id:3})}
  else{res.innerHTML=plot({xr:[5,66],yr:[-500,600],pts:(D.res||[]).map(function(r){return [r[0],r[1],r[1]>0?"#ea580c":"#0369a1"]}),zero:1,xl:"길이(cm)",yl:"잔차 = 실제 − 예측(g)",id:3})}
  res.append(kv([["기준선 RMSE",D.base+" g"],["직선 RMSE",D.line_rmse+" g"],["R²",fmt(D.r2,3)],["음수 예측",D.neg+"마리"]]),verdict(mode?"잔차가 길이에 따라 쏠립니다 — 짧은 물고기는 −, 긴 물고기는 +. 무작위가 아니면 모델 모양이 틀린 것입니다.":"점선(완벽) 근처에 모일수록 좋습니다. 작은 물고기는 음수로 예측됩니다.",false))}
 run()};

/* 4 다변량 */
X.multi=function(p){var res=h("div",{class:"res"}),k=1;var M=[["길이 하나 직선",D.line_rmse,"ŷ = "+fmt(D.fit[0],2)+"·길이 "+(D.fit[1]<0?"− ":"+ ")+fmt(Math.abs(D.fit[1]),1)],["측정값 3개 직선",D.rm3,"w = "+D.w3.join(", ")+" (절편·길이·높이·너비)"],["측정값 5개 직선",D.rm5,"계수 "+D.w5.join(", ")+" (길이1·2·3·높이·너비)"],["로그 측정값 3개",D.fly,"ln w = a + "+D.expo[0]+" ln L + "+D.expo[1]+" ln H + "+D.expo[2]+" ln W"]];
 var bs=M.map(function(m,i){return btn(m[0],function(){k=i;run()},"ghost")});p.append(h("div",{class:"btns"},bs),res);
 function run(){bs.forEach(function(b,i){b.classList.toggle("on",i===k)});
  res.innerHTML="";res.append(bars([["기준선",D.base,"gray",D.base+" g"]].concat(M.map(function(m,i){return [m[0],m[1],i===k?"orange":"teal",m[1]+" g"]})),D.base),h("p",{class:"note",html:"<b>"+M[k][0]+"</b> — "+M[k][2]}),
   verdict(k===2?"길이 세 개가 거의 같은 정보라 계수가 음수로 튑니다(다중공선성). 예측 오차는 3개와 비슷합니다.":k===3?"곱셈 관계를 로그로 펴자 오차가 절반 아래로. 지수의 합 ≈ 3(부피)입니다.":"측정값을 늘리면 조금 나아집니다. 하지만 관계의 모양이 더 중요합니다.",k===3))}
 run()};

/* 5 로지스틱 함수 */
X.sigmoid=function(p){var res=h("div",{class:"res"});var m=slider("기울기 m",.2,8,.1,2,function(v){return fmt(v,1)},run),b=slider("위치 b",-4,4,.1,1,function(v){return fmt(v,1)},run),x=slider("x",-4,4,.1,0,function(v){return fmt(v,1)},run);
 p.append(h("div",{class:"ctls"},[m.el,b.el,x.el]),res);m.init();b.init();x.init();
 function run(){var pr=sig(m.get()*x.get()+b.get()),od=pr/(1-pr);
  res.innerHTML=plot({xr:[-4,4],yr:[0,1],dx:0,dy:1,lines:[[function(v){return sig(m.get()*v+b.get())},"#0f766e"],[function(){return .5},"#94a3b8",1.2,"4 3"]],pts:[[x.get(),pr,"#ea580c",6]],mark:-b.get()/m.get(),xl:"x",yl:"φ(mx + b)",id:5});
  res.append(kv([["확률 p",fmt(pr,3)],["오즈 p/(1−p)",od>999?">999":fmt(od,2)],["로짓 ln(오즈)",fmt(m.get()*x.get()+b.get(),2)],["결정경계 −b/m",fmt(-b.get()/m.get(),2)]]),verdict(m.get()>5?"m이 크면 거의 계단 함수 — 확률 대신 0 아니면 1만 남습니다.":"로짓은 늘 mx + b(직선)입니다. 확률은 경계 근처에서 가장 빠르게 바뀝니다.",m.get()<=5))}
 run()};

/* 6 최대우도: 경사 상승 걸음 */
X.mle=function(p){var res=h("div",{class:"res"}),RR=D.rr||[],mu=0,sd=0;RR.forEach(function(r){mu+=r[0]/RR.length});RR.forEach(function(r){sd+=Math.pow(r[0]-mu,2)/RR.length});sd=Math.sqrt(sd);
 var w=[0,0],steps=0;function ll(){var s=0;RR.forEach(function(r){var q=sig(w[0]+w[1]*(r[0]-mu)/sd);q=Math.min(1-1e-9,Math.max(1e-9,q));s+=r[1]*Math.log(q)+(1-r[1])*Math.log(1-q)});return s}
 function stepN(n){for(var k=0;k<n;k++){var g=[0,0];RR.forEach(function(r){var z=(r[0]-mu)/sd,q=sig(w[0]+w[1]*z);g[0]+=(r[1]-q)/RR.length;g[1]+=(r[1]-q)*z/RR.length});w[0]+=g[0];w[1]+=g[1];steps++}run()}
 p.append(h("div",{class:"btns"},[btn("1걸음",function(){stepN(1)}),btn("10걸음",function(){stepN(10)}),btn("1000걸음",function(){stepN(1000)}),btn("처음으로",function(){w=[0,0];steps=0;run()},"ghost")]),res);
 function run(){var m=w[1]/sd,b=w[0]-w[1]*mu/sd,T=D.rrte||[],ok=0;T.forEach(function(t){if((sig(m*t[0]+b)>=.5?1:0)===t[1])ok++});
  res.innerHTML=plot({xr:[.22,.35],yr:[-.08,1.08],dx:2,dy:1,pts:RR.map(function(r){return [r[0],r[1]+(r[1]?-.03:.03)*((r[0]*1000)%3-1),r[1]?"#7c3aed":"#0891b2"]}),lines:[[function(v){return sig(m*v+b)},"#ca8a04"]],xl:"몸높이 비율 r (보라 로치 = 1, 파랑 농어 = 0)",yl:"P(로치 | r)",id:6});
  var L=D.lg||{};res.append(kv([["걸음",steps],["m, b",fmt(m,2)+", "+fmt(b,2)],["로그 우도 l",fmt(ll(),2)],["시험 정확도(r 하나)",fmt(ok/T.length,3)]]),
   bars(Object.keys(L).map(function(k){return [k.replace(/length2_cm\+height_cm\+width_cm/,"측정값 3개").replace("r+wr","비율 두 개").replace(/^r$/,"r 하나")+" (시험)",L[k].te,"teal",fmt(L[k].te,3)]}).concat([["기준선(농어만)",D.basecls,"gray",fmt(D.basecls,3)]]),1),
   verdict("걸음마다 로그 우도가 커집니다(0에 가까워짐). 1000걸음쯤이면 m ≈ "+fmt(D.m,1)+"에 수렴합니다. 그래도 r 하나로는 기준선을 넘지 못합니다.",false))}
 run()};

document.addEventListener("DOMContentLoaded",function(){Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(p){var f=X[p.getAttribute("data-exp")];if(f)try{f(p)}catch(e){console.error(e)}})});
})();
