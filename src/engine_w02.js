/* 2주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W02)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W02||{};
/*COMMON*/
var X={},PAR=D.par||{},PR=D.prior||{},NAMES=(D.sp||SPORDER).map(function(s){return SP[s]});
function gs(x,m,sd){return Math.exp(-(x-m)*(x-m)/(2*sd*sd))/(Math.sqrt(2*Math.PI)*sd)}
function curvePlot(pb,mark,bd){var W=600,H=250,x0=40,w=540,hh=180,lo=.39,hi=.52,Xf=function(v){return x0+w*(v-lo)/(hi-lo)},g="",mx=0,i,A=PAR.Bream,B=PAR.Parkki,ca=[],cb=[];
 for(i=0;i<=140;i++){var v=lo+(hi-lo)*i/140;ca.push(gs(v,A[0],A[1])*pb);cb.push(gs(v,B[0],B[1])*(1-pb));mx=Math.max(mx,ca[i],cb[i])}
 function path(arr,col){return E("path",{d:arr.map(function(y,i){return (i?"L":"M")+Xf(lo+(hi-lo)*i/140).toFixed(1)+" "+(20+hh-hh*y/mx).toFixed(1)}).join(""),fill:"none",stroke:col,"stroke-width":2.6})}
 g+=E("line",{x1:x0,y1:20+hh,x2:x0+w,y2:20+hh,stroke:"#94a3b8"})+path(ca,"#ea580c")+path(cb,"#0369a1");
 if(bd!=null)g+=E("line",{x1:Xf(bd),y1:14,x2:Xf(bd),y2:20+hh,stroke:"#ca8a04","stroke-width":2,"stroke-dasharray":"6 4"})+E("text",{x:Xf(bd)+6,y:28,"font-size":12,fill:"#a16207"},"경계 "+fmt(bd,4));
 if(mark!=null)g+=E("line",{x1:Xf(mark),y1:20,x2:Xf(mark),y2:20+hh,stroke:"#111827","stroke-width":1.5})+E("circle",{cx:Xf(mark),cy:20+hh,r:5,fill:"#111827"});
 for(i=0;i<=4;i++){var t=lo+(hi-lo)*i/4;g+=E("text",{x:Xf(t),y:20+hh+18,"text-anchor":"middle","font-size":11,fill:"#64748b"},fmt(t,3))}
 g+=E("text",{x:x0+w,y:H-6,"text-anchor":"end","font-size":11,fill:"#475569"},"몸높이 비율 r (주황 도미 × P, 파랑 파르키 × P)");
 return svg(W,H,g,"두 종의 r 분포")}
function boundary(pb){var lo=.36,hi=.52;for(var i=0;i<=3200;i++){var v=lo+(hi-lo)*i/3200;if(gs(v,PAR.Bream[0],PAR.Bream[1])*pb>=gs(v,PAR.Parkki[0],PAR.Parkki[1])*(1-pb))return v}return hi}

/* 1 사후확률 계산기 */
X.bayes1d=function(p){var res=h("div",{class:"res"});var r=slider("몸높이 비율 r",.40,.50,.001,.43,function(v){return fmt(v,3)},run);
 p.append(h("div",{class:"ctls"},[r.el]),res);r.init();
 function run(){var x=r.get(),la=gs(x,PAR.Bream[0],PAR.Bream[1]),lb=gs(x,PAR.Parkki[0],PAR.Parkki[1]),post=la/(la+lb);
  res.innerHTML=curvePlot(.5,x,boundary(.5));res.append(kv([["우도 p(r|도미)",fmt(la,2)],["우도 p(r|파르키)",fmt(lb,2)],["P(도미|r) (사전확률 0.5)",fmt(post,3)],["판정",post>=.5?"도미":"파르키"]]),
   verdict(Math.abs(post-.5)<.15?"두 곡선이 겹치는 곳이라 사후확률이 0.5 근처입니다. 이런 물고기는 사람에게 넘기는 편이 안전합니다.":"한쪽 곡선이 훨씬 높아 사후확률이 확실합니다.",Math.abs(post-.5)>=.15))}
 run()};

/* 2 사전확률 */
X.prior=function(p){var res=h("div",{class:"res"});var pb=slider("사전확률 P(도미)",.1,.95,.05,.5,function(v){return fmt(v,2)},run);
 p.append(h("div",{class:"ctls"},[pb.el,h("div",{class:"btns"},[btn("학습 데이터 비율("+fmt(PR.Bream||.75,2)+")",function(){pb.set(Math.round((PR.Bream||.75)*20)/20)})])]),res);pb.init();
 function run(){var b=boundary(pb.get()),T=D.rte||[],ok=0;T.forEach(function(t){if((t[0]>=b)===(t[1]==="Bream"))ok++});
  res.innerHTML=curvePlot(pb.get(),null,b);res.append(kv([["문턱 P(파르키)/P(도미)",fmt((1-pb.get())/pb.get(),3)],["결정경계 r",fmt(b,4)],["시험용 "+T.length+"마리 정확도",fmt(ok/T.length,3)]]),
   verdict("곡선 모양은 그대로이고 높이에 사전확률이 곱해집니다. P(도미)를 올리면 경계가 왼쪽(파르키 쪽)으로 밀려 도미 영역이 넓어집니다.",true))}
 run()};

