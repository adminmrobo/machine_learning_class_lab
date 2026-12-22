/* 1주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W01)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W01||{};
function h(tag,attrs,kids){var e=document.createElement(tag);if(attrs)for(var k in attrs){if(k==="html")e.innerHTML=attrs[k];else if(k==="text")e.textContent=attrs[k];else if(k.slice(0,2)==="on")e.addEventListener(k.slice(2),attrs[k]);else e.setAttribute(k,attrs[k]);}
 (kids||[]).forEach(function(c){if(c!=null)e.appendChild(typeof c==="string"?document.createTextNode(c):c)});return e}
function fmt(x,d){d=d==null?2:d;var v=(Math.round(x*Math.pow(10,d))/Math.pow(10,d)).toFixed(d);return /^-0\.?0*$/.test(v)?v.slice(1):v}
function slider(label,min,max,step,val,show,cb){var out=h("output",{}),inp=h("input",{type:"range",min:min,max:max,step:step,value:val,"aria-label":label});
 var w=h("label",{class:"ctl"},[h("span",{class:"ctl-l",text:label}),inp,out]);function upd(){out.textContent=show(+inp.value);cb&&cb()}inp.addEventListener("input",upd);
 return {el:w,get:function(){return +inp.value},set:function(v){inp.value=v;upd()},init:function(){out.textContent=show(+inp.value)}}}
function btn(label,cb,cls){return h("button",{type:"button",class:"btn"+(cls?" "+cls:""),onclick:cb,text:label})}
function bars(rows,max){var box=h("div",{class:"bars"});max=max||1;rows.forEach(function(r){var w=Math.max(0,Math.min(100,r[1]/max*100));
 box.appendChild(h("div",{class:"bar-row"},[h("span",{class:"bar-l",html:r[0]}),h("span",{class:"bar-t"},[h("span",{class:"bar-f "+(r[2]||""),style:"width:"+w+"%"})]),h("span",{class:"bar-v",text:r[3]})]))});return box}
function verdict(txt,ok){return h("p",{class:"verdict "+(ok?"ok":"warn"),html:txt,"aria-live":"polite"})}
function kv(pairs){return h("div",{class:"kv"},pairs.map(function(p){return h("div",{},[h("span",{text:p[0]}),h("b",{text:p[1]})])}))}
function E(n,a,inner){var s="<"+n;for(var k in a)s+=" "+k+'="'+a[k]+'"';return s+(inner==null?"/>":">"+inner+"</"+n+">")}
function svg(W,H,inner,label){return '<svg class="plot" viewBox="0 0 '+W+" "+H+'" role="img" aria-label="'+label+'">'+inner+"</svg>"}
var SP={Bream:"도미",Roach:"로치",Whitefish:"화이트피시",Parkki:"파르키",Perch:"농어",Pike:"강꼬치",Smelt:"빙어"};
var TR=D.tr||[],TE=D.te||[];
function acc(p,t){var ok=0;for(var i=0;i<t.length;i++)if(p[i]===t[i])ok++;return ok/t.length}
/* 종마다 평균(표준화) */
function fitMean(rows){var n=rows.length,m=[0,0,0],s=[0,0,0],i,j;for(i=0;i<n;i++)for(j=0;j<3;j++)m[j]+=rows[i][j]/n;
 for(i=0;i<n;i++)for(j=0;j<3;j++)s[j]+=Math.pow(rows[i][j]-m[j],2)/n;s=s.map(Math.sqrt);
 var C={},cnt={};rows.forEach(function(r){var c=r[3];if(!C[c]){C[c]=[0,0,0];cnt[c]=0}for(j=0;j<3;j++)C[c][j]+=(r[j]-m[j])/s[j];cnt[c]++});
 for(var c in C)for(j=0;j<3;j++)C[c][j]/=cnt[c];return {m:m,s:s,C:C}}
function predMean(M,r){var best=null,bd=1e9;for(var c in M.C){var d=0;for(var j=0;j<3;j++)d+=Math.pow((r[j]-M.m[j])/M.s[j]-M.C[c][j],2);if(d<bd){bd=d;best=c}}return best}
var X={};

