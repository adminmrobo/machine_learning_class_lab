/* 10주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W10)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W10||{};
/*COMMON*/
var X={};
function chart(series,o){o=o||{};var W=580,H=o.H||240,x0=56,y0=12,w=W-x0-16,hh=H-y0-34,n=0,lo=1e9,hi=-1e9,f=o.log?function(v){return Math.log10(Math.max(v,1e-6))}:function(v){return v};
 series.forEach(function(s){n=Math.max(n,s[1].length);s[1].forEach(function(v){if(isFinite(v)){lo=Math.min(lo,f(v));hi=Math.max(hi,f(v))}})});if(o.lo!=null)lo=f(o.lo);if(o.hi!=null)hi=f(o.hi);if(hi-lo<1e-9)hi=lo+1;
 var X_=function(i){return x0+w*i/Math.max(1,n-1)},Y_=function(v){return y0+hh-hh*(Math.max(lo,Math.min(hi,f(v)))-lo)/(hi-lo)},g=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"none",stroke:"#cbd5e1"});
 series.forEach(function(s){g+=E("polyline",{points:s[1].map(function(v,i){return X_(i).toFixed(1)+","+Y_(v).toFixed(1)}).join(" "),fill:"none",stroke:s[2],"stroke-width":s[3]||2.2})});
 (o.pts||[]).forEach(function(q){g+=E("circle",{cx:X_(q[0]).toFixed(1),cy:Y_(q[1]).toFixed(1),r:4,fill:q[2]||"#ea580c"})});
 if(o.mark!=null)g+=E("line",{x1:X_(o.mark),y1:y0,x2:X_(o.mark),y2:y0+hh,stroke:"#ca8a04","stroke-dasharray":"5 4"});
 [lo,hi].forEach(function(v,i){g+=E("text",{x:x0-6,y:(i?y0+10:y0+hh),"text-anchor":"end","font-size":10.5,fill:"#475569"},o.log?fmt(Math.pow(10,v),3):fmt(v,2))});
 g+=E("text",{x:x0+w,y:y0+hh+18,"text-anchor":"end","font-size":11,fill:"#475569"},o.xl||"");
 return h("div",{html:'<div style="max-width:620px;margin:0 auto">'+svg(W,H,g,o.lab||"그래프")+"</div>"})}

/* 1 경사하강법 */
X.gd=function(p){var res=h("div",{class:"res"}),L=D.lossk||[[0,1],[.25,1],[.5,1]];var E0=L[0][1],E1=L[25][1],E2=L[50][1],k1=L[25][0],k2=L[50][0];
 var a=((E2-E0)/k2-(E1-E0)/k1)/(k2-k1),b2=-((E1-E0)/k1-a*k1);/* E = a k² − b2 k + E0 */
 var eta=slider("학습률 η",.01,.3,.01,.1,function(v){return fmt(v,2)},run),st=slider("걸음 수",1,30,1,5,function(v){return v+"걸음"},run);p.append(h("div",{class:"ctls"},[eta.el,st.el]),res);eta.init();st.init();
 function run(){var k=0,path=[[0,E0]],e=eta.get();for(var i=0;i<st.get();i++){var g=2*a*k-b2;k=k-e*g;path.push([k,a*k*k-b2*k+E0])}
  var curve=L.map(function(q){return q[1]}),pts=path.filter(function(q){return q[0]>=0&&q[0]<=.5}).map(function(q){return [q[0]/.5*50,q[1]]});
  res.innerHTML="";res.append(chart([["손실 E(k)",curve,"#0f766e"]],{pts:pts,xl:"k = 0 → 0.5",lab:"손실 곡선 위의 걸음",lo:0,hi:Math.max.apply(null,curve)}),
   kv([["지금 k",fmt(k,4)],["식으로 푼 k",fmt(D.k_exact,4)],["지금 손실",fmt(a*k*k-b2*k+E0,5)]]),
   verdict(Math.abs(k)>2||!isFinite(k)?"너무 큰 걸음이라 골짜기를 넘어 튀며 발산합니다(그래프 밖).":Math.abs(k-D.k_exact)<.002?"골짜기 바닥(식으로 푼 답)에 닿았습니다.":"기울기의 반대쪽으로 한 걸음씩 내려갑니다. 학습률과 걸음 수를 바꿔 보세요.",Math.abs(k-D.k_exact)<.002))}
 run()};

