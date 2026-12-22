/* 강의 슬라이드 지침서 만들기 — 주차·강의 시간·실습 비율을 고르면 마크다운 지침서를 만듭니다. */
(function(){
"use strict";
var K=window.KIT||{weeks:[]},$=function(s){return document.querySelector(s)};
function r1(x){return Math.round(x)}
function share(total,ws){var s=ws.reduce(function(a,b){return a+b},0),out=ws.map(function(w){return Math.floor(total*w/s)}),rest=total-out.reduce(function(a,b){return a+b},0);
 var order=ws.map(function(w,i){return [total*w/s-out[i],i]}).sort(function(a,b){return b[0]-a[0]});for(var i=0;i<rest;i++)out[order[i%order.length][1]]++;return out}

function make(o){
 var W=K.weeks.filter(function(w){return String(w.week)===String(o.week)})[0];if(!W)return "";
 var M=o.minutes,P=r1(M*o.prac/100),T=M-P,pace=o.pace,nS=W.steps.length;
 /* 이론 시간 나누기: 도입 · 단계들 · 현장 묶음 · 마무리 */
 var tIntro=Math.max(4,r1(T*.08)),tWrap=Math.max(4,r1(T*.1)),tField=(o.mission||o.ai||o.like)?Math.max(3,r1(T*.12)):0,tSteps=T-tIntro-tWrap-tField;
 var stepMin=share(tSteps,W.steps.map(function(s){return s.w}));
 var slides=[],no=0,L=[];
 function add(sec,title,body,note,min){no++;slides.push({no:no,sec:sec,title:title,body:body,note:note,min:min})}
 /* 도입 */
 add("도입","표지 — "+W.week+"주 "+W.title,"주차 · 제목 · 하루봇 3 판단 회로판 그림(이번 주 도구: "+W.item+") · 저자 표기","오늘 끼울 판단 도구와 한 줄 질문을 소개",0);
 if(o.chars)add("도입","지난 이야기 — 초파리와 주판봇의 담판",W.story,"캐릭터 대사 2~3줄만. 하루의 신뢰 게이지를 보여 준다",0);
 add("도입","오늘의 흐름","단계 "+W.steps.map(function(s){return s.n+". "+s.title.split(" — ")[0]}).join(" → "),"앞 단계의 한계가 다음 단계의 이유가 된다는 것을 한 줄로",0);
 if(o.hist)add("도입","연표 한 줄",W.timeline,"이번 주 내용이 연표의 어디인지 짚는다",0);
 var introN=slides.length;slides.forEach(function(s){s.min=tIntro/introN});
 /* 단계 */
 W.steps.forEach(function(s,i){var m=stepMin[i],hasCode=o.code&&s.codes.length>0,cap=Math.max(hasCode?2:1,Math.round(m/pace)),cand=[];
  cand.push(["상황 질문",s.open+(s.analogy?" / 비유: "+s.analogy:""),"박사의 현장 질문으로 연다. 왜 이 방법이 필요한지: "+s.why,10]);
  if(s.words)cand.push(["말로 쓴 식 → 기호",s.words+(s.fx?"\n기호: "+s.fx:""),"기호는 하나씩 읽는 법과 뜻부터. 조수(하루)가 대신 묻는 형식",9]);
  if(s.tryit)cand.push(["숫자로 한 번",s.tryit,"작은 숫자로 손계산을 한 번 함께 한다. 노트북 결과와 같은 숫자",8]);
  if(o.code&&s.codes.length)cand.push(["식 ↔ 코드",s.maps.map(function(m){return m[0]+" → "+m[1]}).join("\n"),"왼쪽 식, 오른쪽 코드 줄을 나란히. 코드 셀: "+s.codes.join(", ")+". 실행 결과 상자 포함. (식 ↔ 코드는 시간이 짧아도 빼지 않는다)",9.6]);
  if(s.demo)cand.push(["시연",s.demo,"누르기 전에 결과를 예측시키고, 멈춘 화면의 숫자로 확인 (페이지 #"+s.anchor+" 실험 패널)",7]);
  if(o.chars&&s.talk.length)cand.push(["단계 대화",s.talk.map(function(t){return t[0]+": "+t[1]}).join("\n"),"주판봇의 성급한 확신 → 초파리의 의심 → 하루의 숫자 보고",4]);
  cand.push(["풀이와 한계",s.explain.join("\n")+"\n한계: "+s.limit,"핵심 한 줄 + 흔한 오해 하나",6]);
  cand.push(["확인 질문",s.check.q+" ("+s.check.opts.map(function(x,j){return (j===s.check.ans?"✓ ":"")+x}).join(" / ")+")","손을 들어 답하게 한 뒤 해설: "+s.check.exp,5]);
  var keep=cand.map(function(c,j){return [c[3],j]}).sort(function(a,b){return b[0]-a[0]}).slice(0,cap).map(function(x){return x[1]}).sort(function(a,b){return a-b});
  var jw=-1,jc=-1;cand.forEach(function(c,j){if(c[0]==="말로 쓴 식 → 기호")jw=j;if(c[0]==="식 ↔ 코드")jc=j});
  if(jw>=0&&jc>=0&&keep.indexOf(jw)<0&&keep.indexOf(jc)>=0){cand[jc]=[cand[jc][0],"말로 쓴 식: "+s.words+"\n"+cand[jc][1],cand[jc][2]];}
  keep.forEach(function(j){var c=cand[j];add("단계 "+s.n+" · "+s.title.split(" — ")[0],c[0],c[1],c[2],m/keep.length)});
  if(keep.length<cand.length)L.push("단계 "+s.n+": "+cand.filter(function(_,j){return keep.indexOf(j)<0}).map(function(c){return c[0]}).join(", ")+" — 말로만 짚거나 과제로 돌림"+(hasCode&&keep.indexOf(jc)>=0&&keep.indexOf(jw)<0?" (말로 쓴 식은 식 ↔ 코드 슬라이드에 합침)":""))});
 /* 현장 묶음 */
 var fs=[];if(o.mission)fs.push(["출근 미션 — 현장 판단표",W.mission,"데이터 양·정확도·속도·설명·처음 보는 데이터 기준으로 규칙 vs 모델"]);
 if(o.ai)fs.push(["AI 판단 코너",W.ai,"AI 답을 그대로 믿지 않고 기준선·가정·숫자로 확인하는 연습"]);
 if(o.like)fs.push(["닮은 점 · 다른 점","닮은 점: "+W.like[0]+"\n다른 점: "+W.like[1],"비유는 문, 판정은 숫자"]);
 fs.forEach(function(f){add("현장과 판단",f[0],f[1],f[2],tField/fs.length)});
 /* 마무리 */
 var ws=[["확인 퀴즈 — 판단 도구 장착",W.quiz.q+" ("+W.quiz.opts.map(function(x,j){return (j===W.quiz.ans?"✓ ":"")+x}).join(" / ")+")","맞히면 하루봇 3에 '"+W.item+"' 장착"],["정리 — 이번 주의 식","단계별 핵심 식 한 줄씩","식 정리표를 한 장으로"],["다음 주 질문",W.next,"초파리의 질문으로 끝낸다"]];
 ws.forEach(function(f){add("마무리",f[0],f[1],f[2],tWrap/ws.length)});
 /* 마크다운 */
 var fmt={pptx:"PowerPoint(.pptx) — 딥 틸 강의 덱 스타일(lecture-deck-style)",slides:"Claude Slides(슬라이드 아티팩트)",html:"단일 HTML 슬라이드(1280×720, 키보드 넘김)"}[o.format];
 var aud={ug:"학부 입문(전공 무관)",grad:"대학원(비전공 포함)",work:"직장인 재교육"}[o.aud];
 var md=[];
 md.push("# 강의 슬라이드 제작 지침서 — "+W.week+"주 「"+W.title+"」","");
 md.push("> 하루봇 3 · 판단 편(머신러닝 기본서) 웹페이지를 강의 슬라이드로 옮기기 위한 지침입니다. 이 문서를 그대로 생성 AI나 제작자에게 넘기세요.","");
 md.push("## 1. 설정","","| 항목 | 값 |","|---|---|","| 강의 시간 | "+M+"분 (이론 "+T+"분 · 실습 "+P+"분) |","| 슬라이드 수 | "+slides.length+"장 (이론 부분, 약 "+pace+"분/장) |",
  "| 청중 | "+aud+" |","| 형식 | "+fmt+" |","| 원본 페이지 | https://adminmrobo.github.io/machine_learning_class_lab/"+W.file+" |","| 실습 노트북 | https://github.com/adminmrobo/machine_learning_class_lab/blob/main/"+W.notebook+" |","");
 md.push("## 2. 지킬 것","",
  "1. **문장은 새로 쓴다.** 웹페이지 문장을 줄여 옮기되, 다른 교재의 문장·그림·예제를 가져오지 않는다.",
  "2. **숫자는 노트북 실행 결과만 쓴다.** 웹페이지의 '실행 결과' 상자와 같은 숫자. 가정한 숫자를 만들지 않는다.",
  "3. **식 ↔ 코드를 놓치지 않는다.** 수식이 나오는 단계는 '말로 쓴 식 → 기호 → 숫자로 한 번 → 식 ↔ 코드(줄 대응)' 순서를 지킨다.",
  "4. **기준선과 함께.** 정확도는 늘 '많은 쪽만 답하기' 기준선, 시험용 데이터 점수와 나란히 보인다.",
  "5. **캐릭터.** 박사(해설·판정), 조수 하루(기호 질문·숫자 보고, 판정관), 초파리 연구원(단순한 방법·의심·다음 질문), 주판봇(복잡한 방법·성급한 확신), 시아·모아(인턴), X1~X3(실루엣, 현장 의뢰인). 그림은 저작권자의 허락 범위에서만 쓴다.",
  "6. **표현.** 서술은 짧은 합니다체, 대사는 캐릭터 말투. 독자를 낮춰 부르는 말과 연구실 표현 규칙의 금지어는 쓰지 않는다(표·양식의 한 자리는 '항목', 차례로 쌓는 구성은 '개념정리').",
  "7. **담판은 숫자로.** 초파리(단순)와 주판봇(복잡)의 비교는 기준선과 함께, 학습에 쓰지 않은 데이터의 숫자로 판정한다.","");
 md.push("## 3. 시간표","","| 구간 | 시간 | 슬라이드 |","|---|---|---|");
 var secs=[];slides.forEach(function(s){var g=secs[secs.length-1];if(!g||g.sec!==s.sec)secs.push(g={sec:s.sec,min:0,a:s.no,b:s.no});g.min+=s.min;g.b=s.no});
 var acc=0;secs.forEach(function(g){acc+=g.min;md.push("| "+g.sec+" | "+r1(g.min)+"분 (누적 "+r1(acc)+"분) | "+(g.a===g.b?g.a:g.a+"–"+g.b)+" |")});
 if(P>0)md.push("| 실습(노트북) | "+P+"분 (누적 "+M+"분) | 실습 안내 1장 |");
 md.push("");
 if(L.length){md.push("**줄인 부분**","");L.forEach(function(x){md.push("- "+x)});md.push("")}
 md.push("## 4. 슬라이드별 지침","");
 slides.forEach(function(s){md.push("### "+s.no+". "+s.title+"  ·  "+s.sec+"  ·  약 "+(Math.round(s.min*2)/2)+"분","","- **화면**: "+s.body.split("\n").join("\n  "),"- **발표자 노트**: "+s.note,"")});
 if(P>0){md.push("## 5. 실습 진행 ("+P+"분)","","노트북을 Colab에 올려 위에서부터 실행합니다. 셀마다 웹페이지의 '식 ↔ 코드' 상자와 같은 코드입니다.","","| 셀 | 식 ↔ 코드 대응 수 | 권장 시간 |","|---|---|---|");
  var cm=share(P,W.cells.map(function(c){return 1+c[1]*.4}));W.cells.forEach(function(c,i){md.push("| "+c[0]+" | "+c[1]+"개 | "+cm[i]+"분 |")});
  md.push("","**실습 과제** — 학습률(η)이나 고르는 종을 하나만 바꿔 다시 돌리고, 바뀐 숫자를 기준선과 함께 한 줄로 적어 내기.","")}
 md.push("## "+(P>0?6:5)+". 제작 뒤 점검","","- [ ] 모든 숫자가 노트북 실행 결과와 같은가","- [ ] 수식 단계마다 식 ↔ 코드 슬라이드(또는 노트)가 있는가","- [ ] 정확도 옆에 기준선이 있는가","- [ ] 슬라이드 한 장에 개념 하나, 글자는 한 장 6줄 이내인가","- [ ] 금지 표현이 없는가","- [ ] 시간표 합계가 "+M+"분인가","");
 return md.join("\n")}

function read(){return {week:$("#k-week").value,minutes:+$("#k-min").value,prac:+$("#k-prac").value,pace:+$("#k-pace").value,aud:$("#k-aud").value,format:$("#k-fmt").value,
 code:$("#k-code").checked,chars:$("#k-chars").checked,hist:$("#k-hist").checked,mission:$("#k-mis").checked,ai:$("#k-ai").checked,like:$("#k-like").checked}}
function run(){var o=read();$("#k-prac-o").textContent=o.prac+"% (실습 "+Math.round(o.minutes*o.prac/100)+"분)";$("#k-pace-o").textContent=o.pace+"분/장";
 var md=make(o);$("#k-out").value=md;var n=(md.match(/^### /mg)||[]).length;$("#k-sum").textContent="슬라이드 "+n+"장 · 이론 "+(o.minutes-Math.round(o.minutes*o.prac/100))+"분 · 실습 "+Math.round(o.minutes*o.prac/100)+"분"}
document.addEventListener("DOMContentLoaded",function(){
 var q=new URLSearchParams(location.search),w=q.get("w");if(w&&$("#k-week option[value='"+w+"']"))$("#k-week").value=w;
 ["#k-week","#k-min","#k-prac","#k-pace","#k-aud","#k-fmt","#k-code","#k-chars","#k-hist","#k-mis","#k-ai","#k-like"].forEach(function(s){$(s).addEventListener("input",run);$(s).addEventListener("change",run)});
 $("#k-min").addEventListener("change",function(){var m=+$("#k-min").value;$("#k-prac").value=m<=60?15:m<=100?25:35;run()});
 $("#k-copy").addEventListener("click",function(){var b=this;(navigator.clipboard?navigator.clipboard.writeText($("#k-out").value):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){$("#k-out").select();b.textContent="직접 복사하세요"})});
 $("#k-dl").addEventListener("click",function(){var o=read(),blob=new Blob([$("#k-out").value],{type:"text/markdown;charset=utf-8"}),a=document.createElement("a");
  a.href=URL.createObjectURL(blob);a.download="lecture_guide_w"+String(o.week).padStart(2,"0")+"_"+o.minutes+"min.md";document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},500)});
 run()});
window.KIT_MAKE=make;
})();
