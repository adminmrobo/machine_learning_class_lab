/* 14주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W14)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W14||{};
/*COMMON*/
var X={},NM=D.names||["환불","배송","고장","계정"],CC=["#0f766e","#ea580c","#0891b2","#7c3aed","#64748b"];
function group(labels,cb,k0){var k=k0||0,bs=labels.map(function(l,i){return btn(l,function(){k=i;sync();cb(i)},"ghost")});function sync(){bs.forEach(function(b,i){b.classList.toggle("on",i===k)})}sync();return h("div",{class:"btns"},bs)}
function heat(toks,M,cur,lab){var n=toks.length,cs=Math.min(54,300/n),pl=92,g="";
 for(var i=0;i<n;i++){g+=E("text",{x:pl-6,y:30+i*cs+cs/2+4,"text-anchor":"end","font-size":11,fill:i===cur?"#b45309":"#334155","font-weight":i===cur?700:400},toks[i]);
  for(var j=0;j<n;j++){var v=M[i][j];g+=E("rect",{x:pl+j*cs,y:30+i*cs,width:cs-1,height:cs-1,fill:"rgba(202,138,4,"+(.08+.92*v).toFixed(2)+")",stroke:i===cur?"#b45309":"none"})+E("text",{x:pl+j*cs+cs/2,y:30+i*cs+cs/2+4,"text-anchor":"middle","font-size":10,fill:v>.5?"#fff":"#334155"},fmt(v,2))}}
 for(j=0;j<n;j++)g+=E("text",{x:pl+j*cs+cs/2,y:22,"text-anchor":"middle","font-size":10,fill:"#475569"},toks[j]);
 return '<div style="width:'+(pl+n*cs+10)+'px;max-width:100%;margin:0 auto">'+svg(pl+n*cs+10,40+n*cs,g,lab)+"</div>"}

/* 1 단어 주머니와 TF-IDF */
X.bow=function(p){var res=h("div",{class:"res"}),B=D.bow||[];p.append(group(B.map(function(b,i){return "문장 "+(i+1)}),run),res);
 function run(k){k=k||0;var b=B[k];res.innerHTML="";
  res.append(h("p",{class:"note",html:"<b>"+b.s+"</b>"}),
   bars(b.w.slice().sort(function(a,c){return c[3]-a[3]}).map(function(w){return [w[0]+" <small>(개수 "+w[1]+", idf "+fmt(w[2],2)+")</small>",w[3],w[3]>=.45?"teal":"",fmt(w[3],3)]}),.8),
   h("p",{class:"note",text:"두 문장의 코사인 유사도(TF-IDF 벡터)"}),
   bars((D.pairs||[]).map(function(pr,i){return ["'"+pr[0]+"' ↔ '"+pr[1]+"'",D.sims[i],i===2?"orange":"",fmt(D.sims[i],3)]}),1),
   verdict("단어 주머니는 순서를 버립니다. 그래서 '배송 말고 환불'과 '환불 말고 배송'이 유사도 "+fmt((D.sims||[0,0,1])[2],3)+" — 같은 문장으로 보입니다. TF-IDF + 로지스틱의 '말고' 문장 정답률은 "+fmt(D.acc_t_m,3)+".",false))}
 run(0)};

/* 2 단어 임베딩 지도 */
X.emb=function(p){var res=h("div",{class:"res"}),EM=D.emb||[],k=0;var xs=EM.map(function(e){return e[1]}),ys=EM.map(function(e){return e[2]});
 var xr=[Math.min.apply(0,xs),Math.max.apply(0,xs)],yr=[Math.min.apply(0,ys),Math.max.apply(0,ys)],pw=xr[1]-xr[0],ph=yr[1]-yr[0];xr=[xr[0]-.12*pw,xr[1]+.22*pw];yr=[yr[0]-.1*ph,yr[1]+.1*ph];
 var sel=h("select",{"aria-label":"단어 고르기"});EM.forEach(function(e,i){sel.appendChild(h("option",{value:i,text:e[0]}))});sel.addEventListener("change",function(){k=+sel.value;run()});
 p.append(h("div",{class:"ctls"},[h("label",{class:"ctl"},[h("span",{class:"ctl-l",text:"단어"}),sel])]),res);
 function run(){var W_=440,H_=330,x0=10,y0=10,w=420,hh=310,Xf=function(v){return x0+w*(v-xr[0])/(xr[1]-xr[0])},Yf=function(v){return y0+hh-hh*(v-yr[0])/(yr[1]-yr[0])},g=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"#f8fafc",stroke:"#cbd5e1"});
  var w0=EM[k][0],nb=(D.nb||{})[w0]||[],nbw=nb.map(function(z){return z[0]});
  var used={};EM.forEach(function(e,i){var on=i===k,near=nbw.indexOf(e[0])>=0;g+=E("circle",{cx:Xf(e[1]).toFixed(1),cy:Yf(e[2]).toFixed(1),r:on?7:near?5.5:4,fill:CC[e[3]],stroke:on?"#111827":near?"#ca8a04":"#fff","stroke-width":on||near?2:1})});
  EM.forEach(function(e,i){if(used[i])return;var grp=[];EM.forEach(function(f,j){if(!used[j]&&Math.abs(f[1]-e[1])<.06&&Math.abs(f[2]-e[2])<.06){grp.push(j);used[j]=1}});
   var hasSel=grp.indexOf(k)>=0;g+=E("text",{x:(Xf(e[1])+8).toFixed(1),y:(Yf(e[2])-6).toFixed(1),"font-size":hasSel?12:10.5,"font-weight":hasSel?700:400,fill:CC[e[3]]},grp.map(function(j){return EM[j][0]}).join("·"))});
  res.innerHTML="";res.append(h("div",{style:"max-width:520px;margin:0 auto;width:100%",html:svg(W_,H_,g,"단어 임베딩 지도")}),legend(NM.concat(["공통"]),CC),
   bars(nb.map(function(z){return ["'"+w0+"' ↔ '"+z[0]+"'",z[1],z[1]>=.9?"teal":"",fmt(z[1],2)]}),1),
   kv([["원-핫: 환불·반품",fmt(D.oh,2)],["임베딩: 환불·반품",fmt(D.e_hb,2)],["임베딩: 환불·택배",fmt(D.e_ht,2)]]),
   verdict("'"+w0+"'와 가장 가까운 단어 다섯(노란 테두리). 같은 자리에 함께 나오는 단어끼리 임베딩이 비슷합니다 — 문장을 읽어 본 적 없이 '함께 나온 횟수'만으로.",true))}
 run()};

