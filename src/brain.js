/* 하루봇 3 — 판단 도구 장착(주마다 1개), 레벨업 메시지·8비트 효과음·하루 신뢰 게이지.
   장착 상태는 브라우저에 저장되어 주차 페이지를 넘어가도 이어집니다. */
(function(){
"use strict";
var ITEMS=window.HB_ITEMS||[],KEY="hb3-tools-v1",SKEY="hb3-sound-v1",N=15;
var have={},soundOn=true,lastFocus=null;
function load(){try{(JSON.parse(localStorage.getItem(KEY)||"[]")||[]).forEach(function(n){have[n]=1});soundOn=localStorage.getItem(SKEY)!=="off"}catch(e){}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(Object.keys(have).map(Number)))}catch(e){}}
function count(){return Object.keys(have).length}
function lvText(c){return c>=N?"Lv.MAX":"Lv."+(c+1)}
function panic(c){return Math.min(100,Math.round(100*c/N))}
function all(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}

var AC=null;
function ac(){if(!AC){var C=window.AudioContext||window.webkitAudioContext;if(!C)return null;AC=new C()}if(AC.state==="suspended")AC.resume();return AC}
var NOTE={C3:130.81,G3:196,C4:261.63,E4:329.63,G4:392,C5:523.25,D5:587.33,E5:659.25,G5:783.99,A5:880,C6:1046.5,D6:1174.66,E6:1318.5,G6:1568,C7:2093};
function tone(c,f,t,d,type,vol){var o=c.createOscillator(),g=c.createGain();o.type=type||"square";o.frequency.setValueAtTime(f,t);
 g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(vol||.07,t+.008);g.gain.setValueAtTime(vol||.07,t+d*.7);g.gain.linearRampToValueAtTime(0,t+d);
 o.connect(g);g.connect(c.destination);o.start(t);o.stop(t+d+.02)}
function seq(notes,step,type,vol,t0){var c=ac();if(!c)return 0;var t=(t0||c.currentTime)+.03;
 notes.forEach(function(n){var len=n[1]||1;if(n[0])tone(c,NOTE[n[0]],t,step*len*.95,type,vol);t+=step*len});return t}
function sfxItem(){if(!soundOn||!ac())return;var t=seq([["G5"],["C6"],["E6"],["G6"],["C7",3]],.075,"square",.06);seq([["C4",2],["G4",2],["C5",3]],.075,"triangle",.12);return t}
function sfxLevel(t0,done){if(!soundOn||!ac())return;
 var mel=done?[["C5"],["E5"],["G5"],["C6",2],["G5"],["C6"],["E6",2],["D6"],["E6"],["G6",4]]:[["C5"],["E5"],["G5"],["C6"],["E5"],["G5"],["C6"],["E6",4]];
 seq(mel,.085,"square",.055,t0);seq(done?[["C3",4],["G3",4],["C4",4],["C4",2]]:[["C3",4],["G3",4],["C4",4]],.085,"triangle",.13,t0)}

