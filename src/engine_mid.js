/* 중간 보스 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(WMID)을 씁니다. */
(function(){
"use strict";
var D=window.WMID||{};
/*COMMON*/
var X={};
function mean(a){return a.reduce(function(s,v){return s+v},0)/a.length}

X.a=function(p){var A=D.a||{},F=["무게(g)","길이1","길이2","길이3","높이","너비"];
 p.append(bars([["기준선(가장 흔한 종)",D.base,"gray",fmt(D.base,3)],["시아판 — 측정값 그대로",A.sia,"red",fmt(A.sia,3)],["모아판 — 학습용 기준 표준화",A.moa,"teal",fmt(A.moa,3)]],1),
  bars((A.d||[]).map(function(v,i){return [F[i]+" 평균 차이",v,i?"gray":"orange",fmt(v,1)]}),340),
  verdict("두 번째 막대는 시험 물고기 첫 마리와 학습 물고기들의 측정값별 평균 차이입니다. 무게 차이(335)가 길이·너비 차이(2~11)보다 수십 배 커서, 거리가 사실상 '무게 차이'만 봅니다. 2주 6단계의 표준화가 빠졌습니다.",false))};

X.b=function(p){var B=D.b||{},k=0,res=h("div",{class:"res"});var b1=btn("모아판(60명 전체로 문항 먼저 고르기)",function(){k=0;run()},"ghost"),b2=btn("시아판(겹 안에서 고르기)",function(){k=1;run()},"ghost");p.append(h("div",{class:"btns"},[b1,b2]),res);
 function run(){b1.classList.toggle("on",k===0);b2.classList.toggle("on",k===1);var cv=k?B.sia_cv:B.moa_cv,nw=k?B.sia_new:B.moa_new;res.innerHTML="";
  res.append(bars(cv.map(function(v,i){return [(i+1)+"번째 겹",v,k?"teal":"red",fmt(v,3)]}).concat([["교차검증 평균",mean(cv),"orange",fmt(mean(cv),3)],["새 응답자 200명",nw,"gray",fmt(nw,3)]]),1),
   verdict(k?"교차검증 평균 0.600 — 새 응답자 0.535와 크게 다르지 않습니다. 보고서도 '뚜렷한 신호 없음, 응답자를 더 모을 것'이라고 정직하게 썼습니다.":"교차검증은 0.783인데 새 응답자에서는 0.535. 검증용 응답자까지 보고 문항을 골랐기 때문에, 우연히 해지와 맞아떨어진 문항이 뽑혔습니다(정답이 무작위인 연습용 데이터).",k===1))}
 run()};

X.c=function(p){var C=D.c||{},x0=50,y0=10,w=500,hh=260,g="",lo=8,hi=64,ym=1800;var X_=function(v){return x0+w*(v-lo)/(hi-lo)},Y_=function(v){return y0+hh-hh*Math.max(0,Math.min(ym,v))/ym};
 g+=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"none",stroke:"#cbd5e1"})+E("line",{x1:X_(35),y1:y0,x2:X_(35),y2:y0+hh,stroke:"#94a3b8","stroke-dasharray":"5 4"});
 (C.small||[]).forEach(function(q){g+=E("circle",{cx:X_(q[0]).toFixed(1),cy:Y_(q[1]).toFixed(1),r:2.6,fill:"#94a3b8"})});
 (C.big||[]).forEach(function(q){g+=E("circle",{cx:X_(q[0]).toFixed(1),cy:Y_(q[1]).toFixed(1),r:3.4,fill:"#0f172a"})+E("circle",{cx:X_(q[0]).toFixed(1),cy:Y_(q[2]).toFixed(1),r:3,fill:"#ea580c"})+E("circle",{cx:X_(q[0]).toFixed(1),cy:Y_(q[3]).toFixed(1),r:3,fill:"#0f766e"})});
 [10,20,30,40,50,60].forEach(function(v){g+=E("text",{x:X_(v),y:y0+hh+16,"text-anchor":"middle","font-size":11,fill:"#475569"},v+"cm")});
 g+=E("text",{x:X_(35)+4,y:y0+14,"font-size":11,fill:"#475569"},"← 지금까지 | 다음 달부터 →")+E("text",{x:x0+4,y:y0+hh-6,"font-size":11,fill:"#475569"},"무게(g)");
 p.append(h("div",{html:'<div style="max-width:600px;margin:0 auto">'+svg(580,290,g,"큰 물고기 무게 예측")+"</div>"}),
  legend(["학습 물고기(35cm 미만)","큰 물고기 실제 무게","모아판 숲 예측","시아판 로그 회귀 예측"],["#94a3b8","#0f172a","#ea580c","#0f766e"]),
  kv([["모아판 RMSE: 시험 · 큰 물고기",fmt(C.rf_t,1)+" · "+fmt(C.rf_b,1)+" g"],["시아판 RMSE: 시험 · 큰 물고기",fmt(C.lg_t,1)+" · "+fmt(C.lg_b,1)+" g"]]),
  verdict("숲의 예측(주황)은 700g 근처에서 평평해집니다. 학습한 가장 큰 물고기보다 무거운 값을 말하지 못하기 때문입니다(7주 6단계). 의뢰서의 '다음 달부터 큰 물고기'가 시험 조건이었습니다.",false))};

function examQuiz(){var Q=Array.prototype.slice.call(document.querySelectorAll(".xq"));if(!Q.length)return;
 Q.forEach(function(q){Array.prototype.forEach.call(q.querySelectorAll(".opt"),function(b){b.addEventListener("click",function(){if(q.classList.contains("done"))return;
  Array.prototype.forEach.call(q.querySelectorAll(".opt"),function(x){x.classList.remove("pick")});b.classList.add("pick");q.setAttribute("data-pick",b.getAttribute("data-i"))})})});
 var open=document.getElementById("xq-open"),out=document.getElementById("xq-score");if(!open)return;
 open.addEventListener("click",function(){var got=0,ans=0;Q.forEach(function(q){var a=+q.getAttribute("data-ans"),p=q.getAttribute("data-pick"),ops=q.querySelectorAll(".opt");q.classList.add("done");
  if(p!=null){ans++;if(+p===a)got++;ops[+p].classList.add(+p===a?"right":"wrong")}ops[a].classList.add("right");
  var xa=q.querySelector(".xa"),r=q.querySelector(".xr");xa.hidden=false;r.innerHTML=p==null?"<b>답을 고르지 않았습니다.</b>":(+p===a?"<b>정답입니다.</b>":"<b>틀렸습니다.</b> 정답은 초록 보기입니다.")});
  out.innerHTML="여러분: <b>"+got+"</b> / "+Q.length+" (고른 문항 "+ans+"개) · "+(open.getAttribute("data-who")||"");open.disabled=true})}

document.addEventListener("DOMContentLoaded",function(){examQuiz();
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)try{f(el)}catch(e){console.error(e)}})});
})();
