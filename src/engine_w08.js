/* 8주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W08)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W08||{};
/*COMMON*/
var X={},B=D.bp||{},S=D.soft||{},G=D.grade||{},CA="#0f766e",CB="#ea580c",GC=["#0891b2","#ea580c"];
function frame(pts,cols,opt){opt=opt||{};var x0=30,y0=10,w=370,hh=300,g="",Gn=40,cw=w/Gn,ch=hh/Gn;
 if(opt.grid)for(var r=0;r<Gn;r++)for(var c=0;c<Gn;c++){var v=+opt.grid.charAt(r*Gn+c);g+=E("rect",{x:(x0+c*cw).toFixed(1),y:(y0+hh-(r+1)*ch).toFixed(1),width:(cw+.5).toFixed(1),height:(ch+.5).toFixed(1),fill:cols[v],opacity:.16})}
 g+=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"none",stroke:"#cbd5e1"});
 var X_=function(v){return x0+w*v},Y_=function(v){return y0+hh-hh*v};
 (opt.lines||[]).forEach(function(L){if(L&&L[0]!=null)g+=E("line",{x1:X_(L[0]).toFixed(1),y1:Y_(L[1]).toFixed(1),x2:X_(L[2]).toFixed(1),y2:Y_(L[3]).toFixed(1),stroke:L[4]||"#0f172a","stroke-width":L[5]||2,"stroke-dasharray":L[6]||null})});
 pts.forEach(function(q,i){var sv=opt.sv&&opt.sv.indexOf(i)>=0;g+=E("circle",{cx:X_(q[0]).toFixed(1),cy:Y_(q[1]).toFixed(1),r:sv?6:3.8,fill:cols[q[2]],stroke:sv?"#ca8a04":"#fff","stroke-width":sv?2.5:.8})});
 g+=E("text",{x:x0+w,y:y0+hh+16,"text-anchor":"end","font-size":11,fill:"#475569"},opt.xl||"")+E("text",{x:x0+4,y:y0+12,"font-size":11,fill:"#475569"},opt.yl||"");
 return '<div style="max-width:470px;margin:0 auto">'+svg(420,330,g,opt.lab||"지도").replace("<svg ",'<svg shape-rendering="'+(opt.grid?"crispEdges":"auto")+'" ')+"</div>"}
function road(L,c){return [L.m&&L.m.concat([c,2.8]),L.p&&L.p.concat([c,1.4,"6 5"]),L.n&&L.n.concat([c,1.4,"6 5"])]}

/* 1 세 가지 선 */
X.road=function(p){var res=h("div",{class:"res"}),k="SVM",ks=["퍼셉트론","로지스틱(3주)","SVM"],cc={"퍼셉트론":"#dc2626","로지스틱(3주)":"#0891b2","SVM":"#ca8a04"};var bs=ks.map(function(x){return btn(x,function(){k=x;run()},"ghost")});p.append(h("div",{class:"btns"},bs),res);
 function run(){bs.forEach(function(b,i){b.classList.toggle("on",ks[i]===k)});var L=(B.lines||{})[k];if(!L)return;
  res.innerHTML=frame(B.pts||[],[CA,CB],{lines:road(L,cc[k]),sv:k==="SVM"?B.sv:null,xl:"높이 비율(표준화)",yl:"너비 비율(표준화)",lab:k+"의 길"});
  res.append(legend(["도미","강꼬치"],[CA,CB]),kv([["가장 가까운 물고기까지(길의 반폭)",fmt(L.d,3)],["학습 정확도","1.000 (셋 다)"]]),
   verdict(k==="SVM"?"양쪽 모두에서 가장 멀리 떨어진 선 — 굵은 테두리 2마리가 길 가장자리에 닿은 서포트 벡터입니다.":"물고기를 모두 가르지만 한쪽에 바짝 붙어 있습니다. 새 물고기가 조금만 달라도 넘어옵니다.",k==="SVM"))}
 run()};