/* 2 연쇄 법칙 */
X.chain=function(p){var res=h("div",{class:"res"});var w1=slider("w₁",-2,2,.1,.4,function(v){return fmt(v,1)},run),w2=slider("w₂",-2,2,.1,-.7,function(v){return fmt(v,1)},run),x=slider("입력 x",-2,2,.1,1.5,function(v){return fmt(v,1)},run),t=slider("정답 t",0,1,1,1,function(v){return v},run);
 p.append(h("div",{class:"ctls"},[w1.el,w2.el]),h("div",{class:"ctls"},[x.el,t.el]),res);[w1,w2,x,t].forEach(function(s){s.init()});
 function Ef(a,b){var hh=Math.tanh(a*x.get()),pp=1/(1+Math.exp(-b*hh));return .5*Math.pow(pp-t.get(),2)}
 function run(){var hh=Math.tanh(w1.get()*x.get()),pp=1/(1+Math.exp(-w2.get()*hh)),dp=pp-t.get(),s=pp*(1-pp),g2=dp*s*hh,g1=dp*s*w2.get()*(1-hh*hh)*x.get(),e=1e-6;
  var n2=(Ef(w1.get(),w2.get()+e)-Ef(w1.get(),w2.get()-e))/(2*e),n1=(Ef(w1.get()+e,w2.get())-Ef(w1.get()-e,w2.get()))/(2*e);
  res.innerHTML="";res.append(kv([["h = tanh(w₁x)",fmt(hh,4)],["p = σ(w₂h)",fmt(pp,4)],["E = ½(p − t)²",fmt(.5*dp*dp,5)]]),
   kv([["∂E/∂w₂ = (p − t)·σ′·h",fmt(g2,6)+" (수치 "+fmt(n2,6)+")"],["∂E/∂w₁ = (p − t)·σ′·w₂·tanh′·x",fmt(g1,6)+" (수치 "+fmt(n1,6)+")"]]),
   verdict("연쇄 법칙으로 곱한 값과, 무게를 아주 조금 바꿔 잰 값이 언제나 같습니다. 앞 층(w₁)의 기울기는 뒤 층의 고리((p − t)·σ′)를 그대로 다시 씁니다.",true))}
 run()};

/* 3 역전파: 작은 2-2-2 신경망의 δ */
X.bp=function(p){var res=h("div",{class:"res"}),seed=3;p.append(h("div",{class:"btns"},[btn("새 무게",function(){seed++;run()})]),res);
 function rnd(s){var a=s*9301+49297;return function(){a=(a*9301+49297)%233280;return a/233280-.5}}
 function run(){var r=rnd(seed),x=[.8,-.4],t=[1,0],W1=[[r(),r()],[r(),r()]],W2=[[r(),r()],[r(),r()]];
  var z1=[0,1].map(function(j){return x[0]*W1[0][j]+x[1]*W1[1][j]}),hh=z1.map(Math.tanh),z2=[0,1].map(function(k){return hh[0]*W2[0][k]+hh[1]*W2[1][k]}),m=Math.max(z2[0],z2[1]),ex=z2.map(function(v){return Math.exp(v-m)}),S=ex[0]+ex[1],pp=ex.map(function(v){return v/S});
  var d2=[pp[0]-t[0],pp[1]-t[1]],d1=[0,1].map(function(j){return (W2[j][0]*d2[0]+W2[j][1]*d2[1])*(1-hh[j]*hh[j])});
  res.innerHTML="";res.append(kv([["입력 x",x.join(", ")],["은닉 h = tanh(W¹ᵀx)",hh.map(function(v){return fmt(v,3)}).join(", ")],["출력 p = 소프트맥스",pp.map(function(v){return fmt(v,3)}).join(", ")+" (정답 1, 0)"]]),
   kv([["출력층 δ² = p − t",d2.map(function(v){return fmt(v,3)}).join(", ")],["은닉층 δ¹ = (W²δ²) ⊙ (1 − h²)",d1.map(function(v){return fmt(v,3)}).join(", ")],["∂E/∂W²[0][0] = h₀ · δ²₀",fmt(hh[0]*d2[0],4)],["∂E/∂W¹[0][0] = x₀ · δ¹₀",fmt(x[0]*d1[0],4)]]),
   verdict("출력의 오차 δ²를 무게 W²만큼 나눠 앞 층으로 보내고, tanh의 기울기(1 − h²)를 곱하면 은닉층의 δ¹이 됩니다. 무게 하나의 기울기는 '그 무게로 들어오는 값 × 나가는 쪽의 δ'입니다(노트북: 수치 미분과 상대 차이 "+(D.rel||0).toExponential(1)+").",true))}
 run()};

