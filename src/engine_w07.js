/* 7주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W07)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W07||{};
/*COMMON*/
var X={},N=D.nodes||[],CLS=(D.cls||[]).map(function(c){return SP[c]||c}),FK={length2_cm:"길이(cm)",height_cm:"높이(cm)",width_cm:"너비(cm)",r:"높이 비율",wr:"너비 비율"},FF=(D.F||[]).map(function(f){return FK[f]||f});
var COL=SPCOL;
function argmax(a){var b=0;for(var i=1;i<a.length;i++)if(a[i]>a[b])b=i;return b}
function ent(c){var s=c.reduce(function(a,b){return a+b},0),h=0;c.forEach(function(v){if(v>0){var p=v/s;h-=p*Math.log2(p)}});return s?h:0}
function gini(c){var s=c.reduce(function(a,b){return a+b},0),g=1;c.forEach(function(v){g-=Math.pow(v/s,2)});return s?g:0}
function mis(c){var s=c.reduce(function(a,b){return a+b},0);return s?1-Math.max.apply(null,c)/s:0}
function plot(pts,grid,G,lab){var x0=30,y0=10,w=370,hh=300,g="",cw=w/G,ch=hh/G;
 if(grid)for(var r=0;r<G;r++)for(var c=0;c<G;c++){var v=+grid.charAt(r*G+c);g+=E("rect",{x:(x0+c*cw).toFixed(1),y:(y0+hh-(r+1)*ch).toFixed(1),width:(cw+.5).toFixed(1),height:(ch+.5).toFixed(1),fill:COL[v],opacity:.18})}
 g+=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"none",stroke:"#cbd5e1"});
 pts.forEach(function(q){g+=E("circle",{cx:(x0+w*q[0]).toFixed(1),cy:(y0+hh-hh*q[1]).toFixed(1),r:3.8,fill:COL[q[2]],stroke:"#fff","stroke-width":.8})});
 g+=E("text",{x:x0+w,y:y0+hh+16,"text-anchor":"end","font-size":11,fill:"#475569"},"높이 비율(표준화)")+E("text",{x:x0+4,y:y0+12,"font-size":11,fill:"#475569"},"너비 비율(표준화)");
 return '<div style="max-width:470px;margin:0 auto">'+svg(420,330,g,lab).replace("<svg ",'<svg shape-rendering="crispEdges" ')+"</div>"}

/* 1 질문을 따라 내려가기 */
X.walk=function(p){var res=h("div",{class:"res"}),Xb=D.Xb||[],yb=D.yb||[];var s=slider("시험 물고기 번호",0,Xb.length-1,1,0,function(v){return (v+1)+"번째 · 정답 "+CLS[yb[v]]},run);p.append(h("div",{class:"ctls"},[s.el]),res);s.init();
 function run(){var x=Xb[s.get()],i=0,steps=[];while(N[i].l>=0){var nd=N[i],yes=x[nd.f]<=nd.th;steps.push([FF[nd.f]+" ≤ "+fmt(nd.th,3)+" ?",fmt(x[nd.f],3)+" → "+(yes?"예":"아니오")]);i=yes?nd.l:nd.r}
  var pred=argmax(N[i].v),ok=pred===yb[s.get()];res.innerHTML="";
  res.append(kv(steps.map(function(t,k){return [(k+1)+"번째 질문: "+t[0],t[1]]}).concat([["판정 (잎에 든 학습 물고기 "+N[i].n+"마리 중 "+N[i].v[pred]+"마리가 이 종)",CLS[pred]]])),
   verdict(ok?"맞혔습니다. 판정 이유를 질문 몇 줄로 그대로 설명할 수 있습니다.":"틀렸습니다 — 정답은 "+CLS[yb[s.get()]]+". 질문 세 번으로는 헷갈리는 종이 남습니다(시험 0.792).",ok))}
 run()};

