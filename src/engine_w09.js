/* 9주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W09)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W09||{};
/*COMMON*/
var X={},CA="#0f766e",CB="#ea580c",GC=["#0891b2","#ea580c"];
function frame(pts,cols,opt){opt=opt||{};var x0=30,y0=10,w=370,hh=300,g="",Gn=opt.G||40,cw=w/Gn,ch=hh/Gn;
 if(opt.grid)for(var r=0;r<Gn;r++)for(var c=0;c<Gn;c++){var v=+opt.grid.charAt(r*Gn+c);g+=E("rect",{x:(x0+c*cw).toFixed(1),y:(y0+hh-(r+1)*ch).toFixed(1),width:(cw+.5).toFixed(1),height:(ch+.5).toFixed(1),fill:cols[v],opacity:.16})}
 g+=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"none",stroke:"#cbd5e1"});
 var X_=function(v){return x0+w*v},Y_=function(v){return y0+hh-hh*v};
 (opt.lines||[]).forEach(function(L){if(L&&L[0]!=null)g+=E("line",{x1:X_(L[0]).toFixed(1),y1:Y_(L[1]).toFixed(1),x2:X_(L[2]).toFixed(1),y2:Y_(L[3]).toFixed(1),stroke:L[4]||"#ca8a04","stroke-width":L[5]||2.4,"stroke-dasharray":L[6]||null})});
 pts.forEach(function(q){g+=E("circle",{cx:X_(q[0]).toFixed(1),cy:Y_(q[1]).toFixed(1),r:opt.r||3.8,fill:cols[q[2]],stroke:q[3]?"#dc2626":"#fff","stroke-width":q[3]?2.5:.8})});
 g+=E("text",{x:x0+w,y:y0+hh+16,"text-anchor":"end","font-size":11,fill:"#475569"},opt.xl||"")+E("text",{x:x0+4,y:y0+12,"font-size":11,fill:"#475569"},opt.yl||"");
 return '<div style="max-width:470px;margin:0 auto">'+svg(420,330,g,opt.lab||"지도").replace("<svg ",'<svg shape-rendering="'+(opt.grid?"crispEdges":"auto")+'" ')+"</div>"}
function seg(w,b){var P=[];[0,1].forEach(function(x){if(Math.abs(w[1])>1e-9){var y=-(b+w[0]*x)/w[1];if(y>=0&&y<=1)P.push([x,y])}});[0,1].forEach(function(y){if(Math.abs(w[0])>1e-9){var x=-(b+w[1]*y)/w[0];if(x>=0&&x<=1)P.push([x,y])}});return P.length>=2?[P[0][0],P[0][1],P[1][0],P[1][1]]:null}

/* 1 뉴런 하나 */
X.neuron=function(p){var res=h("div",{class:"res"});var w1=slider("w₁",-2,2,.1,.8,function(v){return fmt(v,1)},run),w2=slider("w₂",-2,2,.1,.4,function(v){return fmt(v,1)},run),b=slider("b(편향)",-2,2,.1,-.5,function(v){return fmt(v,1)},run),x1=slider("x₁",-2,2,.5,1,function(v){return fmt(v,1)},run),x2=slider("x₂",-2,2,.5,2,function(v){return fmt(v,1)},run);
 p.append(h("div",{class:"ctls"},[w1.el,w2.el,b.el]),h("div",{class:"ctls"},[x1.el,x2.el]),res);[w1,w2,b,x1,x2].forEach(function(s){s.init()});
 function run(){var z=w1.get()*x1.get()+w2.get()*x2.get()+b.get(),y=z>0?1:0;res.innerHTML="";
  res.append(kv([["가중합 z = w₁x₁ + w₂x₂ + b",fmt(w1.get(),1)+"×"+fmt(x1.get(),1)+" + "+fmt(w2.get(),1)+"×"+fmt(x2.get(),1)+" + "+fmt(b.get(),1)+" = "+fmt(z,2)],["출력 step(z)",y]]),
   verdict(y?"문턱(0)을 넘어 1을 냅니다.":"문턱을 넘지 못해 0입니다. 무게나 편향을 바꿔 보세요.",y===1))}
 run()};