/* 2 방향을 돌려 가장 넓은 길 찾기 */
X.angle=function(p){var res=h("div",{class:"res"}),P=B.pts||[];var a=slider("길의 방향(각도)",0,179,1,30,function(v){return v+"°"},run);p.append(h("div",{class:"ctls"},[a.el]),res);a.init();
 var best=-1e9,ba=0;for(var t=0;t<180;t++){var m=marg(t);if(m.h>best){best=m.h;ba=t}}
 function marg(t){var th=t*Math.PI/180,nx=Math.cos(th),ny=Math.sin(th),mn0=1e9,mx0=-1e9,mn1=1e9,mx1=-1e9;P.forEach(function(q){var s=nx*q[0]+ny*q[1];if(q[2]===0){mn0=Math.min(mn0,s);mx0=Math.max(mx0,s)}else{mn1=Math.min(mn1,s);mx1=Math.max(mx1,s)}});
  var h1=(mn0-mx1)/2,h2=(mn1-mx0)/2,hh=Math.max(h1,h2),c=h1>=h2?(mn0+mx1)/2:(mn1+mx0)/2;return {h:hh,c:c,nx:nx,ny:ny}}
 function seg(m,off){var c=m.c+off,pts=[];[0,1].forEach(function(x){if(Math.abs(m.ny)>1e-6){var y=(c-m.nx*x)/m.ny;if(y>=0&&y<=1)pts.push([x,y])}});[0,1].forEach(function(y){if(Math.abs(m.nx)>1e-6){var x=(c-m.ny*y)/m.nx;if(x>=0&&x<=1)pts.push([x,y])}});return pts.length>=2?[pts[0][0],pts[0][1],pts[1][0],pts[1][1]]:null}
 function run(){var m=marg(a.get()),ok=m.h>0,L=ok?[seg(m,0),seg(m,m.h),seg(m,-m.h)]:[seg(m,0)];
  res.innerHTML=frame(P,[CA,CB],{lines:[L[0]&&L[0].concat(["#ca8a04",2.8]),L[1]&&L[1].concat(["#ca8a04",1.4,"6 5"]),L[2]&&L[2].concat(["#ca8a04",1.4,"6 5"])],xl:"높이 비율(표준화)",yl:"너비 비율(표준화)",lab:"방향별 가장 넓은 길"});
  res.append(kv([["이 방향의 길 반폭(화면 좌표)",ok?fmt(m.h,3):"가를 수 없음"],["가장 넓은 방향(브라우저 탐색)",ba+"° · "+fmt(best,3)]]),
   verdict(!ok?"이 방향으로는 두 종이 겹칩니다.":Math.abs(a.get()-ba)<=3?"가장 넓은 길입니다 — SVM이 최적화로 찾는 바로 그 길.":"길은 있지만 더 넓은 방향이 있습니다. 각도를 돌려 보세요.",ok&&Math.abs(a.get()-ba)<=3))}
 run()};

/* 3 소프트 마진 */
X.soft=function(p){var res=h("div",{class:"res"}),ks=["0.01","0.1","1","10","10000.0"];var c=slider("C (봐주기 ↔ 엄격)",0,ks.length-1,1,2,function(v){return ks[v].replace(".0","")},run);p.append(h("div",{class:"ctls"},[c.el]),res);c.init();
 function run(){var k=ks[c.get()],s=S[k];res.innerHTML=frame(D.pr||[],[CA,CB],{lines:road(s,"#ca8a04"),sv:s.sv,xl:"길이(표준화)",yl:"높이(표준화)",lab:"C = "+k});
  res.append(legend(["도미","파르키"],[CA,CB]),kv([["길의 폭 2/‖w‖",fmt(s.width,3)],["서포트 벡터(굵은 테두리)",s.sv.length+"마리"],["틀린 물고기",s.err+"마리"]]),
   verdict(+k<.1?"길을 넓게 내고 많이 봐줍니다. 틀린 물고기가 늘어납니다.":+k>100?"거의 봐주지 않습니다. 길이 좁아져 새 물고기에 민감해집니다.":"봐주기와 넓은 길 사이의 균형 — 보통 교차검증으로 C를 고릅니다.",+k>=.1&&+k<=10))}
 run()};