/* 2 불순도 */
X.impure=function(p){var res=h("div",{class:"res"});var a=slider("농어 수",0,20,1,8,function(v){return v+"마리"},run),b=slider("로치 수",0,20,1,2,function(v){return v+"마리"},run),c=slider("화이트피시 수",0,20,1,0,function(v){return v+"마리"},run);
 p.append(h("div",{class:"ctls"},[a.el,b.el,c.el]),res);a.init();b.init();c.init();
 function run(){var v=[a.get(),b.get(),c.get()];res.innerHTML="";if(!v[0]&&!v[1]&&!v[2]){res.append(verdict("한 마리 이상 넣으세요.",false));return}
  var e=ent(v),g=gini(v),m=mis(v);res.append(bars([["엔트로피 −Σ p log₂ p",e,"teal",fmt(e,3)],["지니 1 − Σ p²",g,"orange",fmt(g,3)],["오분류율 1 − max p",m,"red",fmt(m,3)]],1.6),
   kv([["비율 p",v.map(function(x){return fmt(x/(v[0]+v[1]+v[2]),2)}).join(" · ")],["세 종이 고르면 엔트로피 최대","log₂3 = 1.585"]]),
   verdict(e===0?"한 종뿐 — 더 물을 필요가 없는 잎입니다.":"섞여 있습니다. 질문으로 나눠 이 값을 줄이는 것이 나무의 목표입니다.",e===0))}
 run()};

/* 3 정보 이득 곡선 */
X.split=function(p){var res=h("div",{class:"res"}),C=D.curves||{},keys=D.F||[],k="r";var bs=keys.map(function(x){return btn(FK[x]||x,function(){k=x;s.set&&0;run(true)},"ghost")});
 var s=slider("기준값 위치",0,100,1,50,function(v){return v+"%"},function(){run(false)});p.append(h("div",{class:"btns"},bs),h("div",{class:"ctls"},[s.el]),res);s.init();
 function run(){bs.forEach(function(b,i){b.classList.toggle("on",keys[i]===k)});var cv=C[k]||[],n=cv.length,j=Math.min(n-1,Math.round(s.get()/100*(n-1))),mx=0,bj=0;cv.forEach(function(q,i){if(q[1]>mx){mx=q[1];bj=i}});
  var x0=40,y0=10,w=520,hh=200,g=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"none",stroke:"#cbd5e1"}),pts=cv.map(function(q,i){return (x0+w*i/(n-1)).toFixed(1)+","+(y0+hh-hh*q[1]/0.9).toFixed(1)}).join(" ");
  g+=E("polyline",{points:pts,fill:"none",stroke:"#0f766e","stroke-width":2.2});var xx=x0+w*j/(n-1);g+=E("line",{x1:xx,y1:y0,x2:xx,y2:y0+hh,stroke:"#ea580c","stroke-width":2});
  var bx=x0+w*bj/(n-1);g+=E("line",{x1:bx,y1:y0,x2:bx,y2:y0+hh,stroke:"#ca8a04","stroke-width":1.5,"stroke-dasharray":"5 4"});
  g+=E("text",{x:x0,y:y0+hh+16,"font-size":11,fill:"#475569"},fmt(cv[0][0],3))+E("text",{x:x0+w,y:y0+hh+16,"text-anchor":"end","font-size":11,fill:"#475569"},fmt(cv[n-1][0],3));
  res.innerHTML='<div style="max-width:600px;margin:0 auto">'+svg(580,236,g,"정보 이득 곡선")+"</div>";
  res.append(kv([["질문",(FK[k]||k)+" ≤ "+fmt(cv[j][0],3)+" ?"],["정보 이득",fmt(cv[j][1],3)],["이 특징의 최고",fmt(mx,3)+" (기준 "+fmt(cv[bj][0],3)+")"]]),
   verdict(k==="r"?"모든 특징 중 가장 큰 이득(0.870) — 그래서 첫 질문이 높이 비율입니다.":"이 특징의 최고 이득은 높이 비율(0.870)보다 작습니다. 다른 특징도 눌러 비교해 보세요.",k==="r"))}
 run()};

/* 4 깊이와 경계 */
X.depth=function(p){var res=h("div",{class:"res"}),M=D.maps||{},keys=["1","2","3","4","6","0"],nm={"0":"끝까지"};var s=slider("최대 깊이",0,keys.length-1,1,2,function(v){return nm[keys[v]]||keys[v]},run);
 p.append(h("div",{class:"ctls"},[s.el]),res);s.init();
 function run(){var k=keys[s.get()],m=M[k];res.innerHTML=plot(D.pa||[],m.g,40,"깊이 "+k+" 나무의 영역");res.append(legend(CLS,COL),
  kv([["잎 수",m.leaves],["학습 정확도",fmt(m.tr,3)],["시험 정확도",fmt(m.te,3)]]),
  verdict(m.tr===1?"학습 물고기를 모두 맞혔지만 시험은 그만큼 오르지 않습니다 — 외운 영역이 생겼습니다.":"축에 평행한 선(질문)이 하나씩 늘어납니다.",m.tr<1&&m.te>=.7))}
 run()};