/* 1 손 규칙 카드 */
X.rulecard=function(p){var res=h("div",{class:"res"});
 var a=slider("도미 문턱 (높이 ÷ 길이 ≥)",.25,.5,.01,.36,function(v){return fmt(v,2)},run),b=slider("날씬함 문턱 (높이 ÷ 길이 <)",.12,.3,.01,.18,function(v){return fmt(v,2)},run);
 p.append(h("div",{class:"ctls"},[a.el,b.el]),res);a.init();b.init();
 var M=fitMean(TR),lp=TE.map(function(r){return predMean(M,r)}),truth=TE.map(function(r){return r[3]});
 function rule(r,ta,tb){var q=r[1]/r[0];if(q>=ta)return "Bream";if(q<tb)return r[0]>=30?"Pike":"Smelt";return "Perch"}
 function run(){var rp=TE.map(function(r){return rule(r,a.get(),b.get())}),ar=acc(rp,truth),al=acc(lp,truth),ab=acc(TE.map(function(){return "Perch"}),truth);
  var rows=[["기준선(농어만)",ab,"gray",fmt(ab,3)],["손 규칙(지금 문턱)",ar,"orange",fmt(ar,3)],["배운 규칙(종마다 평균)",al,"teal",fmt(al,3)]];
  var tb=h("table",{class:"tbl"});tb.innerHTML="<tr><th>종</th><th>시험용 마리</th><th>손 규칙이 맞힘</th><th>배운 규칙이 맞힘</th></tr>"+Object.keys(SP).map(function(s){var n=0,x=0,y=0;truth.forEach(function(t,i){if(t===s){n++;if(rp[i]===t)x++;if(lp[i]===t)y++}});return n?"<tr><td>"+SP[s]+"</td><td>"+n+"</td><td>"+x+"</td><td>"+y+"</td></tr>":""}).join("");
  res.innerHTML="";res.append(bars(rows,1),h("div",{class:"scroll"},[tb]),verdict(ar>al?"지금 문턱에서는 <b>손 규칙</b>이 앞섭니다. 그래도 규칙에 없는 로치·파르키·화이트피시는 0마리입니다.":"지금 문턱에서는 <b>배운 규칙</b>이 앞섭니다. 문턱을 사람이 잘못 잡으면 손 규칙은 쉽게 무너집니다.",ar>al))}
 run()};

/* 2 벡터 */
X.vector=function(p){var res=h("div",{class:"res"}),all=TR.concat(TE);
 var a=slider("물고기 A 번호",0,all.length-1,1,0,function(v){return v+" ("+SP[all[v][3]]+")"},run),b=slider("물고기 B 번호",0,all.length-1,1,5,function(v){return v+" ("+SP[all[v][3]]+")"},run);
 p.append(h("div",{class:"ctls"},[a.el,b.el]),res);a.init();b.init();
 function run(){var x=all[a.get()],y=all[b.get()],nm=["길이","높이","너비"],d2=0,ip=0;
  var tb=h("table",{class:"tbl"});var rows="<tr><th>성분</th><th>A</th><th>B</th><th>차이</th><th>차이²</th></tr>";
  for(var j=0;j<3;j++){var d=x[j]-y[j];d2+=d*d;ip+=x[j]*y[j];rows+="<tr><td>"+nm[j]+"</td><td>"+fmt(x[j],2)+"</td><td>"+fmt(y[j],2)+"</td><td>"+fmt(d,2)+"</td><td>"+fmt(d*d,2)+"</td></tr>"}
  tb.innerHTML=rows;var big=[0,1,2].sort(function(i,k){return Math.abs(y[k]-x[k])-Math.abs(y[i]-x[i])})[0];
  res.innerHTML="";res.append(h("div",{class:"scroll"},[tb]),kv([["거리 ‖A − B‖",fmt(Math.sqrt(d2),2)+" cm"],["내적 A · B",fmt(ip,1)],["가장 크게 다른 성분",nm[big]]]),
   verdict("거리는 차이² 합의 제곱근입니다. 지금 두 물고기를 가르는 것은 <b>"+nm[big]+"</b>입니다.",true))}
 run()};

