/* 6주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W06)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W06||{};
/*COMMON*/
var X={},V=D.vote||{},C3="#ea580c",C8="#0891b2";
function comb(n,k){var r=1;for(var i=1;i<=k;i++)r=r*(n-k+i)/i;return r}
function voteOk(p,L){var s=0;for(var k=Math.floor(L/2)+1;k<=L;k++)s+=comb(L,k)*Math.pow(p,k)*Math.pow(1-p,L-k);return s}
function rnd(seed){var a=seed>>>0;return function(){a=(a+0x6D2B79F5)>>>0;var t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296}}

/* 1 다수결 */
X.vote=function(p){var res=h("div",{class:"res"});var a=slider("판단자 한 명의 정확도 p",.3,.9,.01,.6,function(v){return fmt(v,2)},run),L=slider("판단자 수 L(홀수)",1,51,2,21,function(v){return v+"명"},run),r=slider("서로 닮은 정도 ρ",0,1,.05,0,function(v){return fmt(v,2)},run);
 p.append(h("div",{class:"ctls"},[a.el,L.el,r.el]),res);a.init();L.init();r.init();
 function run(){var pp=a.get(),LL=L.get(),rho=r.get(),R=rnd(7),ok=0,n=4000;for(var t=0;t<n;t++){var sh=R()<pp,c=0;for(var j=0;j<LL;j++){var cp=R()<rho;c+=(cp?sh:(R()<pp))?1:0}if(c>LL/2)ok++}
  var ind=voteOk(pp,LL);res.innerHTML="";res.append(kv([["독립일 때 다수결(이항분포 공식)",fmt(ind,3)],["닮은 정도 ρ일 때(모의실험 4,000번)",fmt(ok/n,3)],["혼자",fmt(pp,3)]]),
   bars([["혼자",pp,"gray",fmt(pp,3)],["독립 다수결",ind,ind>pp?"teal":"red",fmt(ind,3)],["ρ = "+fmt(rho,2)+" 다수결",ok/n,ok/n>pp+.01?"orange":"red",fmt(ok/n,3)]],1),
   verdict(pp<=.5?"혼자 0.5보다 못하면 모일수록 더 나빠집니다.":rho>.6?"서로 닮으면 모여도 혼자와 비슷합니다 — 같은 실수를 같이 합니다.":"0.5보다 낫고 서로 다르면, 모일수록 다수결이 좋아집니다.",pp>.5&&rho<=.6))}
 run()};

/* 2 붓스트랩과 배깅 */
X.bag=function(p){var res=h("div",{class:"res"}),seed=1,B=D.bag||{};p.append(h("div",{class:"btns"},[btn("새 붓스트랩 표본",function(){seed++;run()})]),res);
 function run(){var R=rnd(seed*97),n=20,cnt=[],i;for(i=0;i<n;i++)cnt.push(0);for(i=0;i<n;i++)cnt[Math.floor(R()*n)]++;var uniq=cnt.filter(function(c){return c>0}).length,g="";
  for(i=0;i<n;i++){var x=22+i*30;g+=E("rect",{x:x-12,y:20,width:24,height:24,rx:5,fill:cnt[i]?"#ccfbf1":"#f1f5f9",stroke:cnt[i]?"#0f766e":"#cbd5e1"})+E("text",{x:x,y:37,"text-anchor":"middle","font-size":11,fill:"#0f172a"},i+1);
   for(var k=0;k<cnt[i];k++)g+=E("circle",{cx:x,cy:58+k*12,r:4.5,fill:"#0f766e"})}
  res.innerHTML='<div style="max-width:640px;margin:0 auto">'+svg(620,120,g,"붓스트랩 표본")+"</div>";
  var ks=["1","2","5","10","25","50","100"];
  res.append(kv([["사진 20장에서 20번 복원 추출 — 서로 다른 사진",uniq+" / 20 = "+fmt(uniq/20,2)],["이론값(장수가 많을 때) 1 − 1/e","0.632"],["노트북(1,257장)","0.626"]]),
   bars(ks.map(function(k){return ["배깅 "+k+"개",B[k]||0,k==="1"?"gray":"teal",fmt(B[k]||0,3)]}).concat([["(참고) 판단자 하나, 전체 사진",D.bag1||0,"orange",fmt(D.bag1||0,3)]]),1),
   verdict("빠진 사진(회색)과 여러 번 뽑힌 사진(점 여러 개)이 표본마다 달라, 같은 방법이라도 서로 다른 판단자가 됩니다. 아래는 숫자 10개 시험 정확도(노트북 실행값).",true))}
 run()};

