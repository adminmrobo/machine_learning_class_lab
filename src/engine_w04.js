/* 4주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W04)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W04||{};
/*COMMON*/
var X={},Z=D.Z||[],SPI=D.spi||[],XR=[-2.1,2.3],YR=[-2.6,3.4],CL=["#0f766e","#ea580c","#7c3aed","#ca8a04","#db2777","#0891b2","#16a34a","#b91c1c"];
var NAMES=(D.sp||SPORDER).map(function(s){return SP[s]});
function pts(lab){return Z.map(function(z,i){return [z[0],z[1],lab?lab[i]:7]})}
function zplot(lab,extra,cols){return mapPlot(pts(lab),null,XR,YR,cols||CL.slice(0,7).concat(["#64748b"]),"군집 지도",extra).replace("길이(표준화)","몸높이 비율(표준화)").replace("높이(표준화)","몸너비 비율(표준화)")}
function rnd(seed){var a=seed*2654435761>>>0;return function(){a=(a+0x6D2B79F5)>>>0;var t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296}}
function kmeans(P,K,seed,maxIt){var r=rnd(seed+1),n=P.length,d=P[0].length,idx=[],i,j,k;while(idx.length<K){var c=Math.floor(r()*n);if(idx.indexOf(c)<0)idx.push(c)}
 var m=idx.map(function(c){return P[c].slice()}),lab=new Array(n),J=0,hist=[];
 for(var it=0;it<(maxIt||100);it++){J=0;for(i=0;i<n;i++){var b=0,bd=1e18;for(k=0;k<K;k++){var s=0;for(j=0;j<d;j++){var q=P[i][j]-m[k][j];s+=q*q}if(s<bd){bd=s;b=k}}lab[i]=b;J+=bd}hist.push(J);
  var nm=[],cnt=[];for(k=0;k<K;k++){nm.push(new Array(d).fill(0));cnt.push(0)}for(i=0;i<n;i++){cnt[lab[i]]++;for(j=0;j<d;j++)nm[lab[i]][j]+=P[i][j]}
  var moved=false;for(k=0;k<K;k++){if(!cnt[k])continue;for(j=0;j<d;j++){var v=nm[k][j]/cnt[k];if(Math.abs(v-m[k][j])>1e-9)moved=true;m[k][j]=v}}if(!moved)break}
 return {lab:lab,m:m,J:J,hist:hist}}
function ari(a,b){var n=a.length,T={},A={},B={},i,k;for(i=0;i<n;i++){k=a[i]+"_"+b[i];T[k]=(T[k]||0)+1;A[a[i]]=(A[a[i]]||0)+1;B[b[i]]=(B[b[i]]||0)+1}
 function c2(x){return x*(x-1)/2}var s=0,sa=0,sb=0;for(k in T)s+=c2(T[k]);for(k in A)sa+=c2(A[k]);for(k in B)sb+=c2(B[k]);var e=sa*sb/c2(n),mx=(sa+sb)/2;return (s-e)/(mx-e)}

/* 1 정답 색 */
X.concept=function(p){var res=h("div",{class:"res"}),on=false,b=btn("정답 색 켜기",function(){on=!on;run()},"ghost");p.append(h("div",{class:"btns"},[b]),res);
 function run(){b.textContent=on?"정답 색 끄기":"정답 색 켜기";b.classList.toggle("on",on);res.innerHTML=zplot(on?SPI:null);if(on)res.append(legend(NAMES,CL));
  res.append(verdict(on?"색은 정답 종입니다. 군집화에는 쓰지 않고, 끝에서 맞춰 보기만 합니다. 같은 몸 모양의 종은 섞여 있습니다.":"정답 없이 점만 보면 몇 무리로 보이나요? 위(통통)·가운데(보통)·왼쪽 아래(날씬).",true))}
 run()};

/* 2 K-평균 한 걸음씩 (노트북과 같은 시작점) */
X.kmsteps=function(p){var res=h("div",{class:"res"}),S=D.steps||[],k=-1;
 p.append(h("div",{class:"btns"},[btn("한 걸음",function(){k=Math.min(S.length-1,k+1);run()}),btn("끝까지",function(){k=S.length-1;run()}),btn("처음으로",function(){k=-1;run()},"ghost")]),res);
 function run(){var st=k<0?S[0]:S[k],ex="";var W=420,x0=40,y0=10,w=360,hh=290,Xf=function(v){return x0+w*(v-XR[0])/(XR[1]-XR[0])},Yf=function(v){return y0+hh-hh*(v-YR[0])/(YR[1]-YR[0])};
  st.m.forEach(function(m,j){ex+=E("circle",{cx:Xf(m[0]).toFixed(1),cy:Yf(m[1]).toFixed(1),r:9,fill:CL[j],stroke:"#111827","stroke-width":2.5})});
  res.innerHTML=zplot(k<0?null:st.lab,ex);res.append(kv([["반복",k<0?"시작 전":(k+1)+" / "+S.length],["목적함수 J",k<0?"—":fmt(st.J,2)]]),
   verdict(k<0?"큰 동그라미 셋이 시작 대표(데이터 3개)입니다. '한 걸음'을 누르면 가장 가까운 대표로 묶습니다.":k===S.length-1?"더 바뀌지 않아 멈췄습니다. 통통·보통·날씬 세 무리.":"대표가 군집 평균으로 옮겨졌습니다. J가 줄었는지 보세요.",k===S.length-1))}
 run()};