/* 3 표본 평균 */
X.sample=function(p){var res=h("div",{class:"res"}),L=D.L||[],pop=D.pop||0,store={},seed=1;
 function rnd(){seed=(seed*16807)%2147483647;return (seed-1)/2147483646}
 var n=slider("표본 크기 n",5,100,5,20,function(v){return v+"마리"},draw);
 p.append(h("div",{class:"ctls"},[n.el,h("div",{class:"btns"},[btn("한 번 뽑기",function(){go(1)}),btn("20번 뽑기",function(){go(20)}),btn("지우기",function(){store={};draw()},"ghost")])]),res);n.init();
 function go(k){var m=n.get();store[m]=store[m]||[];for(var t=0;t<k;t++){var idx=L.map(function(_,i){return i});for(var i=idx.length-1;i>0;i--){var j=Math.floor(rnd()*(i+1)),tmp=idx[i];idx[i]=idx[j];idx[j]=tmp}
  var s=0;for(i=0;i<m;i++)s+=L[idx[i]];store[m].push(s/m)}draw()}
 function draw(){var W=600,H=60+Object.keys(store).length*46,g="",lo=18,hi=40,Xf=function(v){return 90+(W-130)*(v-lo)/(hi-lo)};
  g+=E("line",{x1:Xf(pop),y1:20,x2:Xf(pop),y2:H-10,stroke:"#d97706","stroke-dasharray":"5 4","stroke-width":2})+E("text",{x:Xf(pop),y:14,"text-anchor":"middle","font-size":12,fill:"#b45309"},"모집단 평균 "+fmt(pop,2));
  Object.keys(store).map(Number).sort(function(a,b){return a-b}).forEach(function(m,k){var y=50+k*46,arr=store[m],mu=0,sd=0;arr.forEach(function(v){mu+=v});mu/=arr.length;arr.forEach(function(v){sd+=(v-mu)*(v-mu)});sd=arr.length>1?Math.sqrt(sd/(arr.length-1)):0;
   g+=E("text",{x:80,y:y+4,"text-anchor":"end","font-size":12},"n = "+m);arr.forEach(function(v,i){g+=E("circle",{cx:Xf(v).toFixed(1),cy:(y-10+((i*37)%20)).toFixed(1),r:3,fill:"#0f766e",opacity:.7})});
   g+=E("text",{x:W-36,y:y+4,"text-anchor":"start","font-size":11,fill:"#475569"},"±"+fmt(sd,2))});
  res.innerHTML=svg(W,H,g,"표본 평균 점 띠");
  var keys=Object.keys(store);res.append(verdict(keys.length?"점 하나가 표본 하나의 평균입니다. 오른쪽 숫자는 흔들림(표준편차) — 표본이 클수록 작아집니다.":"'한 번 뽑기'를 눌러 보세요. 표본 크기를 바꿔 가며 뽑으면 줄이 늘어납니다.",true))}
 draw()};

/* 4 사영 */
X.project=function(p){var res=h("div",{class:"res"}),P=D.pts||[];
 var a=slider("방향 각도 θ",0,179,1,45,function(v){return v+"°"},run);p.append(h("div",{class:"ctls"},[a.el]),res);a.init();
 function sep(th){var ux=Math.cos(th),uy=Math.sin(th),A=[],B=[];P.forEach(function(q){(q[2]?A:B).push(q[0]*ux+q[1]*uy)});
  function mv(v){var m=0,s=0;v.forEach(function(x){m+=x});m/=v.length;v.forEach(function(x){s+=(x-m)*(x-m)});return [m,s/v.length]}var ma=mv(A),mb=mv(B);return {v:Math.pow(ma[0]-mb[0],2)/(ma[1]+mb[1]),A:A,B:B}}
 var best=0,bv=0;for(var d=0;d<180;d++){var v=sep(d*Math.PI/180).v;if(v>bv){bv=v;best=d}}
 function run(){var th=a.get()*Math.PI/180,S=sep(th),W=600,H=280,g="",cx=140,cy=140,sc=44,ux=Math.cos(th),uy=Math.sin(th);
  g+=E("rect",{x:20,y:20,width:240,height:240,fill:"none",stroke:"#e3e6ea"})+E("line",{x1:cx-130*ux,y1:cy+130*uy,x2:cx+130*ux,y2:cy-130*uy,stroke:"#d97706","stroke-width":3});
  P.forEach(function(q){g+=E("circle",{cx:(cx+q[0]*sc).toFixed(1),cy:(cy-q[1]*sc).toFixed(1),r:3.5,fill:q[2]?"#ea580c":"#0369a1",opacity:.8})});
  var bins=24,lo=-3,hi=3,ca=new Array(bins).fill(0),cb=new Array(bins).fill(0);S.A.forEach(function(v){ca[Math.max(0,Math.min(bins-1,Math.floor((v-lo)/(hi-lo)*bins)))]++});S.B.forEach(function(v){cb[Math.max(0,Math.min(bins-1,Math.floor((v-lo)/(hi-lo)*bins)))]++});
  var mx=Math.max.apply(null,ca.concat(cb)),bw=300/bins;for(var i=0;i<bins;i++){g+=E("rect",{x:290+i*bw,y:(240-160*ca[i]/mx).toFixed(1),width:bw-1,height:(160*ca[i]/mx).toFixed(1),fill:"rgba(234,88,12,.55)"})+E("rect",{x:290+i*bw,y:(240-160*cb[i]/mx).toFixed(1),width:bw-1,height:(160*cb[i]/mx).toFixed(1),fill:"rgba(3,105,161,.45)"})}
  g+=E("line",{x1:290,y1:240,x2:590,y2:240,stroke:"#94a3b8"})+E("text",{x:440,y:262,"text-anchor":"middle","font-size":12,fill:"#475569"},"y = wᵀx (주황 도미 · 파랑 농어)");
  res.innerHTML=svg(W,H,g,"사영 방향과 히스토그램");res.append(kv([["방향 w",'('+fmt(ux,2)+", "+fmt(uy,2)+")"],["분리도",fmt(S.v,2)],["가장 좋은 방향",best+"° ("+fmt(bv,2)+")"]]),
   verdict(Math.abs(a.get()-best)<=4?"가장 잘 가르는 방향 근처입니다 — 높이는 더하고 길이는 빼는 방향, '몸높이 비율'입니다.":"히스토그램 두 색이 겹칠수록 분리도가 낮습니다. 각도를 돌려 겹침이 가장 적은 곳을 찾아보세요.",Math.abs(a.get()-best)<=4))}
 run()};