/* 3 보팅: 판단자를 켜고 끄며 다수결 */
X.voting=function(p){var res=h("div",{class:"res"}),on=[true,true,true],P=V.P||[],Y=V.y||[],nm=V.names||[];
 var bs=nm.map(function(n,i){return btn(n,function(){on[i]=!on[i];run()},"ghost")});p.append(h("div",{class:"btns"},bs),res);
 function run(){bs.forEach(function(b,i){b.classList.toggle("on",on[i])});var idx=[0,1,2].filter(function(i){return on[i]});
  if(!idx.length){res.innerHTML="";res.append(verdict("판단자를 하나 이상 켜세요.",false));return}
  var ok=0,all=0,one=0;for(var t=0;t<Y.length;t++){var c={},best=-1,bn=0;idx.forEach(function(i){var v=P[i][t];c[v]=(c[v]||0)+1;if(c[v]>bn){bn=c[v];best=v}});if(best===Y[t])ok++;
   var w=idx.every(function(i){return P[i][t]!==Y[t]});if(w)all++;if(idx.some(function(i){return P[i][t]===Y[t]}))one++}
  var single=idx.map(function(i){var o=0;for(var t=0;t<Y.length;t++)if(P[i][t]===Y[t])o++;return o/Y.length});
  res.innerHTML="";res.append(bars(idx.map(function(i,k){return [nm[i]+" 혼자",single[k],"gray",fmt(single[k],3)]}).concat([["켠 판단자의 다수결",ok/Y.length,"teal",fmt(ok/Y.length,3)]]),1),
   kv([["모두 틀린 사진",fmt(all/Y.length,3)],["하나라도 맞힌 사진",fmt(one/Y.length,3)],["(노트북, 540장) 하드 · 소프트 · 가중",fmt(V.hard,3)+" · "+fmt(V.soft,3)+" · "+fmt(V.wsoft,3)]]),
   verdict(idx.length===3?"셋이 서로 다른 사진을 틀려서 다수결이 누구 혼자보다 낫습니다. 동점이면 먼저 나온 답을 씁니다(시험 사진 180장, 브라우저 계산).":idx.length===2?"둘이면 의견이 갈릴 때 정할 방법이 없어 다수결의 이득이 작습니다.":"혼자입니다.",idx.length===3))}
 run()};

/* 4 부스팅 2차원 */
X.boost=function(p){var res=h("div",{class:"res"}),b2=D.b2||{},keys=["1","2","3","5","10","30"],pts=D.pts||[],lab=D.lab||[];
 var s=slider("그루터기 수",0,keys.length-1,1,0,function(v){return keys[v]+"개"},run);p.append(h("div",{class:"ctls"},[s.el]),res);s.init();
 function run(){var k=keys[s.get()],F=b2[k],g="",x0=30,y0=10,w=370,hh=300,G=24,cw=w/G,ch=hh/G;
  for(var r=0;r<G;r++)for(var c=0;c<G;c++){var v=F.g.charAt(r*G+c);g+=E("rect",{x:(x0+c*cw).toFixed(1),y:(y0+r*ch).toFixed(1),width:(cw+.5).toFixed(1),height:(ch+.5).toFixed(1),fill:v==="1"?C3:C8,opacity:.16})}
  g+=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"none",stroke:"#cbd5e1"});
  pts.forEach(function(q,i){var rr=Math.min(10,2+2.4*Math.sqrt(F.w[i]));g+=E("circle",{cx:(x0+w*q[0]).toFixed(1),cy:(y0+hh-hh*q[1]).toFixed(1),r:rr.toFixed(1),fill:lab[i]>0?C3:C8,stroke:"#fff","stroke-width":.7,opacity:.85})});
  g+=E("text",{x:x0+w,y:y0+hh+16,"text-anchor":"end","font-size":11,fill:"#475569"},"PCA 첫째 축")+E("text",{x:x0+4,y:y0+12,"font-size":11,fill:"#475569"},"PCA 둘째 축");
  var mx=Math.max.apply(null,F.w);
  res.innerHTML='<div style="max-width:470px;margin:0 auto">'+svg(420,330,g,"부스팅 2차원 지도").replace("<svg ",'<svg shape-rendering="crispEdges" ')+"</div>";
  res.append(legend(["숫자 3","숫자 8"],[C3,C8]),kv([["학습 정확도",fmt(F.tr,3)],["시험 정확도",fmt(F.te,3)],["가장 무거운 사진의 무게(평균 = 1)",fmt(mx,1)]]),
   verdict("점이 클수록 다음 그루터기가 더 신경 쓰는 사진입니다. 경계 근처의 어려운 사진에 무게가 몰립니다.",+k>=10))}
 run()};