function paint(){
 var c=count();
 all("svg.hb2").forEach(function(svg){var m=svg.getAttribute("data-mode");
  all(".slot",svg).forEach(function(g){var i=+g.getAttribute("data-i");
   if(m==="live")g.classList.toggle("done",!!have[i]);
   else if(m!=="full"&&+m===i){g.classList.toggle("done",!!have[i]);g.classList.toggle("now",!have[i])}
   else if(m!=="full"&&+m>i)g.classList.toggle("done",true)})});
 all("svg.hb2[data-mode=live] .hb-face, .hbhud .hb-face").forEach(function(u){if(!u.closest(".hbpop"))u.setAttribute("href","#face-"+(c>=N?"proud":c>=8?"smile":c>=1?"think":"think"))});
 all(".hb-lv").forEach(function(e){e.textContent=lvText(c)});
 all(".hb-cnt").forEach(function(e){e.textContent=c});
 all(".hb-panic").forEach(function(e){e.textContent=panic(c)+"%"});
 all(".panicbar i").forEach(function(e){e.style.width=panic(c)+"%"});
 all(".itemcard").forEach(function(card){var n=+card.getAttribute("data-item"),b=card.querySelector(".equip");
  card.classList.toggle("on",!!have[n]);if(b){b.disabled=!!have[n];b.textContent=have[n]?"장착 완료 ✓":"장착하기 ▶"}});
}
var pop,timer;
function show(n){
 var it=ITEMS[n-1],c=count();if(!it)return;pop=pop||document.querySelector(".hbpop");if(!pop)return;
 pop.querySelector(".hbp-spr").innerHTML=it.svg;
 pop.querySelector(".hbp-n").innerHTML="【"+it.name+"】 장착!";
 pop.querySelector(".hbp-m").innerHTML="<b>"+it.func+" 도구를 판단 회로판에 끼웠습니다!</b><br>이제 "+it.can+" 가능합니다.";
 pop.querySelector(".hbp-lv").innerHTML=(c>=N?"<span>★ LEVEL UP! → Lv.MAX ★</span><br>판단 도구 15개를 모두 끼웠습니다."
  :"<span>LEVEL UP! "+lvText(c-1)+" → "+lvText(c)+"</span>")+"<br><small>하루 신뢰 게이지 "+panic(c-1)+"% → "+panic(c)+"%</small>";
 var svg=pop.querySelector("svg.hb2");
 all(".slot",svg).forEach(function(g){var i=+g.getAttribute("data-i");g.classList.toggle("done",!!have[i]);g.classList.toggle("new",i===n)});
 svg.querySelector(".hb-face").setAttribute("href","#face-spark");
 lastFocus=document.activeElement;pop.hidden=false;pop.querySelector(".hbp-ok").focus();
 var t=sfxItem();clearTimeout(timer);timer=setTimeout(function(){sfxLevel(null,c>=N)},soundOn&&t?Math.max(0,(t-ac().currentTime)*1000)-120:0);
}
function hide(){if(!pop||pop.hidden)return;pop.hidden=true;if(lastFocus&&lastFocus.focus)lastFocus.focus()}
function equip(n){if(have[n])return;have[n]=1;save();paint();show(n)}
function soundBtn(){all(".sndbtn").forEach(function(b){b.setAttribute("aria-pressed",soundOn?"true":"false");b.textContent=soundOn?"♪ 효과음 켬":"♪ 효과음 끔"})}
document.addEventListener("DOMContentLoaded",function(){
 load();paint();soundBtn();
 all(".copybtn").forEach(function(b){b.addEventListener("click",function(){var pre=document.getElementById(b.getAttribute("data-for"));
  var t=all(".ln",pre).map(function(l){return l.textContent}).join("\n");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){b.textContent="직접 선택해 복사하세요"})})});
 document.addEventListener("click",function(e){
  var t=e.target;
  var eq=t.closest&&t.closest(".equip");if(eq){equip(+eq.getAttribute("data-item"));return}
  var op=t.closest&&t.closest(".quiz .opt");if(op){var q=op.closest(".quiz"),i=all("button.opt",q).indexOf(op),fb=q.querySelector(".qfb");
   all("button.opt",q).forEach(function(b){b.classList.remove("right","wrong")});
   var ok=i===+q.getAttribute("data-ans");op.classList.add(ok?"right":"wrong");
   if(fb){fb.hidden=false;fb.innerHTML=(ok?"<b>정답입니다.</b> ":"<b>다시 생각해 볼까요?</b> ")+(ok?fb.getAttribute("data-exp"):(op.getAttribute("data-why")||"힌트: 본문 실험 패널의 숫자를 다시 보세요."))}
   if(ok){var n=+q.getAttribute("data-ch");if(n&&!have[n])setTimeout(function(){equip(n)},650)}return}
  if(t.closest&&t.closest(".hbp-ok")){hide();return}
  if(t.classList&&t.classList.contains("hbpop")){hide();return}
  if(t.closest&&t.closest(".sndbtn")){soundOn=!soundOn;try{localStorage.setItem(SKEY,soundOn?"on":"off")}catch(x){}soundBtn();if(soundOn){ac();seq([["C6"],["G6",2]],.06,"square",.05)}return}
  if(t.closest&&t.closest(".hb-reset")){have={};save();paint();return}
 });
 document.addEventListener("keydown",function(e){if(e.key==="Escape")hide()});
});
})();
