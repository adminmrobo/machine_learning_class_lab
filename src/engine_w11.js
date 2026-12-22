/* 11주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W11)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W11||{};
/*COMMON*/
var X={};
function rnd(seed){var a=seed>>>0;return function(){a=(a+0x6D2B79F5)>>>0;var t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296}}
function gauss(r){var u=r()||1e-9,v=r();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)}
function chart(series,o){o=o||{};var W=580,H=o.H||230,x0=56,y0=12,w=W-x0-16,hh=H-y0-34,n=0,lo=1e9,hi=-1e9,f=o.log?function(v){return Math.log10(Math.max(v,1e-6))}:function(v){return v};
 series.forEach(function(s){n=Math.max(n,s[1].length);s[1].forEach(function(v){if(isFinite(v)){lo=Math.min(lo,f(v));hi=Math.max(hi,f(v))}})});if(o.lo!=null)lo=f(o.lo);if(o.hi!=null)hi=f(o.hi);if(hi-lo<1e-9)hi=lo+1;
 var X_=function(i){return x0+w*i/Math.max(1,n-1)},Y_=function(v){return y0+hh-hh*(Math.max(lo,Math.min(hi,f(v)))-lo)/(hi-lo)},g=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"none",stroke:"#cbd5e1"});
 series.forEach(function(s){g+=E("polyline",{points:s[1].map(function(v,i){return X_(i).toFixed(1)+","+Y_(v).toFixed(1)}).join(" "),fill:"none",stroke:s[2],"stroke-width":s[3]||2.2})});
 [lo,hi].forEach(function(v,i){g+=E("text",{x:x0-6,y:(i?y0+10:y0+hh),"text-anchor":"end","font-size":10.5,fill:"#475569"},o.log?fmt(Math.pow(10,v),3):fmt(v,2))});
 g+=E("text",{x:x0+w,y:y0+hh+18,"text-anchor":"end","font-size":11,fill:"#475569"},o.xl||"");
 return h("div",{html:'<div style="max-width:620px;margin:0 auto">'+svg(W,H,g,o.lab||"그래프")+"</div>"})}
function cv8(vals,size,diverge){var c=h("canvas",{width:8,height:8,style:"width:"+(size||96)+"px;height:"+(size||96)+"px;image-rendering:pixelated;border:1px solid #cbd5e1;border-radius:6px"}),x=c.getContext("2d"),im=x.createImageData(8,8),mx=0;
 vals.forEach(function(v){mx=Math.max(mx,Math.abs(v))});mx=mx||1;
 for(var i=0;i<64;i++){var v=vals[i]/mx,r,g,b;if(diverge){if(v>=0){r=255;g=Math.round(255-v*120);b=Math.round(255-v*230)}else{r=Math.round(255+v*200);g=Math.round(255+v*60);b=255}}else{r=g=b=Math.round(255-Math.max(0,v)*255)}
  im.data[i*4]=r;im.data[i*4+1]=g;im.data[i*4+2]=b;im.data[i*4+3]=255}x.putImageData(im,0,0);return c}
var hx=function(s){var a=[];for(var i=0;i<64;i++)a.push(parseInt(s.charAt(i),17)/16);return a};

/* 1 기울기 소실 */
X.vanish=function(p){var res=h("div",{class:"res"}),Dp=D.deep||{},ks=Object.keys(Dp),cs=["#0f766e","#ea580c","#16a34a","#7c3aed"];
 res.append(bars((D.g_sig||[]).map(function(v,i){return [(i+1)+"층 · 시그모이드",v,"red",fmt(v,3)]}),2.5),bars((D.g_relu||[]).map(function(v,i){return [(i+1)+"층 · ReLU + He",v,"teal",fmt(v,3)]}),2.5),
  chart(ks.map(function(k,i){return [k,Dp[k].va,cs[i]]}),{lo:0,hi:1,xl:"에포크 1 → 30 · 검증 정확도",lab:"은닉층 8개 학습"}),legend(ks,cs),
  verdict("시그모이드는 입력 쪽(1층) 기울기가 출력 쪽보다 열두 배 작고, 은닉층 8개 신경망은 30에포크 동안 0.099에서 움직이지 않습니다. ReLU + He, tanh, 배치 정규화는 모두 학습됩니다.",true));p.append(res)};