/* 2 퍼셉트론 학습을 한 에포크씩 */
X.percep=function(p){var res=h("div",{class:"res"}),P=(D.bp||{}).pts||[],w=[0,0],b=0,ep=0,last=null,hist=[];
 function epoch(){var e=0;P.forEach(function(q){var x=[q[0]-.5,q[1]-.5],t=q[2]===0?1:0,y=(w[0]*x[0]+w[1]*x[1]+b>0)?1:0;if(y!==t){w[0]+=.1*(t-y)*x[0];w[1]+=.1*(t-y)*x[1];b+=.1*(t-y);e++}});ep++;last=e;hist.push(e);return e}
 p.append(h("div",{class:"btns"},[btn("한 에포크",function(){if(last!==0)epoch();run()}),btn("틀린 수가 0이 될 때까지",function(){var k=0;while(last!==0&&k<5000){epoch();k++}run()},"ghost"),btn("처음부터",function(){w=[0,0];b=0;ep=0;last=null;hist=[];run()},"ghost")]),res);
 function run(){var L=(w[0]||w[1])?seg(w,b-.5*w[0]-.5*w[1]):null,bad=P.map(function(q){var x=[q[0]-.5,q[1]-.5],t=q[2]===0?1:0;return [q[0],q[1],q[2],ep&&((w[0]*x[0]+w[1]*x[1]+b>0?1:0)!==t)?1:0]});
  res.innerHTML=frame(bad,[CA,CB],{lines:[L&&L.concat(["#ca8a04",2.8])],xl:"길이(표준화)",yl:"높이(표준화)",lab:"퍼셉트론의 선"});
  res.append(legend(["도미","파르키"],[CA,CB]),kv([["에포크",ep],["이번 에포크에 틀린 물고기",last==null?"—":last],["w · b",fmt(w[0],2)+", "+fmt(w[1],2)+" · "+fmt(b,2)]]),
   verdict(last===0?ep+"번째 에포크에서 모두 맞혔습니다 — 퍼셉트론은 직선으로 갈리는 데이터면 반드시 멈춥니다(노트북: 86번째).":"빨간 테두리가 지금 선으로 틀리는 물고기입니다. 틀릴 때마다 선이 그쪽으로 움직입니다.",last===0))}
 run()};

/* 3 XOR: 은닉 뉴런 두 개의 문턱을 움직여 보기 */
X.xor=function(p){var res=h("div",{class:"res"});var b1=slider("은닉 ①(OR)의 편향 b₁",-2,0,.1,-.5,function(v){return fmt(v,1)},run),b2=slider("은닉 ②(NAND)의 편향 b₂",0,2.5,.1,1.5,function(v){return fmt(v,1)},run);
 p.append(h("div",{class:"ctls"},[b1.el,b2.el]),res);b1.init();b2.init();
 function run(){var X4=[[0,0],[0,1],[1,0],[1,1]],T=[0,1,1,0],rows=[],ok=0;X4.forEach(function(x,i){var h1=(x[0]+x[1]+b1.get()>0)?1:0,h2=(-x[0]-x[1]+b2.get()>0)?1:0,y=(h1+h2-1.5>0)?1:0;if(y===T[i])ok++;rows.push(["("+x+")",h1,h2,y,T[i],y===T[i]?"⭕":"❌"])});
  res.innerHTML="";res.append(tbl(["입력","h₁ = step(x₁ + x₂ + b₁)","h₂ = step(−x₁ − x₂ + b₂)","출력 step(h₁ + h₂ − 1.5)","정답",""],rows),
   verdict(ok===4?"네 점을 모두 맞혔습니다. 두 은닉 뉴런의 직선 사이(띠)만 1이 됩니다.":"맞힌 점 "+ok+"/4. 두 직선이 (0,1)·(1,0)만 사이에 두도록 편향을 움직여 보세요.",ok===4))}
 function tbl(head,rows){return h("table",{class:"tbl"},[h("tr",{},head.map(function(x){return h("th",{text:x})}))].concat(rows.map(function(r){return h("tr",{},r.map(function(x){return h("td",{text:String(x)})}))})))}
 run()};

/* 4 순전파 */
X.forward=function(p){var res=h("div",{class:"res"}),W1=D.W1||[[0,0,0],[0,0,0]],b1=D.b1||[0,0,0],W2=D.W2||[0,0,0],b2=D.b2||0,mu=D.mu||[0,0],sd=D.sd||[1,1];
 var L=slider("길이(cm)",8,60,.5,30,function(v){return fmt(v,1)+"cm"},run),Hh=slider("높이(cm)",1,19,.1,8,function(v){return fmt(v,1)+"cm"},run);p.append(h("div",{class:"ctls"},[L.el,Hh.el]),res);L.init();Hh.init();
 function run(){var x=[(L.get()-mu[0])/sd[0],(Hh.get()-mu[1])/sd[1]],hs=[0,1,2].map(function(j){return Math.tanh(x[0]*W1[0][j]+x[1]*W1[1][j]+b1[j])}),z=hs[0]*W2[0]+hs[1]*W2[1]+hs[2]*W2[2]+b2,pp=1/(1+Math.exp(-z));
  res.innerHTML="";res.append(kv([["표준화한 입력 x",fmt(x[0],2)+", "+fmt(x[1],2)],["은닉층 h = tanh(W¹ᵀx + b¹)",hs.map(function(v){return fmt(v,3)}).join(", ")],["출력 p = σ(W²ᵀh + b²)",fmt(pp,3)]]),
   bars(hs.map(function(v,j){return ["은닉 뉴런 "+(j+1),Math.abs(v),v>=0?"teal":"orange",fmt(v,3)]}).concat([["횟감일 확률 p",pp,"red",fmt(pp,3)]]),1),
   verdict(pp>=.5?"횟감 등급으로 판정합니다(p ≥ 0.5). 은닉층 13개 매개변수로 만든 계산입니다.":"횟감 등급이 아니라고 판정합니다.",pp>=.5))}
 run()};

