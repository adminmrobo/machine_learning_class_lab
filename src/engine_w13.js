/* 13주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W13)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W13||{};
/*COMMON*/
var X={},EX=D.ex||[],SEGC=["#0f766e","#ea580c","#0891b2","#ca8a04","#7c3aed","#db2777","#16a34a","#dc2626","#475569","#9333ea"];
function iou(a,b){var ix=Math.max(0,Math.min(a[0]+8,b[0]+8)-Math.max(a[0],b[0])),iy=Math.max(0,Math.min(a[1]+8,b[1]+8)-Math.max(a[1],b[1])),i=ix*iy;return i/(128-i)}
function scene(img,boxes,opt){opt=opt||{};var cs=opt.cs||10,g="",i;
 for(i=0;i<576;i++){var c;if(opt.seg){var v=opt.seg.charAt(i);c=v==="a"?"#ffffff":SEGC[parseInt(v,11)]}else{var t=255-Math.round(parseInt(img.charAt(i),17)/16*235);c="rgb("+t+","+t+","+t+")"}
  g+=E("rect",{x:(i%24)*cs,y:Math.floor(i/24)*cs,width:cs+.3,height:cs+.3,fill:c})}
 if(opt.grid)[1,2].forEach(function(k){g+=E("line",{x1:k*8*cs,y1:0,x2:k*8*cs,y2:24*cs,stroke:"#94a3b8","stroke-dasharray":"3 3"})+E("line",{x1:0,y1:k*8*cs,x2:24*cs,y2:k*8*cs,stroke:"#94a3b8","stroke-dasharray":"3 3"})});
 (boxes||[]).forEach(function(b){var col=b[4]==="gt"?"#0f172a":b[4]==="raw"?"#ea580c":"#16a34a";g+=E("rect",{x:b[0]*cs,y:b[1]*cs,width:8*cs,height:8*cs,fill:"none",stroke:col,"stroke-width":b[4]==="raw"?1:2.5,"stroke-dasharray":b[4]==="gt"?"5 3":null});
  if(b[4]!=="raw")g+=E("text",{x:b[0]*cs+2,y:b[4]==="gt"?b[1]*cs+8*cs-3:b[1]*cs+12,"font-size":12,"font-weight":700,fill:col},String(b[2])+(b[3]!=null&&b[4]!=="gt"?" "+fmt(b[3],2):""))});
 return '<div style="width:'+(24*cs)+'px;max-width:100%">'+svg(24*cs,24*cs,g,opt.lab||"장면").replace("<svg ",'<svg shape-rendering="crispEdges" ')+"</div>"}
function row(htmls){return h("div",{style:"display:flex;gap:16px;justify-content:center;flex-wrap:wrap",html:htmls.join("")})}
var gtb=function(e){return e.gt.map(function(b){return [b[0],b[1],b[2],null,"gt"]})};

/* 1 IoU */
X.iou=function(p){var res=h("div",{class:"res"});var dx=slider("둘째 상자 가로 어긋남",-8,8,1,2,function(v){return v+"픽셀"},run),dy=slider("세로 어긋남",-8,8,1,0,function(v){return v+"픽셀"},run);p.append(h("div",{class:"ctls"},[dx.el,dy.el]),res);dx.init();dy.init();
 function run(){var a=[8,8],b=[8+dx.get(),8+dy.get()],v=iou(a,b),cs=12,g=E("rect",{x:0,y:0,width:24*cs,height:24*cs,fill:"#f8fafc"});
  g+=E("rect",{x:a[0]*cs,y:a[1]*cs,width:8*cs,height:8*cs,fill:"rgba(15,118,110,.25)",stroke:"#0f766e","stroke-width":2})+E("rect",{x:b[0]*cs,y:b[1]*cs,width:8*cs,height:8*cs,fill:"rgba(234,88,12,.25)",stroke:"#ea580c","stroke-width":2});
  var ix=Math.max(0,8-Math.abs(dx.get())),iy=Math.max(0,8-Math.abs(dy.get()));
  res.innerHTML="";res.append(h("div",{style:"max-width:300px;margin:0 auto;width:100%",html:svg(24*cs,24*cs,g,"IoU 그림")}),kv([["겹친 넓이",ix+" × "+iy+" = "+ix*iy],["합친 넓이","64 + 64 − "+ix*iy+" = "+(128-ix*iy)],["IoU",fmt(v,3)]]),
   verdict(v>=.5?"IoU ≥ 0.5 — 탐지 평가에서 '맞힌 상자'로 칩니다.":"IoU < 0.5 — 자리를 잘못 짚은 상자로 칩니다. 상자 둘레의 2픽셀만 어긋나도 IoU는 0.6입니다.",v>=.5))}
 run()};