/* 3 어텐션(학습 전) */
X.att=function(p){var res=h("div",{class:"res"}),S=Object.keys(D.att||{}),k=0,q=0;var top=h("div",{}),qs=h("div",{});
 p.append(top,qs,res);top.append(group(S.map(function(s,i){return "문장 "+(i+1)}),function(i){k=i;q=0;mkq();run()}));
 function mkq(){qs.innerHTML="";var t=S[k].split(" ");qs.append(h("p",{class:"note",text:"질문(Q) 단어 고르기:"}),group(t,function(i){q=i;run()},q))}
 function run(){var t=S[k].split(" "),A=D.att[S[k]],row=A[q];res.innerHTML="";
  res.append(h("div",{html:heat(t,A,q,"어텐션 가중치 표")}),bars(t.map(function(w,j){return ["'"+t[q]+"' → '"+w+"'",row[j],j===q?"orange":"teal",fmt(row[j],3)]}),1),
   kv([["작은 숫자 예: 점수 (2, 1, 0)","→ ("+(D.toy||[]).map(function(v){return fmt(v,3)}).join(", ")+")"]]),
   verdict("행 하나 = 한 단어가 문장의 어디를 얼마나 보는지(합 1). 학습 전 임베딩을 그대로 Q·K로 쓰면 주로 자기 자신을 봅니다. 트랜스포머는 Q·K·V를 만드는 무게를 배워 '봐야 할 곳'을 찾습니다.",true))}
 mkq();run()};

/* 4 순서 — 단어 주머니 대 트랜스포머 */
X.order=function(p){var res=h("div",{class:"res"}),T=D.tst||[],m=0;p.append(group(["'배송 말고 환불'","'환불 말고 배송'"],function(i){m=i;run()}),res);
 var mark=function(pr,y){return '<td style="color:'+(pr===y?"#15803d":"#dc2626")+';font-weight:700">'+NM[pr]+(pr===y?" ✓":" ✗")+"</td>"};
 function run(){var tb='<div style="overflow-x:auto"><table class="tbl"><tr><th>문장</th><th>정답</th><th>단어 주머니</th><th>두 단어 묶음</th><th>트랜스포머</th><th>위치 없는 트랜스포머</th></tr>';
  T.forEach(function(r){tb+="<tr><td>"+r[0]+"</td><td>"+NM[r[1]]+"</td>"+mark(r[2],r[1])+mark(r[3],r[1])+mark(r[4],r[1])+mark(r[5],r[1])+"</tr>"});tb+="</table></div>";
  var R1=D.R_tf||[0,0,0],R0=D.R_np||[0,0,0],R2=D.R_2||[0,0,0],toks=m?["환불","말고","배송","문의드려요"]:(D.probe||"배송 말고 환불 문의드려요").split(" ");
  res.innerHTML="";res.append(h("div",{html:tb}),
   bars([["단어 주머니(TF-IDF) — '말고'",D.acc_t_m,"red",fmt(D.acc_t_m,3)],["위치 없는 트랜스포머 — '말고'",R0[2],"red",fmt(R0[2],3)],["두 단어 묶음 + 로지스틱 — '말고'",R2[2],"teal",fmt(R2[2],3)],["트랜스포머(위치 있음) — '말고'",R1[2],"green",fmt(R1[2],3)]],1),
   h("p",{class:"note",text:"학습된 어텐션(두 머리 평균) — '"+toks.join(" ")+"'"}),h("div",{html:heat(toks,m?D.al2:D.al,-1,"학습된 어텐션")}),
   verdict("3,000문장으로 배우면 순서를 볼 수 있는 두 모델(두 단어 묶음, 위치 있는 트랜스포머)은 '말고' 문장도 모두 맞힙니다. 학습된 어텐션은 어느 쪽이든 '말고' 다음 자리를 더 봅니다.",true))}
 run()};