/* 2 초기화 */
X.init=function(p){var res=h("div",{class:"res"}),act="tanh";var s=slider("무게의 표준편차 × √n",.05,2.5,.05,1,function(v){return fmt(v,2)+"/√n"},run);
 var b1=btn("tanh",function(){act="tanh";run()},"ghost"),b2=btn("ReLU",function(){act="relu";run()},"ghost");p.append(h("div",{class:"btns"},[b1,b2]),h("div",{class:"ctls"},[s.el]),res);s.init();
 function run(){b1.classList.toggle("on",act==="tanh");b2.classList.toggle("on",act==="relu");var r=rnd(5),n=64,B=120,a=[],i,j,k,stds=[];for(i=0;i<B;i++){a.push([]);for(j=0;j<n;j++)a[i].push(gauss(r))}
  for(var L=0;L<8;L++){var W=[];for(j=0;j<n;j++){W.push([]);for(k=0;k<n;k++)W[j].push(gauss(r)*s.get()/Math.sqrt(n))}
   var b=[],sum=0,sq=0;for(i=0;i<B;i++){b.push([]);for(k=0;k<n;k++){var z=0;for(j=0;j<n;j++)z+=a[i][j]*W[j][k];var v=act==="tanh"?Math.tanh(z):Math.max(0,z);b[i].push(v);sum+=v;sq+=v*v}}
   var m=sum/(B*n);stds.push(Math.sqrt(sq/(B*n)-m*m));a=b}
  res.innerHTML="";res.append(bars(stds.map(function(v,i){return [(i+1)+"층 출력 표준편차",Math.min(v,1),v<.02?"red":v>.9&&act==="tanh"?"orange":"teal",fmt(v,4)]}),1),
   verdict(stds[7]<.02?"신호가 층을 지나며 사라졌습니다 — 무게가 너무 작습니다.":act==="tanh"&&stds[7]>.9?"tanh가 −1·1에 붙어 포화되었습니다 — 무게가 너무 큽니다(기울기 ≈ 0).":"층을 지나도 신호가 살아 있습니다. tanh는 1/√n(Xavier), ReLU는 √2/√n(He) 근처가 알맞습니다(브라우저 계산, 너비 64).",stds[7]>=.02&&!(act==="tanh"&&stds[7]>.9)))}
 run()};

/* 3 드롭아웃 */
X.dropout=function(p){var res=h("div",{class:"res"}),seed=1,DR=D.drop||{};var s=slider("끌 비율 p",0,.8,.1,.5,function(v){return fmt(v,1)},run);p.append(h("div",{class:"btns"},[btn("새 마스크",function(){seed++;run()})]),h("div",{class:"ctls"},[s.el]),res);s.init();
 function run(){var r=rnd(seed*31),g="",on=0;for(var i=0;i<16;i++){var keep=r()>=s.get();if(keep)on++;var x=30+(i%8)*68,y=20+Math.floor(i/8)*60;g+=E("circle",{cx:x,cy:y,r:20,fill:keep?"#0f766e":"#e2e8f0",stroke:"#94a3b8"})+E("text",{x:x,y:y+4,"text-anchor":"middle","font-size":11,fill:keep?"#fff":"#94a3b8"},keep?"×"+fmt(1/(1-s.get()),1):"꺼짐")}
  res.innerHTML='<div style="max-width:600px;margin:0 auto">'+svg(560,130,g,"드롭아웃 마스크")+"</div>";
  res.append(kv([["이번 걸음에 켜진 뉴런",on+" / 16"],["켜진 뉴런의 배수 1/(1 − p)",fmt(1/(1-s.get()),2)]]),
   chart([["드롭아웃 0",(DR["0.0"]||{}).vl||[],"#dc2626"],["0.3",(DR["0.3"]||{}).vl||[],"#ea580c"],["0.5",(DR["0.5"]||{}).vl||[],"#16a34a"]],{lo:0,hi:.4,xl:"에포크 1 → 200 · 검증 손실(노트북)",lab:"드롭아웃 검증 손실"}),
   legend(["드롭아웃 0 · 시험 "+fmt((DR["0.0"]||{}).te,3),"0.3 · "+fmt((DR["0.3"]||{}).te,3),"0.5 · "+fmt((DR["0.5"]||{}).te,3)],["#dc2626","#ea580c","#16a34a"]),
   verdict("걸음마다 다른 뉴런이 꺼지므로 신경망은 특정 뉴런에 기대지 못하고 여러 뉴런에 판단을 나눕니다. 판정 때는 모두 켭니다.",true))}
 run()};