/* 5 K겹 교차검증 */
X.kfold=function(p){var res=h("div",{class:"res"});
 var k=slider("묶음 수 K",2,10,1,5,function(v){return v+"겹"},run);p.append(h("div",{class:"ctls"},[k.el]),res);k.init();
 var order=TR.map(function(_,i){return i}),sd=3;function rnd(){sd=(sd*16807)%2147483647;return (sd-1)/2147483646}for(var i=order.length-1;i>0;i--){var j=Math.floor(rnd()*(i+1)),t=order[i];order[i]=order[j];order[j]=t}
 function run(){var K=k.get(),sc=[];for(var f=0;f<K;f++){var tr=[],va=[];order.forEach(function(ix,pos){(pos%K===f?va:tr).push(TR[ix])});var M=fitMean(tr);sc.push(acc(va.map(function(r){return predMean(M,r)}),va.map(function(r){return r[3]})))}
  var mu=sc.reduce(function(a,b){return a+b},0)/K,s=Math.sqrt(sc.reduce(function(a,b){return a+(b-mu)*(b-mu)},0)/K);
  res.innerHTML="";res.append(bars(sc.map(function(v,i){return [(i+1)+"번째 묶음",v,i%2?"teal":"blue",fmt(v,3)]}),1),kv([["평균",fmt(mu,3)],["흔들림(표준편차)",fmt(s,3)],["묶음 하나의 크기","약 "+Math.round(TR.length/K)+"마리"]]),
   verdict("K가 크면 배우는 데이터가 많아지고 검증 묶음은 작아져 점수가 더 흔들립니다. 보통 5나 10을 씁니다. (브라우저에서 같은 식으로 계산 — 묶음 나누기가 노트북과 달라 숫자는 조금 다릅니다.)",true))}
 run()};

/* 6 복잡도 */
X.degree=function(p){var res=h("div",{class:"res"}),C=D.curve||[],fly=D.fly||[0,0],base=D.base||0;
 var d=slider("다항식 차수 d",1,6,1,1,function(v){return v+"차 ("+(C[v-1]?C[v-1][1]:"")+"항)"},run);p.append(h("div",{class:"ctls"},[d.el]),res);d.init();
 function run(){var c=C[d.get()-1],mx=400;function cap(v){return Math.min(v,mx)}
  res.innerHTML="";res.append(bars([["기준선(평균 무게)",cap(base),"gray",fmt(base,1)+" g"],["초파리 k·L·H·W (1항)",cap(fly[1]),"red",fmt(fly[1],1)+" g"],[d.get()+"차 — 학습",cap(c[2]),"blue",fmt(c[2],1)+" g"],[d.get()+"차 — 시험",cap(c[3]),"orange",(c[3]>=1000?Math.round(c[3]).toLocaleString():fmt(c[3],1))+" g"+(c[3]>mx?" (막대는 400g에서 자름)":"")]],mx),
   verdict(c[3]>c[2]*3?"<b>과적합</b> — 학습 오차는 작은데 처음 보는 물고기에서 크게 빗나갑니다.":d.get()===1?"<b>과소적합</b> — 학습과 시험 오차가 모두 큽니다.":"학습과 시험 오차가 함께 작은 구간입니다.",c[3]<=c[2]*3&&d.get()>1))}
 run()};

document.addEventListener("DOMContentLoaded",function(){Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(p){var f=X[p.getAttribute("data-exp")];if(f)try{f(p)}catch(e){console.error(e)}})});
})();