/* 4 학습률과 미니배치 */
X.rate=function(p){var res=h("div",{class:"res"}),R=D.rate||{},B=D.batch||{},mode="rate",k="0.5";var ks=["0.01","0.1","0.5","2.0"],bk=["1","32","1005"];
 var bs=ks.map(function(x){return btn("η = "+x,function(){mode="rate";k=x;run()},"ghost")}),bb=bk.map(function(x){return btn(x+"장씩",function(){mode="batch";k=x;run()},"ghost")});
 p.append(h("div",{class:"btns"},bs),h("div",{class:"btns"},bb),res);
 function run(){bs.forEach(function(b,i){b.classList.toggle("on",mode==="rate"&&ks[i]===k)});bb.forEach(function(b,i){b.classList.toggle("on",mode==="batch"&&bk[i]===k)});
  var hst=mode==="rate"?R[k]:B[k].h,tr=hst.map(function(r){return r[0]}),va=hst.map(function(r){return r[1]}),ac=hst[hst.length-1][2];
  res.innerHTML="";res.append(chart([["학습 손실",tr,"#ea580c"],["검증 손실",va,"#0f766e"]],{log:true,xl:"에포크 1 → 30",lab:"손실 곡선"}),legend(["학습 손실","검증 손실"],["#ea580c","#0f766e"]),
   kv([["30에포크 뒤 검증 정확도",fmt(ac,3)],["검증 손실",fmt(va[va.length-1],3)]].concat(mode==="batch"?[["노트북 학습 시간",B[k].t+"초"]]:[])),
   verdict(mode==="rate"?(k==="2.0"?"걸음이 너무 커서 손실이 10 위에서 튑니다 — 발산.":k==="0.01"?"걸음이 너무 작아 30에포크로는 한참 모자랍니다.":"알맞은 걸음 — 손실이 빠르게 내려갑니다."):(k==="1005"?"한 에포크에 한 걸음뿐이라 같은 에포크로는 덜 배웁니다.":"에포크마다 여러 걸음을 걸어 빨리 내려갑니다."),!(k==="2.0"||k==="0.01"||k==="1005")))}
 run()};

/* 5 숫자 인식: 혼동 행렬과 틀린 사진 */
X.digits=function(p){var C=D.C||[],mx=0;C.forEach(function(r,i){r.forEach(function(v,j){if(i!==j)mx=Math.max(mx,v)})});
 var rows=[h("tr",{},[h("th",{text:"정답\\판정"})].concat([0,1,2,3,4,5,6,7,8,9].map(function(j){return h("th",{text:j})})))];
 C.forEach(function(r,i){rows.push(h("tr",{},[h("th",{text:i})].concat(r.map(function(v,j){var bg=i===j?"rgba(15,118,110,"+(.15+.6*v/60).toFixed(2)+")":v?"rgba(234,88,12,"+(.25+.6*v/mx).toFixed(2)+")":"#fff";return h("td",{text:v,style:"text-align:center;background:"+bg})}))))});
 var cv=h("div",{style:"display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:12px"});
 (D.wrong||[]).forEach(function(w){var c=h("canvas",{width:8,height:8,style:"width:64px;height:64px;image-rendering:pixelated;border:1px solid #cbd5e1;border-radius:6px"}),x=c.getContext("2d"),im=x.createImageData(8,8);
  for(var i=0;i<64;i++){var v=255-Math.round(parseInt(w[0].charAt(i),17)/16*255);im.data[i*4]=v;im.data[i*4+1]=v;im.data[i*4+2]=v;im.data[i*4+3]=255}x.putImageData(im,0,0);
  cv.append(h("div",{style:"text-align:center;font-size:12px"},[c,h("div",{text:"정답 "+w[1]+" → "+w[2]})]))});
 p.append(h("div",{class:"scroll"},[h("table",{class:"tbl"},rows)]),cv,kv([["시험 정확도(540장)",fmt(D.acc,3)]]),
  verdict("대각선(초록)이 맞힌 수, 나머지(주황)가 헷갈린 수입니다. 8을 1로 읽은 것이 4장으로 가장 많습니다. 아래는 틀린 사진들 — 사람이 봐도 애매한 것이 많습니다.",true))};

/* 6 과적합과 담판 */
X.over=function(p){var O=D.over||{},hh=O.h||[];
 p.append(chart([["학습 손실",hh.map(function(r){return r[0]}),"#ea580c"],["검증 손실",hh.map(function(r){return r[1]}),"#0f766e"]],{log:true,mark:(O.best||1)-1,xl:"에포크 1 → 200",lab:"과적합 곡선"}),legend(["학습 손실","검증 손실","검증 최저(조기 종료)"],["#ea580c","#0f766e","#ca8a04"]),
  kv([["검증 손실 최저",O.best+"에포크"],["시험: 끝까지 · 조기 종료",fmt(O.te_full,3)+" · "+fmt(O.te_es,3)]]),
  bars([["기준선",D.base,"gray",fmt(D.base,3)],["초파리: 소프트맥스(은닉층 없음)",D.soft,"red",fmt(D.soft,3)],["주판봇: 64 → 30 → 10",D.acc,"orange",fmt(D.acc,3)]],1),
  verdict("학습 사진이 적고 신경망이 크면 학습 손실은 끝없이 줄지만 검증 손실은 어느 순간 오릅니다. 그 지점에서 멈추는 것이 조기 종료입니다.",true))};

document.addEventListener("DOMContentLoaded",function(){Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(p){var f=X[p.getAttribute("data-exp")];if(f)try{f(p)}catch(e){console.error(e)}})});
})();
