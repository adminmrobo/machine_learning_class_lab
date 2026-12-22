/* 12주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W12)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W12||{};
/*COMMON*/
var X={};
function rnd(seed){var a=seed>>>0;return function(){a=(a+0x6D2B79F5)>>>0;var t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296}}
function gauss(r){var u=r()||1e-9,v=r();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)}
function chart(series,o){o=o||{};var W=580,H=o.H||230,x0=56,y0=12,w=W-x0-16,hh=H-y0-34,n=0,lo=1e9,hi=-1e9,f=o.log?function(v){return Math.log10(Math.max(v,1e-14))}:function(v){return v};
 series.forEach(function(s){n=Math.max(n,s[1].length);s[1].forEach(function(v){if(isFinite(v)){lo=Math.min(lo,f(v));hi=Math.max(hi,f(v))}})});if(o.lo!=null)lo=f(o.lo);if(o.hi!=null)hi=f(o.hi);if(hi-lo<1e-9)hi=lo+1;
 var X_=function(i){return x0+w*i/Math.max(1,n-1)},Y_=function(v){return y0+hh-hh*(Math.max(lo,Math.min(hi,f(v)))-lo)/(hi-lo)},g=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"none",stroke:"#cbd5e1"});
 if(o.band)g+=E("rect",{x:X_(o.band[0]),y:y0,width:Math.max(1,X_(o.band[1])-X_(o.band[0])),height:hh,fill:"#fef3c7"});
 series.forEach(function(s){g+=E("polyline",{points:s[1].map(function(v,i){return X_(i).toFixed(1)+","+Y_(v).toFixed(1)}).join(" "),fill:"none",stroke:s[2],"stroke-width":s[3]||2})});
 if(o.mark!=null)g+=E("line",{x1:X_(o.mark),y1:y0,x2:X_(o.mark),y2:y0+hh,stroke:"#ca8a04","stroke-dasharray":"5 4"});
 [lo,hi].forEach(function(v,i){g+=E("text",{x:x0-6,y:(i?y0+10:y0+hh),"text-anchor":"end","font-size":10.5,fill:"#475569"},o.log?Math.pow(10,v).toExponential(0):fmt(v,0))});
 g+=E("text",{x:x0+w,y:y0+hh+18,"text-anchor":"end","font-size":11,fill:"#475569"},o.xl||"");
 return h("div",{html:'<div style="max-width:620px;margin:0 auto">'+svg(W,H,g,o.lab||"그래프")+"</div>"})}

/* 1 시계열과 자기회귀 */
X.series=function(p){var res=h("div",{class:"res"}),S=D.s||[],Y=D.years||[],AR=D.ar||{};var yr=slider("올해",1720,2008,1,1957,function(v){return v+"년"},run),pp=slider("볼 지난 해 수 p",1,22,1,11,function(v){return v+"년"},run);
 p.append(h("div",{class:"ctls"},[yr.el,pp.el]),res);yr.init();pp.init();
 function run(){var i=Y.indexOf(yr.get()),k=pp.get();res.innerHTML="";
  res.append(chart([["흑점 수",S,"#ca8a04",1.6]],{band:[i-k,i-1],mark:i,lo:0,hi:200,xl:"1700 → 2008년(노란 띠 = 보는 창, 점선 = 맞힐 해)",lab:"흑점 수"}),
   kv([["맞힐 해의 실제 흑점 수",S[i]],["창 안의 마지막 해(작년)",S[i-1]]]),
   bars(["1","2","3","5","11","22"].map(function(q){return ["AR("+q+") 시험 RMSE",AR[q],+q===k?"orange":"teal",fmt(AR[q],2)]}).concat([["기준선: 작년 값",D.base_last,"gray",fmt(D.base_last,2)]]),60),
   verdict(k<11?"창이 한 주기(약 11년)보다 짧으면 오르는 중인지 내리는 중인지 덜 압니다.":"창이 한 주기를 덮어 자기회귀가 가장 좋아집니다. 하지만 창 밖의 과거는 볼 수 없습니다.",k>=11))}
 run()};