/* 5 은닉 뉴런 수 */
X.hidden=function(p){var res=h("div",{class:"res"}),H=D.hid||{},ks=["1","2","3","8"],k="2";var bs=ks.map(function(x){return btn("은닉 "+x+"개",function(){k=x;run()},"ghost")});p.append(h("div",{class:"btns"},bs),res);
 function run(){bs.forEach(function(b,i){b.classList.toggle("on",ks[i]===k)});var m=H[k];res.innerHTML=frame(D.gpts||[],GC,{grid:m.g,lines:(m.lines||[]).map(function(L){return L&&L.concat(["#ca8a04",2,"6 4"])}),xl:"길이(표준화)",yl:"높이(표준화)",lab:"은닉 "+k+"개"});
  res.append(legend(["횟감 아님","횟감(200~700g)"],GC),kv([["학습 · 시험",fmt(m.tr,3)+" · "+fmt(m.te,3)]]),
   bars((D.seeds||[]).map(function(v,i){return ["은닉 2개 · 시작값 "+i,v,v>.9?"teal":"red",fmt(v,3)]}),1),
   verdict(k==="1"?"은닉 1개는 직선 하나 — 퍼셉트론과 같습니다.":k==="2"?"점선 둘이 은닉 뉴런 각각의 경계선 — 띠의 아래·위를 감쌉니다.":k==="8"?"학습에 맞춰 구불구불해져 시험이 떨어졌습니다.":"직선 셋으로 띠를 더 정교하게 감쌉니다.",k==="2"||k==="3"))}
 run()};

/* 6 보편 근사와 담판 */
X.approx=function(p){var res=h("div",{class:"res"}),A=D.ap||{},ks=["1","3","10"],k="3";var bs=ks.map(function(x){return btn("은닉 "+x+"개",function(){k=x;run()},"ghost")});p.append(h("div",{class:"btns"},bs),res);
 function run(){bs.forEach(function(b,i){b.classList.toggle("on",ks[i]===k)});var xs=A.x||[],x0=50,y0=10,w=500,hh=220,g="",X_=function(i){return x0+w*i/(xs.length-1)},Y_=function(v){return y0+hh-hh*(v+2)/4};
  g+=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"none",stroke:"#cbd5e1"});
  function line(a,c,wd){return E("polyline",{points:a.map(function(v,i){return X_(i).toFixed(1)+","+Y_(v).toFixed(1)}).join(" "),fill:"none",stroke:c,"stroke-width":wd})}
  g+=line(A.t||[],"#94a3b8",4)+line(A[k]||[],"#ea580c",2);var e=0;(A.t||[]).forEach(function(v,i){e+=Math.pow(v-A[k][i],2)});
  res.innerHTML='<div style="max-width:600px;margin:0 auto">'+svg(580,240,g,"보편 근사")+"</div>";
  res.append(legend(["목표 곡선(원리 확인용)","은닉 "+k+"개 신경망"],["#94a3b8","#ea580c"]),kv([["RMSE",fmt(Math.sqrt(e/(A.t||[1]).length),3)]]),
   bars([["기준선",D.base,"gray",fmt(D.base,3)],["(참고) 퍼셉트론(직선)",.771,"gray","0.771"],["초파리: 2차 특징 + SVM",D.fly,"red",fmt(D.fly,3)],["주판봇: 다층 퍼셉트론",D.aba,"orange",fmt(D.aba,3)]],1),
   verdict("휘어진 조각(tanh)을 충분히 겹치면 어떤 연속 곡선이든 흉내 냅니다. 아래 막대는 횟감 등급 담판 — 스스로 배운 은닉층이 손으로 만든 특징을 한 마리 차이로 이겼습니다.",true))}
 run()};

document.addEventListener("DOMContentLoaded",function(){Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(p){var f=X[p.getAttribute("data-exp")];if(f)try{f(p)}catch(e){console.error(e)}})});
})();
