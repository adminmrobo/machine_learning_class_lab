/* 최종 보스 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(WFIN)을 씁니다. */
(function(){
"use strict";
var D=window.WFIN||{};
/*COMMON*/
var X={};
function digit(px,lab){var cs=7,g="";for(var i=0;i<64;i++){var v=px[i];g+=E("rect",{x:(i%8)*cs,y:Math.floor(i/8)*cs,width:cs,height:cs,fill:"rgb("+Math.round(255-230*v)+","+Math.round(255-230*v)+","+Math.round(255-220*v)+")"})}
 return '<figure style="margin:0;text-align:center;width:64px">'+svg(56,56,g,lab)+'<figcaption style="font-size:.78rem;line-height:1.35">'+lab+"</figcaption></figure>"}

X.a=function(p){var A=D.a||{};
 p.append(bars([["시아판 — 깨끗한 시험 사진",A.sia_clean,"gray",fmt(A.sia_clean,3)],["시아판 — X1 카메라 사진",A.sia_cam,"red",fmt(A.sia_cam,3)],["모아판 — 깨끗한 시험 사진",A.moa_clean,"gray",fmt(A.moa_clean,3)],["모아판 — X1 카메라 사진",A.moa_cam,"teal",fmt(A.moa_cam,3)]],1),
  h("p",{class:"note",text:"시아판이 틀리고 모아판이 맞힌 카메라 사진(1픽셀씩 어긋남)"}),
  h("div",{style:"display:flex;flex-wrap:wrap;gap:12px;justify-content:center",html:(A.ex||[]).map(function(e){return digit(e.img,"정답 "+e.y+"<br>시아 "+e.sia+" · 모아 "+e.moa)}).join("")}),
  verdict("깨끗한 사진만 보면 시아판이 높지만, 의뢰서가 말한 흔들린 사진에서는 시아판이 무너집니다. 다층 신경망은 픽셀 자리마다 따로 무게를 배워, 한 픽셀만 옮겨도 다른 사진으로 봅니다(11주).",false))};

X.b=function(p){var B=D.b||{},yrs=B.years||[],Wd=580,Hd=260,pl=46,g="",mx=Math.max.apply(null,(B.true||[1]).concat(B.sia||[],B.moa||[]))*1.08,mn=Math.min(0,Math.min.apply(null,(B.sia||[0]).concat(B.moa||[0])));
 var Xf=function(i){return pl+(Wd-pl-12)*i/Math.max(1,yrs.length-1)},Yf=function(v){return 10+(Hd-40)*(1-(v-mn)/(mx-mn))};
 [0,50,100,150,200].forEach(function(t){if(t<=mx)g+=E("line",{x1:pl,y1:Yf(t),x2:Wd-12,y2:Yf(t),stroke:"#e2e8f0"})+E("text",{x:pl-6,y:Yf(t)+4,"text-anchor":"end","font-size":10,fill:"#64748b"},t)});
 yrs.forEach(function(y,i){if(i%5===0)g+=E("text",{x:Xf(i),y:Hd-12,"text-anchor":"middle","font-size":10,fill:"#64748b"},y)});
 [["true","#0f172a",2.6],["sia","#dc2626",2],["moa","#0f766e",2]].forEach(function(s){var v=B[s[0]]||[];g+=E("path",{d:v.map(function(z,i){return (i?"L":"M")+Xf(i).toFixed(1)+" "+Yf(z).toFixed(1)}).join(""),fill:"none",stroke:s[1],"stroke-width":s[2]})});
 p.append(h("div",{html:'<div style="max-width:600px;margin:0 auto">'+svg(Wd,Hd,g,"1980년 이후 흑점 수와 두 예측")+"</div>"}),legend(["실제 흑점 수","시아판(구할 수 있는 값으로)","모아판(지난 11년 값)"],["#0f172a","#dc2626","#0f766e"]),
  bars([["시아판 보고(검증, 해를 섞음)",B.sia_val,"gray",fmt(B.sia_val,1)],["시아판 실제로 써 보면",B.sia_use,"red",fmt(B.sia_use,1)],["작년 값 그대로(기준선)",B.naive,"orange",fmt(B.naive,1)],["모아판 보고(시간 순서 검증)",B.moa_val,"gray",fmt(B.moa_val,1)],["모아판 실제로 써 보면",B.moa_use,"teal",fmt(B.moa_use,1)]],60),
  verdict("RMSE(작을수록 좋음). 시아판의 검증 숫자는 미래 값이 섞인 특징 덕분이라, 연말에 실제로 구할 수 있는 값으로 바꾸자 기준선보다 나빠졌습니다. 모아판은 보고한 숫자보다 실제가 오히려 나았습니다.",false))};

X.c=function(p){var C=D.c||{},cs=40,NR=4,NC=12,g="",gap={};(C.gap||[]).forEach(function(q){gap[q[0]+","+q[1]]=1});
 for(var r=0;r<NR;r++)for(var c=0;c<NC;c++)g+=E("rect",{x:2+c*cs,y:2+r*cs,width:cs-2,height:cs-2,rx:5,fill:gap[r+","+c]?"#fecaca":"#f8fafc",stroke:"#cbd5e1"});
 g+=E("text",{x:2+cs/2,y:2+3*cs+cs/2+6,"text-anchor":"middle","font-size":15,"font-weight":800,fill:"#0369a1"},"S")+E("text",{x:2+11*cs+cs/2,y:2+3*cs+cs/2+6,"text-anchor":"middle","font-size":15,"font-weight":800,fill:"#15803d"},"G");
 [["sia_path","#dc2626",-3],["moa_path","#0f766e",3]].forEach(function(s){var P=C[s[0]]||[];g+=E("path",{d:P.map(function(z,i){return (i?"L":"M")+(2+z[1]*cs+cs/2+s[2])+" "+(2+z[0]*cs+cs/2+s[2])}).join(""),fill:"none",stroke:s[1],"stroke-width":4,opacity:.85})});
 p.append(h("div",{html:'<div style="width:'+(NC*cs+4)+'px;max-width:100%;margin:0 auto">'+svg(NC*cs+4,NR*cs+4,g,"두 답안이 배운 길")+"</div>"}),legend(["시아판(미끄러짐 없는 시뮬레이터)","모아판(미끄러짐 10%를 넣은 시뮬레이터)"],["#dc2626","#0f766e"]),
  bars([["시아판 — 시뮬레이터에서",-C.sia_sim,"gray",fmt(C.sia_sim,1)],["시아판 — 실제 창고",-C.sia_real,"red",fmt(C.sia_real,1)],["모아판 — 실제 창고",-C.moa_real,"teal",fmt(C.moa_real,1)]],60),
  kv([["틈에 빠진 운반 비율(1,000번)","시아판 "+fmt(C.sia_fall,3)+" · 모아판 "+fmt(C.moa_fall,3)]]),
  verdict("막대 길이 = 잃은 점수(짧을수록 좋음). 시아판은 틈 바로 옆 최단 길을 배워, 바퀴가 미끄러지면 틈에 빠집니다. 모아판은 미끄러짐을 겪으며 배워 한 줄 위로 돌아갑니다(15주).",false))};

function examQuiz(){var Q=Array.prototype.slice.call(document.querySelectorAll(".xq"));if(!Q.length)return;
 Q.forEach(function(q){Array.prototype.forEach.call(q.querySelectorAll(".opt"),function(b){b.addEventListener("click",function(){if(q.classList.contains("done"))return;
  Array.prototype.forEach.call(q.querySelectorAll(".opt"),function(x){x.classList.remove("pick")});b.classList.add("pick");q.setAttribute("data-pick",b.getAttribute("data-i"))})})});
 var open=document.getElementById("xq-open"),out=document.getElementById("xq-score");if(!open)return;
 open.addEventListener("click",function(){var got=0,ans=0;Q.forEach(function(q){var a=+q.getAttribute("data-ans"),p=q.getAttribute("data-pick"),ops=q.querySelectorAll(".opt");q.classList.add("done");
  if(p!=null){ans++;if(+p===a)got++;ops[+p].classList.add(+p===a?"right":"wrong")}ops[a].classList.add("right");
  var xa=q.querySelector(".xa"),r=q.querySelector(".xr");xa.hidden=false;r.innerHTML=p==null?"<b>답을 고르지 않았습니다.</b>":(+p===a?"<b>정답입니다.</b>":"<b>틀렸습니다.</b> 정답은 초록 보기입니다.")});
  out.innerHTML="여러분: <b>"+got+"</b> / "+Q.length+" (고른 문항 "+ans+"개) · "+(open.getAttribute("data-who")||"");open.disabled=true})}

document.addEventListener("DOMContentLoaded",function(){examQuiz();
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)try{f(el)}catch(e){console.error(e)}})});
})();
