/* 5주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W05)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W05||{};
/*COMMON*/
var X={},DC=["#0f766e","#ea580c","#0891b2","#ca8a04","#7c3aed","#db2777","#16a34a","#b91c1c","#475569","#9333ea"],A=D.acc||{};
var XS=[],YS=D.ys||[];(function(){var s=D.xs||"",n=s.length/64;for(var i=0;i<n;i++){var v=[];for(var j=0;j<64;j++)v.push(parseInt(s[i*64+j],17));XS.push(v)}})();
function rnd(seed){var a=seed*2654435761>>>0;return function(){a=(a+0x6D2B79F5)>>>0;var t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296}}
function gauss(r){var u=r()||1e-9,v=r();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)}
function scatter(P,lab){var W=420,H=330,x0=30,y0=10,w=370,hh=300,g="",lo=[1e9,1e9],hi=[-1e9,-1e9];P.forEach(function(p){for(var j=0;j<2;j++){lo[j]=Math.min(lo[j],p[j]);hi[j]=Math.max(hi[j],p[j])}});
 g+=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"none",stroke:"#cbd5e1"});P.forEach(function(p){var x=x0+8+(w-16)*(p[0]-lo[0])/((hi[0]-lo[0])||1),y=y0+hh-8-(hh-16)*(p[1]-lo[1])/((hi[1]-lo[1])||1);
  g+=E("text",{x:x.toFixed(1),y:(y+4).toFixed(1),"text-anchor":"middle","font-size":11,"font-weight":700,fill:DC[p[2]]},p[2])});
 return '<div style="max-width:480px;margin:0 auto">'+svg(W,H,g,lab||"2차원 지도")+"</div>"}
function loo(P,k){var ok=0;for(var i=0;i<P.length;i++){var d=[];for(var j=0;j<P.length;j++)if(j!==i)d.push([Math.pow(P[i][0]-P[j][0],2)+Math.pow(P[i][1]-P[j][1],2),P[j][2]]);d.sort(function(a,b){return a[0]-b[0]});var c={},b=-1,bn=-1;d.slice(0,k).forEach(function(e){c[e[1]]=(c[e[1]]||0)+1});for(var q in c)if(c[q]>bn){bn=c[q];b=+q}if(b===P[i][2])ok++}return ok/P.length}
function digit(v,size){var c=h("canvas",{width:8,height:8,style:"width:"+(size||120)+"px;height:"+(size||120)+"px;image-rendering:pixelated;border:1px solid #cbd5e1;border-radius:6px;margin:4px"}),x=c.getContext("2d"),im=x.createImageData(8,8);
 for(var i=0;i<64;i++){var t=255-Math.max(0,Math.min(16,v[i]))/16*255;im.data[i*4]=t;im.data[i*4+1]=t;im.data[i*4+2]=t;im.data[i*4+3]=255}x.putImageData(im,0,0);return c}

/* 1 차원의 저주 */
X.curse=function(p){var res=h("div",{class:"res"});var d=slider("차원 d",2,1000,1,2,function(v){return v},run);p.append(h("div",{class:"ctls"},[d.el]),res);d.init();
 function run(){var r=rnd(7),n=300,dim=d.get(),P=[];for(var i=0;i<n;i++){var v=[];for(var j=0;j<dim;j++)v.push(r());P.push(v)}
  var ds=[];for(i=1;i<n;i++){var s=0;for(j=0;j<dim;j++)s+=Math.pow(P[i][j]-P[0][j],2);ds.push(Math.sqrt(s))}var mn=Math.min.apply(null,ds),mx=Math.max.apply(null,ds);
  res.innerHTML="";res.append(kv([["가장 가까운 점까지",fmt(mn,3)],["가장 먼 점까지",fmt(mx,3)],["(먼 − 가까운) ÷ 가까운",fmt((mx-mn)/mn,3)]]),
   bars([["물고기 측정값 3개",.771,"teal","0.771"],["+ 잡음 5개",.667,"blue","0.667"],["+ 잡음 20개",.583,"orange","0.583"],["+ 잡음 50개",.312,"red","0.312"]],1),
   verdict("무작위 점 300개(브라우저 계산). 차원이 커질수록 가장 가까운 점과 가장 먼 점이 비슷해집니다. 아래 막대는 물고기 5-NN 시험 정확도(노트북 실행값).",dim<20))}
 run()};

/* 2 무작위 사영 */
X.project=function(p){var res=h("div",{class:"res"}),seed=1;p.append(h("div",{class:"btns"},[btn("다른 무작위 방향",function(){seed++;run()})]),res);
 function run(){var r=rnd(seed),W=[[],[]];for(var k=0;k<2;k++){var nn=0;for(var j=0;j<64;j++){var g=gauss(r);W[k].push(g);nn+=g*g}nn=Math.sqrt(nn);W[k]=W[k].map(function(v){return v/nn})}
  var P=XS.map(function(x,i){var a=0,b=0;for(var j=0;j<64;j++){a+=W[0][j]*x[j];b+=W[1][j]*x[j]}return [a,b,YS[i]]});
  res.innerHTML=scatter(P,"무작위 사영 지도");res.append(kv([["방향 번호",seed],["이 지도의 5-NN(하나 빼고 맞히기)",fmt(loo(P,5),3)],["64차원 그대로(노트북)",fmt(A.full,3)]]),verdict("숫자(색 글자) 열 개가 뒤섞입니다. 어떤 방향을 고르느냐가 전부입니다.",false))}
 run()};