/* 3 공분산 세 경우 */
X.cases=function(p){var res=h("div",{class:"res"}),k=1,BY=D.bay||[],nm=["① 단위 공분산 σ²I","② 공통 공분산 Σ","③ 일반 공분산 Σᵢ"],a3=[D.acc.case1,D.acc.lda,D.acc.qda];
 var bs=nm.map(function(n,i){return btn(n,function(){k=i;run()},"ghost")});p.append(h("div",{class:"btns"},bs),res);
 function run(){bs.forEach(function(b,i){b.classList.toggle("on",i===k)});var F=BY[k];
  res.innerHTML=mapPlot(D.pts||[],F.g,D.xr,D.yr,SPCOL,"판정 지도");res.append(legend(NAMES,SPCOL),
   kv([["측정값 2개(길이·높이) 시험",fmt(F.acc,3)],["측정값 3개 시험",fmt(a3[k],3)],["경계 모양",k<2?"직선":"곡선(2차)"]]),
   verdict(["모든 종을 같은 동그란 분포로 봅니다 — 평균까지의 거리. 1주 규칙과 같은 꼴입니다.","모든 종이 같은 타원 — 측정값끼리의 상관을 반영해 기울어진 직선 경계.","종마다 다른 타원 — 곡선 경계. 데이터가 적은 종은 타원이 불안정합니다."][k],k===1))}
 run()};

/* 4 측정값을 늘리면 */
X.rank=function(p){var res=h("div",{class:"res"}),n=3,cnt={};(D.tr||[]).forEach(function(r){cnt[r[3]]=(cnt[r[3]]||0)+1});
 var b3=btn("측정값 3개",function(){n=3;run()},"ghost"),b5=btn("측정값 5개",function(){n=5;run()},"ghost");p.append(h("div",{class:"btns"},[b3,b5]),res);
 function run(){b3.classList.toggle("on",n===3);b5.classList.toggle("on",n===5);var q=n*(n+1)/2,tb=h("table",{class:"tbl"});
  tb.innerHTML="<tr><th>종</th><th>학습 마리 Nᵢ</th><th>추정할 숫자(평균 "+n+" + 공분산 "+q+")</th><th>③ 일반 공분산</th></tr>"+SPORDER.map(function(s){var N=cnt[s]||0,ok=N>n;return "<tr><td>"+SP[s]+"</td><td>"+N+"</td><td>"+(n+q)+"</td><td style='color:"+(ok?"#15803d":"#b91c1c")+"'>"+(ok?"추정 가능":"역행렬 없음")+"</td></tr>"}).join("");
  res.innerHTML="";res.append(h("div",{class:"scroll"},[tb]),kv(n===3?[["② 공통 공분산 시험",fmt(D.acc.lda,3)],["③ 일반 공분산 시험",fmt(D.acc.qda,3)]]:[["② 공통 공분산 시험","1.000"],["③ 일반 공분산","학습 실패"]]),
   verdict(n===3?"측정값 3개면 모든 종이 차원보다 데이터가 많아 ③도 학습됩니다(화이트피시 4마리 > 3).":"측정값 5개면 화이트피시(4마리)는 차원 이하라 공분산이 납작해집니다. 모든 종의 데이터를 모은 ②는 안정적입니다(노트북 실행값).",n===3))}
 run()};