/* 5 언어 모델 — 온도와 이어 쓰기 */
X.lm=function(p){var res=h("div",{class:"res"}),big=D.big||{},seed=1;var tau=slider("온도 τ",.2,3,.1,1,function(v){return fmt(v,1)},null);
 p.append(h("div",{class:"ctls"},[tau.el,btn("새 문장 쓰기",function(){seed++;run()})]),res);tau.init();
 function rnd(){seed=(seed*16807)%2147483647;return seed/2147483647}
 function gen(){var a="<s>",out=[],steps=[];for(var n=0;n<10;n++){var c=big[a];if(!c)break;var ws=c.map(function(z){return Math.pow(z[1],1/tau.get())}),s=ws.reduce(function(x,y){return x+y},0),u=rnd()*s,i=0;
   while(i<c.length-1&&u>ws[i]){u-=ws[i];i++}steps.push([a,c,ws.map(function(v){return v/s}),i]);a=c[i][0];if(a==="</s>")break;out.push(a)}return [out,steps]}
 function run(){var g=gen(),last=g[1][Math.min(1,g[1].length-1)]||[" ",[],[],0];res.innerHTML="";
  res.append(h("p",{class:"note",html:"<b style='font-size:1.15em'>"+(g[0].join(" ")||"(바로 끝)")+"</b>"}),
   h("p",{class:"note",text:"'"+(last[0]==="<s>"?"문장 시작":last[0])+"' 다음 후보(상위 8개를 온도로 다시 나눈 확률)"}),
   bars(last[1].map(function(z,i){return [(z[0]==="</s>"?"(끝)":z[0])+(i===last[3]?" ◀ 고름":""),last[2][i],i===last[3]?"orange":"teal",fmt(last[2][i],3)]}),1),
   kv([["당혹도: 앞을 안 봄",fmt(D.pp.uni,1)],["당혹도: 앞 한 단어",fmt(D.pp.bi,1)],["당혹도: 앞 두 단어",fmt(D.pp.tri,1)]]),
   verdict(tau.get()<.6?"온도가 낮으면 가장 흔한 말만 골라 늘 비슷한 문장이 나옵니다.":tau.get()>1.8?"온도가 높으면 드문 단어도 자주 골라 말이 엉킵니다.":"온도 1 근처 — 배운 비율대로 고릅니다. 문장은 그럴듯하지만 사실인지는 모릅니다('배송 말고 수리 안 돼요'처럼).",tau.get()>=.6&&tau.get()<=1.8))}
 tau.el.querySelector("input").addEventListener("change",run);run()};

/* 6 RAG — 검색해서 근거로 답하기 */
X.rag=function(p){var res=h("div",{class:"res"}),Q=D.qs||[],DOC=D.docs||[],k=1;var sel=h("select",{"aria-label":"질문 고르기"});Q.forEach(function(q,i){sel.appendChild(h("option",{value:i,text:q[0]}))});sel.value=k;sel.addEventListener("change",function(){k=+sel.value;run()});
 p.append(h("div",{class:"ctls"},[h("label",{class:"ctl"},[h("span",{class:"ctl-l",text:"질문"}),sel])]),res);
 function top3(s){return s.map(function(v,i){return [i,v]}).sort(function(a,b){return b[1]-a[1]}).slice(0,3)}
 function run(){var st=D.st[k],se=D.se[k],hy=st.map(function(v,i){return .5*v+.5*se[i]}),g=Q[k][1],best=top3(hy)[0][0],ok=best===g;res.innerHTML="";
  [["TF-IDF(같은 단어)",st],["임베딩(비슷한 뜻)",se],["둘을 반반",hy]].forEach(function(z){res.append(h("p",{class:"note",html:"<b>"+z[0]+"</b>"}),bars(top3(z[1]).map(function(t){return ["문서 "+t[0]+": "+DOC[t[0]]+(t[0]===g?" <b>(정답 문서)</b>":""),Math.max(0,t[1]),t[0]===g?"green":"",fmt(t[1],3)]}),1))});
  res.append(kv([["찾은 근거","문서 "+best],["답",D.ans[best]],["정답",D.ans[g]]]),
   verdict(ok?"맞는 문서를 찾아 그 문서의 숫자로 답했습니다. 근거가 있으니 사람이 확인할 수 있습니다.":"엉뚱한 문서를 1등으로 찾아 틀린 근거로 답했습니다. RAG의 답은 검색만큼만 정확합니다 — 3등 안에는 들었는지 위를 보세요.",ok),
   kv([["1등 적중: TF-IDF",fmt(D.hit.t1,3)],["1등 적중: 임베딩",fmt(D.hit.e1,3)],["1등 적중: 반반",fmt(D.hit.h1,3)],["검색 없이 한 가지 답",fmt(D.acc_none,3)]]))}
 run()};

document.addEventListener("DOMContentLoaded",function(){Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(p){var f=X[p.getAttribute("data-exp")];if(f)try{f(p)}catch(e){console.error(e)}})});
})();