/* 4 최적화기: 길쭉한 골짜기에서 세 가지 걸음 */
X.optim=function(p){var res=h("div",{class:"res"}),OP=D.opt||{};var st=slider("걸음 수",5,80,5,40,function(v){return v+"걸음"},run);p.append(h("div",{class:"ctls"},[st.el]),res);st.init();
 function run(){var f=function(x,y){return [x,25*y]},paths={},N=st.get();
  (function(){var x=-4,y=1,P=[[x,y]];for(var i=0;i<N;i++){var g=f(x,y);x-=.07*g[0];y-=.07*g[1];P.push([x,y])}paths.sgd=P})();
  (function(){var x=-4,y=1,vx=0,vy=0,P=[[x,y]];for(var i=0;i<N;i++){var g=f(x,y);vx=.8*vx-.035*g[0];vy=.8*vy-.035*g[1];x+=vx;y+=vy;P.push([x,y])}paths.mom=P})();
  (function(){var x=-4,y=1,m=[0,0],v=[0,0],P=[[x,y]];for(var i=1;i<=N;i++){var g=f(x,y);for(var k=0;k<2;k++){m[k]=.9*m[k]+.1*g[k];v[k]=.999*v[k]+.001*g[k]*g[k]}var mh=[m[0]/(1-Math.pow(.9,i)),m[1]/(1-Math.pow(.9,i))],vh=[v[0]/(1-Math.pow(.999,i)),v[1]/(1-Math.pow(.999,i))];x-=.25*mh[0]/(Math.sqrt(vh[0])+1e-8);y-=.25*mh[1]/(Math.sqrt(vh[1])+1e-8);P.push([x,y])}paths.adam=P})();
  var x0=20,y0=10,w=540,hh=200,X_=function(v){return x0+w*(v+5)/10},Y_=function(v){return y0+hh/2-hh/2*v/1.3},g="";
  for(var c=1;c<=4;c++){g+=E("ellipse",{cx:X_(0),cy:Y_(0),rx:(w/10)*Math.sqrt(2*c*1.4),ry:Math.min(hh/2-2,(hh/2/1.3)*Math.sqrt(2*c*1.4/25)),fill:"none",stroke:"#e2e8f0"})}
  [["sgd","#dc2626"],["mom","#0891b2"],["adam","#16a34a"]].forEach(function(q){g+=E("polyline",{points:paths[q[0]].map(function(pt){return X_(pt[0]).toFixed(1)+","+Y_(Math.max(-1.3,Math.min(1.3,pt[1]))).toFixed(1)}).join(" "),fill:"none",stroke:q[1],"stroke-width":2})});
  g+=E("circle",{cx:X_(0),cy:Y_(0),r:4,fill:"#0f172a"});
  res.innerHTML='<div style="max-width:600px;margin:0 auto">'+svg(580,220,g,"길쭉한 골짜기의 세 걸음")+"</div>";
  var ks=Object.keys(OP);res.append(legend(["SGD","모멘텀","Adam"],["#dc2626","#0891b2","#16a34a"]),
   kv([["마지막 위치 SGD",fmt(paths.sgd[N][0],2)+", "+fmt(paths.sgd[N][1],2)],["모멘텀",fmt(paths.mom[N][0],2)+", "+fmt(paths.mom[N][1],2)],["Adam",fmt(paths.adam[N][0],2)+", "+fmt(paths.adam[N][1],2)]]),
   chart(ks.map(function(k,i){return [k,OP[k],["#dc2626","#0891b2","#16a34a"][i]]}),{lo:0,hi:2.4,xl:"에포크 1 → 30 · 숫자 신경망 검증 손실(노트북)",lab:"최적화기 비교"}),
   verdict("가로로 길쭉한 골짜기(원리 확인용 E = ½(x² + 25y²))에서 SGD는 세로로 튀며 가로로는 느리게, 모멘텀은 관성으로 빨리, Adam은 방향마다 걸음을 맞춰 곧게 갑니다.",true))}
 run()};