/* 3 PCA 복원 */
X.pca=function(p){var res=h("div",{class:"res"}),V=D.V30||[],mu=D.mu||[],RT=D.ratio||[];
 var k=slider("시험 사진 번호",0,XS.length-1,1,0,function(v){return v+" (숫자 "+YS[v]+")"},run),m=slider("주성분 수 m",1,30,1,5,function(v){return v+"개"},run);p.append(h("div",{class:"ctls"},[k.el,m.el]),res);k.init();m.init();
 function run(){var x=XS[k.get()],mm=m.get(),c=[],rec=mu.slice(),i,j;for(j=0;j<mm;j++){var s=0;for(i=0;i<64;i++)s+=(x[i]-mu[i])*V[i][j];c.push(s)}
  for(i=0;i<64;i++)for(j=0;j<mm;j++)rec[i]+=V[i][j]*c[j];var e=0;for(i=0;i<64;i++)e+=Math.pow(rec[i]-x[i],2);
  res.innerHTML="";res.append(h("div",{style:"text-align:center"},[digit(x),digit(rec),digit(mu)]),h("p",{class:"note",style:"text-align:center",text:"왼쪽 원래 사진 · 가운데 주성분 "+mm+"개 복원 · 오른쪽 평균 사진 μ"}),
   kv([["설명 비율(누적)",fmt(RT[mm-1]*100,1)+"%"],["픽셀 오차(RMSE)",fmt(Math.sqrt(e/64),2)],["특징 y의 앞 두 값",fmt(c[0],1)+", "+(mm>1?fmt(c[1],1):"—")]]),
   verdict(RT[mm-1]>=.9?"정보 90% 이상 — 숫자를 알아볼 수 있습니다.":"주성분을 늘려 보세요. 21개면 정보 90%입니다.",RT[mm-1]>=.9))}
 run()};

/* 4 PCA 대 LDA */
X.ldapca=function(p){var res=h("div",{class:"res"}),k="pca",M=D.maps||{};var b1=btn("PCA (정답 안 씀)",function(){k="pca";run()},"ghost"),b2=btn("LDA (정답 씀)",function(){k="lda";run()},"ghost");p.append(h("div",{class:"btns"},[b1,b2]),res);
 function run(){b1.classList.toggle("on",k==="pca");b2.classList.toggle("on",k==="lda");res.innerHTML=scatter(M[k],k+" 지도");
  res.append(kv([["2차원 5-NN 시험(540장)",fmt(A[k],3)],["LDA 방향 9개",fmt(A.lda9,3)],["64차원 그대로",fmt(A.full,3)]]),verdict(k==="pca"?"가장 넓게 퍼지는 방향 — 0·4·6은 갈리지만 1·7·9·8은 섞입니다.":"클래스 사이 ÷ 안 퍼짐이 가장 큰 방향 — 같은 2차원인데 더 갈립니다.",k==="lda"))}
 run()};

/* 5 작은 표본 */
X.small=function(p){var res=h("div",{class:"res"});res.append(bars([["S_W 계수 / 64",20/64,"red","20 / 64 — 역행렬 없음"],["PCA(15) → LDA",.741,"teal","0.741"],["축소(규제) LDA",.743,"orange","0.743"],["(참고) 1,257장 LDA 2차원",A.lda,"gray",fmt(A.lda,3)]],1),
 verdict("숫자마다 3장씩 30장(노트북 실행값). 데이터가 차원보다 적으면 S_W가 납작해집니다. PCA로 먼저 줄이거나 대각선을 키워(축소) 안정시킵니다.",true));p.append(res)};

/* 6 지도 비교 */
X.manifold=function(p){var res=h("div",{class:"res"}),M=D.maps||{},keys=["rand","pca","lda","iso","tsne"],nm={rand:"무작위",pca:"PCA",lda:"LDA",iso:"Isomap",tsne:"t-SNE"},k="tsne";
 var bs=keys.map(function(x){return btn(nm[x],function(){k=x;run()},"ghost")});p.append(h("div",{class:"btns"},bs),res);
 function run(){bs.forEach(function(b,i){b.classList.toggle("on",keys[i]===k)});res.innerHTML=scatter(M[k],nm[k]+" 지도");
  res.append(bars(keys.map(function(x){return [nm[x],A[x],x===k?"orange":"teal",fmt(A[x],3)]}).concat([["고전 MDS",A.mds,"gray",fmt(A.mds,3)]]),1),
   verdict(k==="tsne"?"t-SNE는 숫자끼리 섬처럼 모이지만, 새 사진을 넣는 함수가 없습니다(학습·시험을 함께 넣어 그린 지도).":k==="iso"?"Isomap은 이웃 그래프를 따라 잰 거리를 지킵니다.":"직선 방향 사영입니다.",k!=="rand"))}
 run()};

document.addEventListener("DOMContentLoaded",function(){Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(p){var f=X[p.getAttribute("data-exp")];if(f)try{f(p)}catch(e){console.error(e)}})});
})();