/* 3 시작점 */
X.init=function(p){var res=h("div",{class:"res"});var K=slider("군집 수 K",2,6,1,4,function(v){return v},run),s=slider("시작점(시드)",0,19,1,0,function(v){return v},run);
 p.append(h("div",{class:"ctls"},[K.el,s.el]),res);K.init();s.init();
 function run(){var R=kmeans(Z,K.get(),s.get()),all=[];for(var t=0;t<20;t++)all.push(kmeans(Z,K.get(),t).J);var best=Math.min.apply(null,all);
  res.innerHTML=zplot(R.lab);res.append(kv([["마지막 J",fmt(R.J,2)],["20번 중 가장 작은 J",fmt(best,2)],["반복 횟수",R.hist.length],["정답 일치(ARI)",fmt(ari(R.lab,SPI),3)]]),
   verdict(R.J>best*1.05?"이 시작점은 J가 더 큰 지역 최솟값에서 멈췄습니다. 다른 시작점을 골라 보세요.":"20번 시작 중 가장 작은 J 근처입니다. 그래도 정답 일치가 가장 높다는 보장은 없습니다.",R.J<=best*1.05))}
 run()};

/* 4 K 고르기 */
X.choosek=function(p){var res=h("div",{class:"res"}),J=D.J||{},S=D.sil||{};
 res.append(h("h4",{text:"J (목적함수) — K가 늘면 늘 줄어듦"}),bars(Object.keys(J).map(function(k){return ["K = "+k,J[k],k==="3"?"orange":"teal",fmt(J[k],1)]}),J["1"]),
  h("h4",{text:"실루엣 — 클수록 잘 묶임"}),bars(Object.keys(S).map(function(k){return ["K = "+k,S[k],k==="3"?"orange":"blue",fmt(S[k],3)]}),1),
  verdict("J는 K = 3까지 크게 떨어지고 그 뒤로는 조금씩(팔꿈치), 실루엣은 K = 3에서 가장 큽니다(노트북 실행값).",true));p.append(res)};

/* 5 연결 방식 */
X.hier=function(p){var res=h("div",{class:"res"}),Lk=D.links||{},keys=["single","complete","average","centroid","ward"],nm={single:"최단 연결",complete:"최장 연결",average:"평균 연결",centroid:"중심 연결",ward:"Ward"},k="ward";
 var bs=keys.map(function(x){return btn(nm[x],function(){k=x;run()},"ghost")});p.append(h("div",{class:"btns"},bs),res);
 function run(){bs.forEach(function(b,i){b.classList.toggle("on",keys[i]===k)});var lab=Lk[k].lab.map(function(v){return v-1}),cnt={};lab.forEach(function(v){cnt[v]=(cnt[v]||0)+1});
  res.innerHTML=zplot(lab);res.append(kv([["군집 크기",Object.keys(cnt).map(function(c){return cnt[c]}).sort(function(a,b){return b-a}).join(" · ")],["정답 일치(ARI)",fmt(Lk[k].ari,3)]]),
   verdict(k==="single"?"최단 연결은 가까운 점을 줄줄이 이어, 큰 군집 하나에 몰립니다.":k==="ward"?"Ward는 합쳤을 때 J가 가장 조금 느는 쌍부터 — K-평균과 같은 둥근 군집.":"이 연결 방식은 외딴 두 마리를 한 군집으로 떼어 놓았습니다.",k==="ward"))}
 run()};

/* 6 그림 색 묶기 */
X.segment=function(p){var res=h("div",{class:"res"}),S=D.seg||{},IMG=[];for(var q=0;q<(S.img||"").length;q+=6)IMG.push([parseInt(S.img.substr(q,2),16),parseInt(S.img.substr(q+2,2),16),parseInt(S.img.substr(q+4,2),16)]);S={W:S.W,H:S.H,img:IMG};var px=IMG.map(function(c){return [c[0]/255,c[1]/255,c[2]/255]}),seed=0;
 var K=slider("색 수 K",2,8,1,4,function(v){return v},run);p.append(h("div",{class:"ctls"},[K.el,h("div",{class:"btns"},[btn("다른 시작점",function(){seed++;run()}),btn("10번 중 J 최소",function(){var b=null;for(var t=0;t<10;t++){var R=kmeans(px,K.get(),t,60);if(!b||R.J<b.J){b=R;seed=t}}run()})])]),res);K.init();
 function draw(cv,f){var c=cv.getContext("2d"),im=c.createImageData(S.W,S.H);for(var i=0;i<S.W*S.H;i++){var v=f(i);im.data[i*4]=v[0];im.data[i*4+1]=v[1];im.data[i*4+2]=v[2];im.data[i*4+3]=255}c.putImageData(im,0,0)}
 function run(){var R=kmeans(px,K.get(),seed,60),a=h("canvas",{width:S.W,height:S.H,style:"width:46%;image-rendering:pixelated;border:1px solid #cbd5e1;margin:0 2%"}),b=h("canvas",{width:S.W,height:S.H,style:"width:46%;image-rendering:pixelated;border:1px solid #cbd5e1;margin:0 2%"});
  draw(a,function(i){return S.img[i]});draw(b,function(i){var m=R.m[R.lab[i]];return [m[0]*255,m[1]*255,m[2]*255]});
  res.innerHTML="";res.append(h("div",{style:"text-align:center"},[a,b]),h("p",{class:"note",text:"왼쪽: 원래 그림(잡음 섞임, 이 시리즈에서 코드로 만든 그림) · 오른쪽: 픽셀 3,456개를 색 "+K.get()+"개로 묶은 결과"}),
   kv([["시작점",seed],["마지막 J",fmt(R.J,1)],["반복",R.hist.length]]),verdict("K = 4면 하늘·좌판·물고기 두 색으로 나뉩니다. 시작점에 따라 하늘을 여러 조각으로 나누고 물고기를 놓치기도 합니다.",true))}
 run()};

document.addEventListener("DOMContentLoaded",function(){Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(p){var f=X[p.getAttribute("data-exp")];if(f)try{f(p)}catch(e){console.error(e)}})});
})();