/* 2 슬라이딩 윈도우와 NMS */
X.slide=function(p){var res=h("div",{class:"res"}),raw=D.raw0||[],e=EX[0];var th=slider("점수 기준",.5,1,.01,.5,function(v){return fmt(v,2)},run),nt=slider("NMS 겹침 기준",.1,.9,.05,.3,function(v){return fmt(v,2)},run);
 p.append(h("div",{class:"ctls"},[th.el,nt.el]),res);th.init();nt.init();
 function run(){var c=raw.filter(function(d){return d[3]>=th.get()}).sort(function(a,b){return b[3]-a[3]}),keep=[];c.forEach(function(d){if(keep.every(function(k){return iou(d,k)<nt.get()}))keep.push(d)});
  res.innerHTML="";res.append(row([scene(e.img,gtb(e).concat(c.map(function(d){return [d[0],d[1],d[2],d[3],"raw"]})),{lab:"후보"}),scene(e.img,gtb(e).concat(keep.map(function(d){return [d[0],d[1],d[2],d[3],"pr"]})),{lab:"NMS 뒤"})]),
   kv([["물어본 창",D.nwin+"개"],["점수 기준 이상 후보",c.length+"개"],["NMS 뒤 남은 상자",keep.length+"개 (정답 "+e.gt.length+"개)"]]),
   verdict(keep.length===e.gt.length?"숫자마다 상자 하나씩 남았습니다. 점선 = 정답, 초록 = 남은 예측, 주황 = 후보.":"정답 수와 다릅니다. NMS 기준을 너무 높이면 겹친 후보가 남고, 너무 낮추면 붙어 있는 다른 숫자까지 지울 수 있습니다.",keep.length===e.gt.length))}
 run()};

/* 3 정밀도·재현율 곡선 */
X.pr=function(p){var x0=50,y0=12,w=500,hh=250,g=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"none",stroke:"#cbd5e1"}),X_=function(v){return x0+w*v},Y_=function(v){return y0+hh-hh*v};
 [[D.pr_s||[],"#dc2626"],[D.pr_g||[],"#16a34a"]].forEach(function(q){g+=E("polyline",{points:q[0].map(function(pt){return X_(pt[0]).toFixed(1)+","+Y_(pt[1]).toFixed(1)}).join(" "),fill:"none",stroke:q[1],"stroke-width":2.4})});
 [0,.5,1].forEach(function(v){g+=E("text",{x:X_(v),y:y0+hh+16,"text-anchor":"middle","font-size":11,fill:"#475569"},v)+E("text",{x:x0-6,y:Y_(v)+4,"text-anchor":"end","font-size":11,fill:"#475569"},v)});
 g+=E("text",{x:x0+w,y:y0+hh+30,"text-anchor":"end","font-size":11,fill:"#475569"},"재현율 →")+E("text",{x:x0+4,y:y0+12,"font-size":11,fill:"#475569"},"정밀도");
 p.append(h("div",{class:"res"},[h("div",{style:"max-width:600px;margin:0 auto;width:100%",html:svg(580,300,g,"정밀도·재현율 곡선")}),legend(["슬라이딩 윈도우 AP "+fmt(D.ap_s,3),"격자 탐지기 AP "+fmt(D.ap_g,3)],["#dc2626","#16a34a"]),
  kv([["슬라이딩 · 정밀도 / 재현율",fmt(D.p_s,3)+" / "+fmt(D.r_s,3)],["격자 · 정밀도 / 재현율",fmt(D.p_g,3)+" / "+fmt(D.r_g,3)],["시험 장면 속 숫자",D.npos+"개"]]),
  verdict("점수 높은 예측부터 하나씩 받아들이며 정밀도와 재현율을 찍은 곡선입니다. 곡선이 오른쪽 위에 오래 머물수록(넓이가 클수록) 좋은 탐지기 — 그 넓이를 요약한 값이 AP입니다.",true)]))};