/* 4 특징 공간과 커널 트릭 */
X.mapping=function(p){var res=h("div",{class:"res"}),k="lin";var b1=btn("직선 SVM",function(){k="lin";run()},"ghost"),b2=btn("2차 특징 + 직선 SVM",function(){k="quad";run()},"ghost");
 var x1=slider("x₁",-2,2,.5,1,function(v){return fmt(v,1)},calc),x2=slider("x₂",-2,2,.5,2,function(v){return fmt(v,1)},calc),z1=slider("z₁",-2,2,.5,.5,function(v){return fmt(v,1)},calc),z2=slider("z₂",-2,2,.5,-1,function(v){return fmt(v,1)},calc);
 var tr=h("div",{class:"res"});p.append(h("div",{class:"btns"},[b1,b2]),res,h("div",{class:"ctls"},[x1.el,x2.el,z1.el,z2.el]),tr);x1.init();x2.init();z1.init();z2.init();
 function run(){b1.classList.toggle("on",k==="lin");b2.classList.toggle("on",k==="quad");var g=G[k];res.innerHTML=frame(D.gpts||[],GC,{grid:g.g,xl:"길이(표준화)",yl:"높이(표준화)",lab:"횟감 등급"});
  res.append(legend(["횟감 아님","횟감(200~700g)"],GC),kv([["학습 · 시험",fmt(g.tr,3)+" · "+fmt(g.te,3)],["서포트 벡터",g.sv]]),verdict(k==="lin"?"가운데 띠 모양이라 직선 하나로는 못 가릅니다.":"5차원의 평면 하나가 원래 공간에서는 곡선 두 줄이 됩니다.",k==="quad"))}
 function calc(){var a=[x1.get(),x2.get()],b=[z1.get(),z2.get()],s2=Math.SQRT2,phi=function(v){return [1,s2*v[0],s2*v[1],v[0]*v[0],v[1]*v[1],s2*v[0]*v[1]]},pa=phi(a),pb=phi(b),dot=0;for(var i=0;i<6;i++)dot+=pa[i]*pb[i];
  var K=Math.pow(1+a[0]*b[0]+a[1]*b[1],2);tr.innerHTML="";tr.append(kv([["K(x, z) = (1 + x·z)² — 2차원에서 계산",fmt(K,3)],["φ(x)·φ(z) — 6차원으로 옮겨서 계산",fmt(dot,3)],["φ(x)",pa.map(function(v){return fmt(v,2)}).join(", ")]]),verdict("둘이 언제나 같습니다. 6차원 좌표를 만들지 않고도 그 공간의 내적을 얻는 것이 커널 트릭입니다.",true))}
 run()};

/* 5 커널 종류 */
X.kernel=function(p){var res=h("div",{class:"res"}),ks=["다항식 2차","다항식 3차","RBF γ = 0.1","RBF γ = 1","RBF γ = 10","RBF γ = 100","RBF γ = 1000"],k="RBF γ = 1";var bs=ks.map(function(x){return btn(x,function(){k=x;run()},"ghost")});
 var d=slider("두 물고기 사이 거리² ‖x − z‖²",0,4,.1,1.8,function(v){return fmt(v,1)},calc),gm=slider("γ",0,3,1,1,function(v){return [0.1,1,10,100][v]},calc),kr=h("div",{class:"res"});
 p.append(h("div",{class:"btns"},bs),res,h("div",{class:"ctls"},[d.el,gm.el]),kr);d.init();gm.init();
 function run(){bs.forEach(function(b,i){b.classList.toggle("on",ks[i]===k)});var g=G[k];if(!g)return;res.innerHTML=frame(D.gpts||[],GC,{grid:g.g,xl:"길이(표준화)",yl:"높이(표준화)",lab:k});
  res.append(kv([["학습 · 시험",fmt(g.tr,3)+" · "+fmt(g.te,3)],["서포트 벡터(학습 110마리 중)",g.sv]]),verdict(k==="RBF γ = 1000"?"물고기마다 섬을 만들었습니다 — 외운 경계입니다.":"γ가 클수록 경계가 물고기에 가까이 붙습니다.",k!=="RBF γ = 1000"))}
 function calc(){var gg=[0.1,1,10,100][gm.get()],K=Math.exp(-gg*d.get());kr.innerHTML="";kr.append(kv([["RBF K = exp(−γ‖x − z‖²)",fmt(K,4)]]),verdict(K<.01?"이 γ에서는 이 정도 거리도 '남남'입니다 — 바로 옆 물고기만 영향을 줍니다.":"가까운 물고기끼리 서로 영향을 줍니다.",K>=.01))}
 run();calc()};

/* 6 다중 분류와 담판 */
X.multi=function(p){var res=h("div",{class:"res"});var m=slider("종의 수 M",2,10,1,7,function(v){return v+"종"},run);p.append(h("div",{class:"ctls"},[m.el]),res);m.init();
 function run(){var M=m.get();res.innerHTML="";res.append(kv([["일대다: 이진 SVM 수 M",M],["일대일: 이진 SVM 수 M(M − 1)/2",M*(M-1)/2]]),
  bars([["물고기 7종 일대다",.792,"cyan","0.792"],["물고기 7종 일대일",.812,"teal","0.812"],["횟감 등급 기준선",D.base,"gray",fmt(D.base,3)],["초파리: 2차 특징 + 직선",D.fly,"red",fmt(D.fly,3)],["주판봇: RBF 커널",D.aba,"orange",fmt(D.aba,3)]],1),
  verdict("일대일은 SVM이 많지만 하나하나는 두 종 데이터만 봐서 가볍습니다. 담판은 한 마리 차이 — 커널이 하는 일을 손으로 정확히 해 주면 커널과 같아집니다.",true))}
 run()};

document.addEventListener("DOMContentLoaded",function(){Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(p){var f=X[p.getAttribute("data-exp")];if(f)try{f(p)}catch(e){console.error(e)}})});
})();