/* 5 K-NN 판정 지도 (브라우저 계산) */
X.knn=function(p){var res=h("div",{class:"res"}),P2=D.pts||[],xr=D.xr,yr=D.yr,mu=[0,0,0],sd=[0,0,0],TR=D.tr||[],TE=D.te||[];
 TR.forEach(function(r){for(var j=0;j<3;j++)mu[j]+=r[j]/TR.length});TR.forEach(function(r){for(var j=0;j<3;j++)sd[j]+=Math.pow(r[j]-mu[j],2)/TR.length});sd=sd.map(Math.sqrt);
 var Z2=TE.map(function(r){return [(r[0]-mu[0])/sd[0],(r[1]-mu[1])/sd[1],SPORDER.indexOf(r[3])]});
 function vote(x,y,k){var d=P2.map(function(q,i){return [Math.pow(q[0]-x,2)+Math.pow(q[1]-y,2),q[2]]}).sort(function(a,b){return a[0]-b[0]}).slice(0,k),c={},best=-1,bn=-1;d.forEach(function(e){c[e[1]]=(c[e[1]]||0)+1});
  d.forEach(function(e){if(c[e[1]]>bn){bn=c[e[1]];best=e[1]}});return best}
 var K=slider("이웃 수 K",1,25,1,1,function(v){return v},run);p.append(h("div",{class:"ctls"},[K.el]),res);K.init();
 function run(){var k=K.get(),G=[],GX=40,GY=30;for(var i=0;i<GY;i++){var row=[];for(var j=0;j<GX;j++)row.push(vote(xr[0]+(xr[1]-xr[0])*(j+.5)/GX,yr[0]+(yr[1]-yr[0])*(i+.5)/GY,k));G.push(row)}
  var ok=0;Z2.forEach(function(z){if(vote(z[0],z[1],k)===z[2])ok++});var trok=0;P2.forEach(function(q){if(vote(q[0],q[1],k)===q[2])trok++});
  res.innerHTML=mapPlot(P2,G,xr,yr,SPCOL,"K-NN 판정 지도");res.append(legend(NAMES,SPCOL),kv([["학습 정확도",fmt(trok/P2.length,3)],["시험 정확도(측정값 2개)",fmt(ok/Z2.length,3)]]),
   verdict(k===1?"K = 1: 학습 정확도 1.0(자기 자신이 가장 가까운 이웃) — 경계가 들쭉날쭉합니다.":k>15?"K가 크면 드문 종(화이트피시)의 영역이 사라집니다.":"K를 키우면 외딴 점 하나의 영향이 줄고 경계가 매끈해집니다.",k>1&&k<=15))}
 run()};

/* 6 K · 거리 · 표준화 */
X.knncv=function(p){var res=h("div",{class:"res"}),TR=D.tr||[],TE=D.te||[],std=true,pp=2;
 var K=slider("이웃 수 K",1,25,1,D.best_k||5,function(v){return v},run);
 var bp2=btn("유클리드 (p = 2)",function(){pp=2;run()},"ghost"),bp1=btn("맨해튼 (p = 1)",function(){pp=1;run()},"ghost"),bst=btn("표준화 켬",function(){std=!std;run()},"ghost");
 p.append(h("div",{class:"ctls"},[K.el]),h("div",{class:"btns"},[bp2,bp1,bst]),res);K.init();
 var mu=[0,0,0],sd=[0,0,0];TR.forEach(function(r){for(var j=0;j<3;j++)mu[j]+=r[j]/TR.length});TR.forEach(function(r){for(var j=0;j<3;j++)sd[j]+=Math.pow(r[j]-mu[j],2)/TR.length});sd=sd.map(Math.sqrt);
 function z(r){return [0,1,2].map(function(j){return std?(r[j]-mu[j])/sd[j]:r[j]})}
 function pred(x,k){var zx=z(x),d=TR.map(function(r){var zr=z(r),s=0;for(var j=0;j<3;j++)s+=Math.pow(Math.abs(zr[j]-zx[j]),pp);return [Math.pow(s,1/pp),r[3]]}).sort(function(a,b){return a[0]-b[0]}).slice(0,k),c={},best=null,bn=-1;
  d.forEach(function(e){c[e[1]]=(c[e[1]]||0)+1});d.forEach(function(e){if(c[e[1]]>bn){bn=c[e[1]];best=e[1]}});return best}
 function run(){bp2.classList.toggle("on",pp===2);bp1.classList.toggle("on",pp===1);bst.classList.toggle("on",std);bst.textContent=std?"표준화 켬":"표준화 끔";
  var k=K.get(),a=acc(TE.map(function(r){return pred(r,k)}),TE.map(function(r){return r[3]})),cv=D.cvk||{};
  res.innerHTML="";res.append(bars(Object.keys(cv).map(function(kk){return ["K = "+kk+" (교차검증)",cv[kk],+kk===(D.best_k||5)?"orange":"teal",fmt(cv[kk],3)]}),1),
   kv([["지금 설정 시험 정확도(측정값 3개)",fmt(a,3)],["기준선",fmt(D.acc.base,3)],["③ 일반 공분산 베이즈",fmt(D.acc.qda,3)]]),
   verdict("막대는 학습 데이터 안의 5겹 교차검증(노트북 실행값)입니다. 표준화를 끄면 cm 단위로 큰 길이가 거리를 독차지합니다.",std))}
 run()};

document.addEventListener("DOMContentLoaded",function(){Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(p){var f=X[p.getAttribute("data-exp")];if(f)try{f(p)}catch(e){console.error(e)}})});
})();