/* 2 순환 신경망 펼쳐 보기 */
X.rnn=function(p){var res=h("div",{class:"res"}),HS=D.hs||[],XS=D.xseq||[];var t=slider("시점 t",1,XS.length,1,1,function(v){return v+"번째 해"},run);p.append(h("div",{class:"ctls"},[t.el]),res);t.init();
 function run(){var k=t.get()-1,g="",x0=20;for(var i=0;i<XS.length;i++){var x=x0+i*50,on=i<=k;g+=E("rect",{x:x,y:70,width:40,height:30,rx:6,fill:on?(i===k?"#0f766e":"#99f6e4"):"#f1f5f9",stroke:"#94a3b8"})+E("text",{x:x+20,y:90,"text-anchor":"middle","font-size":11,fill:i===k?"#fff":"#0f172a"},"h"+(i+1));
   g+=E("text",{x:x+20,y:125,"text-anchor":"middle","font-size":10.5,fill:"#475569"},fmt(XS[i],2));if(i)g+=E("line",{x1:x-10,y1:85,x2:x,y2:85,stroke:on?"#0f766e":"#cbd5e1","stroke-width":2})}
  g+=E("text",{x:x0,y:145,"font-size":11,fill:"#475569"},"아래 숫자 = 그해 입력(표준화)");
  res.innerHTML='<div style="max-width:600px;margin:0 auto">'+svg(580,155,g,"펼친 순환 신경망")+"</div>";
  res.append(bars(HS[k].map(function(v,j){return ["은닉 "+(j+1),Math.abs(v),v>=0?"teal":"orange",fmt(v,3)]}),1),
   verdict("같은 무게로 한 해씩 읽으며, 은닉 상태 hₜ = tanh(Wₓxₜ + Wₕhₜ₋₁ + b)가 지금까지 읽은 것을 요약합니다. 화살표가 '지난 기억을 넘기는' 연결입니다.",true))}
 run()};

/* 3 시간을 거슬러 역전파 */
X.bptt=function(p){var res=h("div",{class:"res"});var sc=slider("Wₕ의 크기(대략 가장 큰 고윳값)",.3,3,.1,.8,function(v){return fmt(v,1)},run);p.append(h("div",{class:"ctls"},[sc.el]),res);sc.init();
 function run(){var r=rnd(4),H=8,T=40,W=[],i,j,k;for(i=0;i<H;i++){W.push([]);for(j=0;j<H;j++)W[i].push(gauss(r)*sc.get()/Math.sqrt(H))}
  var h_=new Array(H).fill(0),hs=[];for(var t=0;t<T;t++){var nh=[];for(j=0;j<H;j++){var z=gauss(r);for(i=0;i<H;i++)z+=h_[i]*W[i][j];nh.push(Math.tanh(z))}h_=nh;hs.push(nh)}
  var J=[];for(i=0;i<H;i++){J.push(new Array(H).fill(0));J[i][i]=1}var norms=[];
  for(t=T-1;t>0;t--){var A=[];for(i=0;i<H;i++){A.push([]);for(j=0;j<H;j++)A[i].push((1-hs[t][i]*hs[t][i])*W[j][i])}var NJ=[];for(i=0;i<H;i++){NJ.push([]);for(j=0;j<H;j++){var s=0;for(k=0;k<H;k++)s+=J[i][k]*A[k][j];NJ[i].push(s)}}J=NJ;var nr=0;J.forEach(function(row){row.forEach(function(v){nr+=v*v})});norms.push(Math.sqrt(nr))}
  res.innerHTML="";res.append(chart([["기울기 크기",norms,"#dc2626"]],{log:true,xl:"거슬러 간 시점 1 → 39 (로그 눈금)",lab:"시간 역전파 기울기"}),
   kv([["5걸음 앞",norms[4].toExponential(2)],["20걸음 앞",norms[19].toExponential(2)],["39걸음 앞",norms[38].toExponential(2)]]),
   verdict(norms[38]<1e-4?"먼 과거로 갈수록 기울기가 사라집니다 — 오늘의 오차가 40년 전 기억을 고치지 못합니다.":norms[38]>1e2?"기울기가 터지고 있습니다 — 학습이 불안정해집니다(기울기 자르기가 필요).":"기울기가 줄지도 터지지도 않는 좁은 구간입니다. 무게가 조금만 달라져도 벗어납니다.",norms[38]>=1e-4&&norms[38]<=1e2))}
 run()};