/* 5 AdaBoost 식 */
X.ada=function(p){var res=h("div",{class:"res"}),eps=D.eps||[],al=D.alpha||[],te=D.te||[],tr=D.tr||[],bd=D.bound||[],pix=D.pix||[],x3=D.x3||[],x8=D.x8||[];
 var e=slider("가중 오류 ε",.01,.6,.01,.13,function(v){return fmt(v,2)},run),t=slider("그루터기 수 T",1,200,1,1,function(v){return v+"개"},run);p.append(h("div",{class:"ctls"},[e.el,t.el]),res);e.init();t.init();
 function img(v,hl){var g="";for(var i=0;i<64;i++){var c=255-Math.round(v[i]/16*200);g+=E("rect",{x:(i%8)*14,y:Math.floor(i/8)*14,width:14,height:14,fill:"rgb("+c+","+c+","+c+")",stroke:hl.indexOf(i)>=0?"#dc2626":"none","stroke-width":2.5})}return g}
 function run(){var ee=e.get(),a=.5*Math.log((1-ee)/ee),T=t.get(),hl=pix.slice(0,Math.min(T,20));
  res.innerHTML='<div style="display:flex;gap:18px;justify-content:center;flex-wrap:wrap"><div style="width:140px">'+svg(112,112,img(x3,hl),"평균 3")+'</div><div style="width:140px">'+svg(112,112,img(x8,hl),"평균 8")+"</div></div>";
  res.append(h("p",{class:"note",style:"text-align:center",text:"빨간 테두리 = 앞쪽 그루터기(최대 20개)가 질문한 픽셀 · 왼쪽 평균 3, 오른쪽 평균 8"}),
   kv([["α = ½ ln((1 − ε) / ε)",fmt(a,3)],["틀린 사진 무게 × e^α · 맞힌 사진 × e^(−α)",fmt(Math.exp(a),2)+" · "+fmt(Math.exp(-a),2)],
       ["T번째 그루터기의 ε · α",fmt(eps[T-1],3)+" · "+fmt(al[T-1],3)],["학습 오류 ≤ 한계",fmt(tr[T-1],3)+" ≤ "+fmt(bd[T-1],3)],["시험 정확도",fmt(te[T-1],3)]]),
   verdict(ee>=.5?"ε ≥ 0.5면 α ≤ 0 — 동전 던지기보다 못한 판단자는 발언권이 없거나 반대로 씁니다.":"ε가 작을수록 α가 커집니다. 그루터기를 더할수록 학습 오류의 한계가 줄어듭니다.",ee<.5))}
 run()};

/* 6 배깅 대 부스팅 */
X.compare=function(p){var res=h("div",{class:"res"}),k="clean",A=D.ada||{};var b1=btn("깨끗한 정답",function(){k="clean";run()},"ghost"),b2=btn("정답 15% 오염",function(){k="noisy";run()},"ghost");p.append(h("div",{class:"btns"},[b1,b2]),res);
 function run(){b1.classList.toggle("on",k==="clean");b2.classList.toggle("on",k==="noisy");res.innerHTML="";
  if(k==="clean")res.append(bars([["기준선",.509,"gray","0.509"],["그루터기 하나",.88,"gray","0.880"],["초파리: 그루터기 50개 배깅",.889,"red","0.889"],["주판봇: 그루터기 50개 부스팅",A["50"]||0,"teal",fmt(A["50"]||0,3)],["(참고) 깊은 규칙 50개 배깅",.963,"orange","0.963"]],1),
   verdict("단순한 그루터기는 배깅해도 그대로(편향), 부스팅은 실수를 따라가며 보완합니다.",true));
  else res.append(bars([["부스팅 50개",.852,"red","0.852"],["깊은 규칙 50개 배깅",.944,"teal","0.944"]],1),kv([["오염된 사진(13%)이 받은 무게의 몫","0.41"]]),
   verdict("부스팅은 잘못 적힌 정답까지 '어려운 사진'으로 보고 무게를 몰아줍니다. 정답이 지저분하면 배깅이 안전합니다.",false))}
 run()};

document.addEventListener("DOMContentLoaded",function(){Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(p){var f=X[p.getAttribute("data-exp")];if(f)try{f(p)}catch(e){console.error(e)}})});
})();