/* 5 숲 */
X.forest=function(p){var res=h("div",{class:"res"}),M=D.maps||{},k="rf",RC=D.rfc||{},IM=D.imp||{};var b1=btn("끝까지 자란 나무 하나",function(){k="0";run()},"ghost"),b2=btn("랜덤 포레스트 300그루",function(){k="rf";run()},"ghost");
 p.append(h("div",{class:"btns"},[b1,b2]),res);
 function run(){b1.classList.toggle("on",k==="0");b2.classList.toggle("on",k==="rf");var m=M[k];res.innerHTML=plot(D.pa||[],m.g,40,k==="rf"?"숲의 영역":"나무 하나의 영역");
  var ks=["1","5","10","25","50","100","300"];
  res.append(kv([["(특징 2개) 학습 · 시험",fmt(m.tr,3)+" · "+fmt(m.te,3)],["(특징 5개) OOB 정확도",fmt(D.oob,3)]]),
   bars(ks.map(function(n){return ["나무 "+n+"그루",RC[n]||0,"teal",fmt(RC[n]||0,3)]}),1),
   bars(Object.keys(IM).sort(function(a,b){return IM[b]-IM[a]}).map(function(f){return [FK[f]+" 중요도",IM[f],"orange",fmt(IM[f],3)]}),.5),
   verdict("나무마다 붓스트랩 표본과 무작위 질문 후보가 달라 서로 덜 닮고, 다수결로 경계가 부드러워집니다. 중요도 1위는 높이 비율.",true))}
 run()};

/* 6 회귀 나무 */
X.regtree=function(p){var res=h("div",{class:"res"}),xs=D.xs||[],st=D.steps||{},k="3",ks=["1","2","3","5"];var bs=ks.map(function(x){return btn("깊이 "+x,function(){k=x;run()},"ghost")});p.append(h("div",{class:"btns"},bs),res);
 function run(){bs.forEach(function(b,i){b.classList.toggle("on",ks[i]===k)});var x0=50,y0=10,w=500,hh=260,lo=xs[0],hi=xs[xs.length-1],ym=2700,g="";
  var X_=function(v){return x0+w*(v-lo)/(hi-lo)},Y_=function(v){return y0+hh-hh*Math.max(0,Math.min(ym,v))/ym};
  g+=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"none",stroke:"#cbd5e1"});
  (D.wpts||[]).forEach(function(q){g+=E("circle",{cx:X_(q[0]).toFixed(1),cy:Y_(q[1]).toFixed(1),r:2.8,fill:"#94a3b8"})});
  function line(a,c,wd){return E("polyline",{points:a.map(function(v,i){return X_(xs[i]).toFixed(1)+","+Y_(v).toFixed(1)}).join(" "),fill:"none",stroke:c,"stroke-width":wd})}
  g+=line(D.kline||[],"#dc2626",1.8)+line(D.rfline||[],"#ca8a04",2)+line(st[k]||[],"#0f766e",2.8);
  [20,40,60].forEach(function(v){g+=E("text",{x:X_(v),y:y0+hh+16,"text-anchor":"middle","font-size":11,fill:"#475569"},v+"cm")});
  g+=E("text",{x:x0+4,y:y0+14,"font-size":11,fill:"#475569"},"무게(g)");
  res.innerHTML='<div style="max-width:600px;margin:0 auto">'+svg(580,290,g,"회귀 나무 계단")+"</div>";
  res.append(legend(["회귀 나무 깊이 "+k,"랜덤 포레스트","부피 공식 k·L·H·W","학습 물고기"],["#0f766e","#ca8a04","#dc2626","#94a3b8"]),
   kv([["시험 RMSE: 깊이 1 · 3 · 5 · 끝까지","188.4 · 116.5 · 107.5 · 95.0 g"],["랜덤 포레스트 · 부피 공식","75.8 · 94.0 g"]]),
   verdict("나무는 잎마다 평균 하나 — 계단입니다. 학습한 가장 큰 물고기를 넘어서면 평평해져, 본 적 없는 크기는 맞히지 못합니다.",false))}
 run()};

document.addEventListener("DOMContentLoaded",function(){Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(p){var f=X[p.getAttribute("data-exp")];if(f)try{f(p)}catch(e){console.error(e)}})});
})();