/* 4 LSTM의 문 */
X.lstm=function(p){var res=h("div",{class:"res"}),M=D.mem||{};var f=slider("잊음 문 f",0,1,.05,.95,function(v){return fmt(v,2)},run),i=slider("입력 문 i",0,1,.05,.5,function(v){return fmt(v,2)},run),o=slider("출력 문 o",0,1,.05,.6,function(v){return fmt(v,2)},run),c0=slider("지난 기억 c₀",-1,1,.1,.5,function(v){return fmt(v,1)},run),g=slider("새 정보 후보 g",-1,1,.1,.7,function(v){return fmt(v,1)},run),T=slider("몇 걸음 동안 같은 문을 유지",1,60,1,40,function(v){return v+"걸음"},run);
 p.append(h("div",{class:"ctls"},[f.el,i.el,o.el]),h("div",{class:"ctls"},[c0.el,g.el,T.el]),res);[f,i,o,c0,g,T].forEach(function(s){s.init()});
 function run(){var c=f.get()*c0.get()+i.get()*g.get(),hh=o.get()*Math.tanh(c),keep=Math.pow(f.get(),T.get()),avg=function(a){return a?a.reduce(function(s,v){return s+v},0)/a.length:0};
  res.innerHTML="";res.append(kv([["새 기억 c = f·c₀ + i·g",fmt(f.get(),2)+"×"+fmt(c0.get(),1)+" + "+fmt(i.get(),2)+"×"+fmt(g.get(),1)+" = "+fmt(c,3)],["출력 h = o·tanh(c)",fmt(hh,3)],["처음 기억이 "+T.get()+"걸음 뒤에 남는 비율 f^T",keep<1e-4?keep.toExponential(1):fmt(keep,4)]]),
   bars([["T = 10 · RNN",avg(M["10-RNN"]),"red"],["T = 10 · LSTM",avg(M["10-LSTM"]),"teal"],["T = 10 · GRU",avg(M["10-GRU"]),"cyan"],["T = 40 · RNN",avg(M["40-RNN"]),"red"],["T = 40 · LSTM",avg(M["40-LSTM"]),"teal"],["T = 40 · GRU",avg(M["40-GRU"]),"cyan"]].map(function(r){return r.concat([fmt(r[1],3)])}),1),
   verdict(f.get()>=.95?"잊음 문이 1에 가까우면 기억이 곱하기 한 번으로 거의 그대로 다음 걸음에 갑니다. 기울기도 같은 길로 거슬러 흘러 먼 과거까지 닿습니다.":"잊음 문을 낮추면 기억이 빨리 지워집니다. LSTM은 이 문을 데이터로 배워 '언제 잊을지'를 스스로 정합니다.",f.get()>=.95))}
 run()};

/* 5 매개변수 세기 */
X.gru=function(p){var res=h("div",{class:"res"});var n=slider("은닉 크기 n",4,128,4,16,function(v){return v},run),d=slider("입력 크기 d",1,64,1,1,function(v){return v},run);p.append(h("div",{class:"ctls"},[n.el,d.el]),res);n.init();d.init();
 function run(){var N=n.get(),Dd=d.get(),one=(Dd+N+1)*N,r=one,l=4*one,g=3*one+3*N;res.innerHTML="";
  res.append(kv([["RNN (d + n + 1)·n",r],["GRU 3벌 + 편향 한 벌(Keras)",g],["LSTM 4벌",l]]),bars([["RNN",r,"red",String(r)],["GRU",g,"cyan",String(g)],["LSTM",l,"teal",String(l)]],l),
   verdict("문 하나가 무게 한 벌입니다. 노트북(n = 16, d = 1)의 288 · 912 · 1,152와 같습니다. GRU는 LSTM보다 약 1/4 가볍습니다.",true))}
 run()};

/* 6 예측과 담판 */
X.forecast=function(p){var res=h("div",{class:"res"}),FC=D.fc||{},RM=D.rm||{},k="LSTM",ks=["AR","RNN","LSTM","GRU"];var bs=ks.map(function(x){return btn(x==="AR"?"AR(11)":x,function(){k=x;run()},"ghost")});p.append(h("div",{class:"btns"},bs),res);
 function run(){bs.forEach(function(b,i){b.classList.toggle("on",ks[i]===k)});res.innerHTML="";
  res.append(chart([["실제",D.yt||[],"#94a3b8",3],[k,FC[k]||[],"#ea580c",2]],{lo:0,hi:200,xl:"1949 → 2008년",lab:"시험 60년 예측"}),legend(["실제","예측 · "+(k==="AR"?"AR(11)":k)],["#94a3b8","#ea580c"]),
   bars([["기준선: 학습 평균",D.base_mean,"gray",fmt(D.base_mean,2)],["기준선: 작년 값",D.base_last,"gray",fmt(D.base_last,2)]].concat(ks.map(function(q){return [(q==="AR"?"AR(11)":q)+" RMSE",RM[q],q===k?"orange":"teal",fmt(RM[q],2)]})),60),
   verdict("RMSE는 작을수록 좋습니다. 지난 11년이라는 같은 창에서 세 신경망과 가중합 한 번이 19~20으로 비슷하고, AR(11)이 가장 작습니다.",k==="AR"))}
 run()};

document.addEventListener("DOMContentLoaded",function(){Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(p){var f=X[p.getAttribute("data-exp")];if(f)try{f(p)}catch(e){console.error(e)}})});
})();