/* 5 합성곱 */
X.conv=function(p){var res=h("div",{class:"res"}),IM=(D.imgs||[]).map(hx),YS=D.ys||[],F={"세로 경계":[[1,0,-1],[1,0,-1],[1,0,-1]],"가로 경계":[[1,1,1],[0,0,0],[-1,-1,-1]],"흐리게":[[1/9,1/9,1/9],[1/9,1/9,1/9],[1/9,1/9,1/9]],"선명하게":[[0,-1,0],[-1,5,-1],[0,-1,0]]},fk="세로 경계",ik=0;
 var fb=Object.keys(F).map(function(k){return btn(k,function(){fk=k;run()},"ghost")}),ib=IM.map(function(_,i){return btn("사진 "+(i+1)+" ("+YS[i]+")",function(){ik=i;run()},"ghost")});
 var n=slider("사진 크기 n",5,32,1,8,function(v){return v},run),K=slider("필터 K",1,7,2,3,function(v){return v},run),P=slider("패딩 P",0,3,1,1,function(v){return v},run),S=slider("보폭 S",1,3,1,1,function(v){return v},run);
 p.append(h("div",{class:"btns"},fb),h("div",{class:"btns"},ib),res,h("div",{class:"ctls"},[n.el,K.el,P.el,S.el]));[n,K,P,S].forEach(function(s){s.init()});var szo=h("div",{class:"res"});p.append(szo);
 function run(){fb.forEach(function(b,i){b.classList.toggle("on",Object.keys(F)[i]===fk)});ib.forEach(function(b,i){b.classList.toggle("on",i===ik)});var x=IM[ik],k=F[fk],out=[];
  for(var i=0;i<8;i++)for(var j=0;j<8;j++){var z=0;for(var a=0;a<3;a++)for(var b=0;b<3;b++){var r=i+a-1,c=j+b-1;if(r>=0&&r<8&&c>=0&&c<8)z+=x[r*8+c]*k[a][b]}out.push(z)}
  res.innerHTML="";res.append(h("div",{style:"display:flex;gap:24px;justify-content:center;flex-wrap:wrap;align-items:center"},[h("div",{style:"text-align:center"},[cv8(x,112,false),h("div",{class:"note",text:"입력 8 × 8"})]),h("b",{text:"∗ "+fk+" →"}),h("div",{style:"text-align:center"},[cv8(out,112,true),h("div",{class:"note",text:"출력 8 × 8 (주황 +, 파랑 −)"})])]),
   verdict("필터 창을 사진 위로 한 픽셀씩 밀며 겹친 곳끼리 곱해 더합니다(패딩 1). 같은 필터를 사진 전체에 쓰므로, 어디에 있든 같은 모양에 같은 반응을 합니다.",true));size()}
 function size(){var o=(n.get()+2*P.get()-K.get())/S.get()+1;szo.innerHTML="";szo.append(kv([["출력 크기 (n + 2P − K)/S + 1","("+n.get()+" + "+2*P.get()+" − "+K.get()+")/"+S.get()+" + 1 = "+(Number.isInteger(o)?o:fmt(o,2)+" → "+Math.floor(o))]]))}
 run()};

/* 6 CNN */
X.cnn=function(p){var res=h("div",{class:"res"}),SH=D.sh||{},g=h("div",{style:"display:flex;flex-wrap:wrap;gap:8px;justify-content:center"});
 (D.fmap||[]).forEach(function(m,j){g.append(h("div",{style:"text-align:center;font-size:11px"},[cv8(m,56,false),h("div",{text:"필터 "+(j+1)})]))});
 var rows=[];["-2","-1","0","1","2"].forEach(function(k){rows.push([(+k>0?"+":"")+k+"픽셀 · 다층",SH[k][0],"red",fmt(SH[k][0],3)]);rows.push([(+k>0?"+":"")+k+"픽셀 · CNN",SH[k][1],"teal",fmt(SH[k][1],3)])});
 res.append(g,h("p",{class:"note",style:"text-align:center",text:"학습한 CNN 첫 합성곱 층의 특징 지도 16장(시험 사진 숫자 "+D.y0+")"}),bars(rows,1),
  kv([["매개변수: 다층 · CNN",D.pm+" · "+D.pc],["기준선",fmt(D.base,3)]]),
  verdict("옮기지 않은 사진에서는 다층 신경망 0.970, CNN 0.978. 1픽셀만 옮겨도 다층은 절반 가까이 무너지고 CNN은 덜 무너집니다. 사진을 펴지 않고 2차원 그대로 보는 효과입니다.",true));p.append(res)};

document.addEventListener("DOMContentLoaded",function(){Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(p){var f=X[p.getAttribute("data-exp")];if(f)try{f(p)}catch(e){console.error(e)}})});
})();