/* 4 격자 탐지기 대 슬라이딩 윈도우 */
X.grid=function(p){var res=h("div",{class:"res"}),k=3;var bs=EX.map(function(_,i){return btn("장면 "+(i+1),function(){k=i;run()},"ghost")});p.append(h("div",{class:"btns"},bs),res);
 function run(){bs.forEach(function(b,i){b.classList.toggle("on",i===k)});var e=EX[k];res.innerHTML="";
  res.append(row([scene(e.img,gtb(e).concat(e.sl.map(function(d){return d.concat(["pr"])})),{lab:"슬라이딩 윈도우"}),scene(e.img,gtb(e).concat(e.gr.map(function(d){return d.concat(["pr"])})),{lab:"격자 탐지기",grid:true})]),
   h("p",{class:"note",style:"text-align:center",text:"왼쪽 슬라이딩 윈도우(289번 묻기) · 오른쪽 격자 탐지기(한 번에, 점선 = 3 × 3 격자) · 점선 상자 = 정답"}),
   verdict("같은 장면에 두 탐지기를 썼습니다. 격자 탐지기는 구역마다 '있나·무엇·어디'를 한 번에 냅니다.",true))}
 run()};

/* 5 분할 */
X.seg=function(p){var res=h("div",{class:"res"}),k=0,IO=D.ious||[];var bs=EX.map(function(_,i){return btn("장면 "+(i+1),function(){k=i;run()},"ghost")});p.append(h("div",{class:"btns"},bs),res);
 function run(){bs.forEach(function(b,i){b.classList.toggle("on",i===k)});var e=EX[k];res.innerHTML="";
  res.append(row([scene(e.img,gtb(e),{lab:"장면과 정답"}),scene(e.img,[],{seg:e.seg,lab:"픽셀 분할"})]),legend(["0","1","2","3","4","5","6","7","8","9"],SEGC),
   bars(IO.slice(0,10).map(function(v,c){return ["숫자 "+c+" IoU",v,v>=.7?"teal":"orange",fmt(v,2)]}),1),
   kv([["픽셀 정확도",fmt(D.pixacc,3)],["배경 픽셀 비율",fmt(D.bgfrac,3)]]),
   verdict("픽셀마다 숫자 색을 칠했습니다(흰색 = 배경). 픽셀 정확도 "+fmt(D.pixacc,3)+"는 배경이 "+fmt(D.bgfrac*100,1)+"%라 높아 보일 뿐, 숫자별 IoU를 봐야 합니다.",true))}
 run()};

/* 6 전이학습과 담판 */
X.transfer=function(p){var T=D.tl||{};p.append(h("div",{class:"res"},[bars([["처음부터(50장)",T.scratch,"red",fmt(T.scratch,3)],["전이학습(0~4의 필터를 빌림)",T.tl,"teal",fmt(T.tl,3)],["전이학습 + 좌우 1픽셀 증강",T.tla,"cyan",fmt(T.tla,3)]],1),
 bars([["기준선(아홉 자리에 가장 흔한 숫자)",D.ap_b,"gray",fmt(D.ap_b,3)],["초파리: 슬라이딩 윈도우 AP",D.ap_s,"red",fmt(D.ap_s,3)],["주판봇: 격자 탐지기 AP",D.ap_g,"orange",fmt(D.ap_g,3)]],1),
 kv([["분류기 매개변수 · 장면당 실행",D.pc+" · "+D.nwin+"번"],["격자 탐지기 매개변수 · 장면당 실행",D.pg+" · 1번"]]),
 verdict("위: 숫자 5~9를 숫자마다 10장만으로 배울 때, 0~4에서 배운 필터를 빌리면 처음부터보다 낫습니다(시험 "+T.n+"장). 아래: 탐지 담판.",true)]))};

document.addEventListener("DOMContentLoaded",function(){Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(p){var f=X[p.getAttribute("data-exp")];if(f)try{f(p)}catch(e){console.error(e)}})});
})();
