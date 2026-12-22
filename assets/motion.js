/* 하루봇 3 · 판단 편 — 애니메이션 대시보드 엔진 (assets/motion.js)
   페이지의 window.MOTION = {title, kicker, scenes:[{t:종류, name, cap, lv, dur, ...}]} 를 읽어
   .mstage 자리마다 장면 재생기를 만듭니다. data-only="번호"면 그 장면 하나만 반복합니다.
   숫자가 들어간 장면은 노트북에서 실제로 돌린 값(빌드 때 out/*.json에서 가져옴)이거나 같은 식을 브라우저에서 계산한 값입니다. */
(function(){
"use strict";
var KO=["계단", "시그모이드 σ", "SiLU(스위시)", "고친 횟수", " 번", "에포크", "정확도", "빨간 테두리 = 지금 틀린 물고기", "직선 하나로 됨 ✓", "어떻게 돌려도 ✗", "직선 두 개(은닉 2) ✓", "손실", "정확도 ", "② 역전파: δ = (Wᵀδ) ⊙ φ′(z) — 오차를 거꾸로 나눔", "① 순전파: z = Wa + b,  a = φ(z)", "0차 · 스칼라", "1차 · 벡터", "2차 · 행렬", "3차 텐서", "차수 = 숫자 하나를 가리키는 데 필요한 번호의 개수", "물고기 159마리 × 특징 6개 = shape (159, 6) — 2차 텐서", "② 거꾸로 재생: 기울기(주황)를 연쇄법칙으로 곱해 내려간다", "① 녹화: 값(초록)을 앞으로 계산하며 기록한다", "+ 지름길", "+ x (지름길)", "가중치 w", "손실 J(w)", " → 밖으로 튐", "w ← w − η · dJ/dw   (걸음 ", "번)", "모멘텀", "네스테로프", "발산", "걸음 ", "필터(3×3)", "입력 ", " + 패딩 ", "출력 ", " (보폭 ", "창 안의 가장 큰 값 = ", "창 안의 평균 = ", "기울기 ", "② 거꾸로: 한 걸음마다 곱해지는 값이 1보다 작으면 기울기가 사라진다", "① 앞으로: hₜ = tanh(Wₓxₜ + Wₕhₜ₋₁ + b)", "hₜ = tanh(Wₓxₜ + Wₕhₜ₋₁ + b) — 같은 가중치를 매 시점 다시 쓴다", "일대일", "사진 한 장 → 분류", "일대다", "사진 → 설명 문장", "다대일", "문장 → 감정 하나", "다대다", "번역(다 읽고 말하기)", "다대다(동시)", "단어마다 품사", "파랑 = 입력, 초록 = 순환 셀, 노랑 = 출력", "잊기", "쓰기", "새 내용", "내보내기", "잊기 문 f가 지난 기억을 얼마나 남길지 정합니다", "쓰기 문 i와 새 내용 g를 곱해 기억에 더할 몫을 만듭니다", "입력: 숫자 64개(8×8)", "인코더 (줄이기)", "요약 ", "개", "디코더 (되살리기)", "되살린 그림", "평균 제곱 오차 ", "잡음 z", "무작위 숫자", "위조범", "진짜 데이터", "손글씨 사진", "감별사", "가짜에 준 '진짜일 확률'", "초록 = 진짜의 분포, 주황 = 가짜의 분포 · ", "라운드", "D는 가짜를 가려내도록, G는 D를 속이도록 번갈아 배웁니다", "두 분포가 겹치면 D는 0.5로 찍을 수밖에 없습니다", "가중치 지도", "위치(행) × 차원(열) — PE(pos, 2i) = sin(pos/10000^(2i/d)), PE(pos, 2i+1) = cos(…)", "차원 ", "위치 ", "빠르게 도는 차원과 천천히 도는 차원을 섞으면 위치마다 다른 무늬가 됩니다", "온도 τ = ", "다음 글자 후보 다섯과 확률 (위 글의 마지막 한 글자만 봄)", "입력 7×7", "1층(3×3) 5×5", "2층(3×3) 3×3", "3×3을 두 번 쌓으면 입력의 5×5를 봅니다 (세 번이면 7×7)", "가중치: 3×3 두 번 = 18C²  대  5×5 한 번 = 25C²  → 28% 적고, 비선형 함수는 한 번 더", "층 1 출력", "층 2 출력", "층 3 출력", "x̂ = (x − 배치 평균) ÷ 배치 표준편차,  y = γ·x̂ + β", "층마다 출력의 평균·크기가 제각각 — 다음 층은 늘 새 눈금에 맞춰야 함", "y = wᵀx (사영한 값)", "방향", "분리도", "모집단 평균 ", "흔들림 ±", "번째", "검증", "학습", "평균 ", "결정경계 r = ", "기울기 w₁", "절편 w₀", "잔차 제곱합 E", "주황 = 직선 위(+)", "파랑 = 직선 아래(−)", "반복", "시작 전", "목적함수 J", "★ = 대표 벡터(군집 평균)", "원래 그림(잡음 섞임)", "색 ", "개로 묶은 그림", "아니오", "예", "마리", "원래 사진 (숫자 ", "주성분 ", "개로 복원", "픽셀 오차 ", "  ·  설명 비율 ", "하루봇 3 · 판단 편 시각화", "<div class=\"ms-b\"><button type=\"button\" class=\"ms-p\" aria-label=\"이전 장면\">◀</button><button type=\"button\" class=\"ms-pl\" aria-label=\"멈춤\">❚❚</button><button type=\"button\" class=\"ms-n\" aria-label=\"다음 장면\">▶</button><button type=\"button\" class=\"ms-sp\" aria-label=\"이전 계산 단계\">◁ 단계</button><button type=\"button\" class=\"ms-sn\" aria-label=\"다음 계산 단계\">단계 ▷</button><div class=\"ms-d\"></div><a class=\"ms-l\" href=\"#\"></a></div>", "단계 본문으로 ↓", "▶ 재생", "멈춤", "재생", "알 수 없는 장면: ", "장면 오류: ", "주", " (준비 중)", "시아", "모아", "다음 말을 예상"],STR=null;function Z(i){return (STR&&STR[i])||KO[i]}
var W=640,H=360;
var K={bg:"#0b1220",panel:"#111a2e",grid:"#1e293b",line:"#334155",dim:"#64748b",txt:"#e2e8f0",soft:"#94a3b8",
 teal:"#2dd4bf",cyan:"#38bdf8",orange:"#fb923c",yellow:"#fde047",red:"#f87171",green:"#4ade80",violet:"#a78bfa",pink:"#f472b6"};
var PAL=[K.teal,K.orange,K.cyan,K.yellow,K.violet,K.pink,K.green,K.red];
var CSS=".mstage{background:"+K.bg+";color:"+K.txt+";border-radius:18px;padding:18px 18px 14px;box-shadow:0 10px 30px rgba(2,6,23,.25);border:1px solid #1f2a44;position:relative;overflow:hidden}"+
".mstage .ms-k{margin:0;color:"+K.orange+";font-size:.72rem;font-weight:800;letter-spacing:.12em}"+
".mstage .ms-t{margin:.15em 0 .1em;font-size:1.22rem;font-weight:800;color:#fff;line-height:1.35}"+
".mstage .ms-s{margin:0;color:"+K.yellow+";font-size:.86rem;font-weight:700;letter-spacing:.04em}"+
".mstage .ms-v{margin:10px 0 6px;background:"+K.panel+";border-radius:12px;border:1px solid #1e293b}"+
".mstage svg{display:block;width:100%;height:auto}"+
".mstage .ms-c{min-height:3.1em;margin:6px 2px 8px;font-size:.95rem;line-height:1.6;color:"+K.txt+"}"+
".mstage .ms-c b{color:"+K.yellow+"}"+
".mstage .ms-b{display:flex;flex-wrap:wrap;align-items:center;gap:8px}"+
".mstage button{background:#1e293b;color:#fff;border:1px solid #334155;border-radius:10px;padding:6px 12px;font:inherit;font-size:.9rem;cursor:pointer;min-width:42px}"+
".mstage button:hover{background:#334155}.mstage button:focus-visible{outline:2px solid "+K.yellow+";outline-offset:2px}"+
".mstage .ms-d{display:flex;gap:5px;flex:1;min-width:120px}"+
".mstage .ms-d i{flex:1;height:6px;border-radius:4px;background:#1e293b;position:relative;overflow:hidden;cursor:pointer}"+
".mstage .ms-d i b{position:absolute;left:0;top:0;bottom:0;width:0;background:"+K.teal+"}"+
".mstage .ms-d i.on{background:#334155}"+
".mstage .ms-l{color:"+K.cyan+";font-size:.85rem;text-decoration:none;white-space:nowrap}.mstage .ms-l:hover{text-decoration:underline}"+
".mstage .ms-list{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 0}.mstage .ms-list button{font-size:.78rem;padding:4px 9px;color:"+K.soft+"}"+
".mstage .ms-list button.on{color:#0b1220;background:"+K.teal+";border-color:"+K.teal+"}"+
".mstage.mini{padding:12px 12px 10px}.mstage.mini .ms-t{font-size:1rem}"+
".mcards{display:grid;grid-template-columns:repeat(5,1fr);gap:10px}"+
".mcards a{display:block;background:"+K.panel+";border:1px solid #1e293b;border-radius:12px;padding:10px;color:"+K.txt+";text-decoration:none;transition:all .35s}"+
".mcards a.on{border-color:"+K.teal+";box-shadow:0 0 0 2px "+K.teal+" inset,0 0 22px rgba(45,212,191,.35)}"+
".mcards a .n{display:inline-block;min-width:24px;height:24px;border-radius:12px;background:#1e293b;color:"+K.yellow+";font-weight:800;font-size:.8rem;text-align:center;line-height:24px;margin-right:6px}"+
".mcards a.on .n{background:"+K.yellow+";color:#0b1220}"+
".mcards a .h{font-weight:800;font-size:.9rem}.mcards a .s{display:block;color:"+K.soft+";font-size:.75rem;line-height:1.45;margin-top:6px}"+
".mcards a svg{margin:6px 0 2px;background:#0b1220;border-radius:8px}"+
".mcards a.boss{border-color:#7c2d12}.mcards a.soon{opacity:.55;cursor:default}"+
"@media (max-width:860px){.mcards{grid-template-columns:repeat(3,1fr)}}@media (max-width:520px){.mcards{grid-template-columns:repeat(2,1fr)}.mstage{padding:12px}.mstage .ms-t{font-size:1.05rem}.mstage .ms-c{font-size:.88rem}}";

/* ---------- 그리기 도우미 ---------- */
function A(o){var s="";for(var k in o)if(o[k]!=null)s+=" "+k+'="'+o[k]+'"';return s}
function E(n,a,inner){return "<"+n+A(a)+(inner==null?"/>":">"+inner+"</"+n+">")}
function T(x,y,s,o){o=o||{};return E("text",{x:r1(x),y:r1(y),"text-anchor":o.a||"middle","font-size":o.s||13,fill:o.c||K.txt,"font-weight":o.w||null,opacity:o.o==null?null:r2(o.o),"font-family":o.m?"ui-monospace,Menlo,Consolas,monospace":null},esc(s))}
function L(x1,y1,x2,y2,c,w,o,d){return E("line",{x1:r1(x1),y1:r1(y1),x2:r1(x2),y2:r1(y2),stroke:c||K.line,"stroke-width":w||1.5,opacity:o==null?null:r2(o),"stroke-dasharray":d||null,"stroke-linecap":"round"})}
function R(x,y,w,h,f,o){o=o||{};return E("rect",{x:r1(x),y:r1(y),width:r1(Math.max(0,w)),height:r1(Math.max(0,h)),rx:o.rx==null?4:o.rx,fill:f||"none",stroke:o.st||null,"stroke-width":o.sw||null,opacity:o.o==null?null:r2(o.o)})}
function C(x,y,r,f,o){o=o||{};return E("circle",{cx:r1(x),cy:r1(y),r:r1(r),fill:f||"none",stroke:o.st||null,"stroke-width":o.sw||null,opacity:o.o==null?null:r2(o.o)})}
function P(d,c,w,o,f){return E("path",{d:d,fill:f||"none",stroke:c||K.line,"stroke-width":w||2,opacity:o==null?null:r2(o),"stroke-linejoin":"round","stroke-linecap":"round"})}
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")}
function r1(v){return Math.round(v*10)/10}function r2(v){return Math.round(v*100)/100}
function cl(v,a,b){return v<a?a:v>b?b:v}
function seg(p,a,b){return cl((p-a)/(b-a),0,1)}
function ez(x){return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2}
function lerp(a,b,t){return a+(b-a)*t}
function f(v,d){if(v==null||!isFinite(v))return "–";d=d==null?2:d;var s=(Math.round(v*Math.pow(10,d))/Math.pow(10,d)).toFixed(d);return s==="-0"||/^-0\.0*$/.test(s)?s.slice(1):s}
function big(v){if(v>=1e9)return f(v/1e9,1)+"B";if(v>=1e6)return f(v/1e6,1)+"M";if(v>=1e3)return f(v/1e3,1)+"K";return f(v,0)}
function rng(seed){var a=(seed*2654435761)>>>0;return function(){a=(a+0x6D2B79F5)>>>0;var t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296}}
function arrow(x1,y1,x2,y2,c,w,o){var a=Math.atan2(y2-y1,x2-x1),h=7;return L(x1,y1,x2,y2,c,w,o)+P("M"+r1(x2-h*Math.cos(a-.45))+" "+r1(y2-h*Math.sin(a-.45))+"L"+r1(x2)+" "+r1(y2)+"L"+r1(x2-h*Math.cos(a+.45))+" "+r1(y2-h*Math.sin(a+.45)),c,w,o)}
function heat(v,lo,hi,col){var t=cl((v-lo)/((hi-lo)||1),0,1);col=col||"teal";
 if(col==="div"){return t<.5?"rgba(56,189,248,"+r2((.5-t)*2)+")":"rgba(251,146,60,"+r2((t-.5)*2)+")"}
 var c={teal:[45,212,191],orange:[251,146,60],cyan:[56,189,248],yellow:[253,224,71]}[col]||[45,212,191];
 return "rgba("+c[0]+","+c[1]+","+c[2]+","+r2(.08+.92*t)+")"}
function grid(x,y,cs,M,lo,hi,col,o){o=o||{};var s="",n=M.length,m=M[0].length;
 for(var i=0;i<n;i++)for(var j=0;j<m;j++){var v=M[i][j];var show=o.mask?o.mask(i,j):true;
  s+=R(x+j*cs,y+i*cs,cs-1,cs-1,show?heat(v,lo,hi,col):"#0f172a",{rx:2});
  if(o.num&&show&&cs>=16)s+=T(x+j*cs+cs/2-.5,y+i*cs+cs/2+4,o.num(v),{s:Math.min(12,cs*.42),c:"#e2e8f0"})}
 return s}
function axes(x,y,w,h,o){o=o||{};var s=R(x,y,w,h,"none",{st:K.grid,rx:6});
 if(o.zx!=null)s+=L(x,o.zx,x+w,o.zx,K.line,1);if(o.zy!=null)s+=L(o.zy,y,o.zy,y+h,K.line,1);
 if(o.xl)s+=T(x+w-4,y+h+30,o.xl,{s:11,a:"end",c:K.soft});if(o.yl)s+=T(x+4,y-6,o.yl,{s:11,c:K.soft,a:"start"});return s}
function poly(pts){var d="";for(var i=0;i<pts.length;i++)d+=(i?"L":"M")+r1(pts[i][0])+" "+r1(pts[i][1]);return d}

/* ---------- 활성함수 ---------- */
var ACT={step:function(u){return u>=0?1:0},sigmoid:function(u){return 1/(1+Math.exp(-u))},tanh:function(u){return Math.tanh(u)},
 relu:function(u){return Math.max(0,u)},leaky:function(u){return Math.max(.1*u,u)},
 elu:function(u){return u>=0?u:Math.exp(u)-1},silu:function(u){return u/(1+Math.exp(-u))},
 gelu:function(u){return .5*u*(1+Math.tanh(.7978845608*(u+.044715*u*u*u)))}};
var ACTN;function NAMES1(){ACTN={step:Z(0),sigmoid:Z(1),tanh:"tanh",relu:"ReLU",leaky:"Leaky ReLU (α=0.1)",elu:"ELU",silu:Z(2),gelu:"GELU"}}NAMES1();

/* ---------- 장면 그리기 ---------- */
var S={};

/* 1) 뉴런 하나: 입력 × 가중치 → Σ → 활성함수 → 출력 */
S.neuron=function(sc,p){var xs=sc.xs,ws=sc.ws,n=xs.length,b=sc.b||0,act=ACT[sc.act||"step"],s="";
 var cx=330,cy=170,ys=[];for(var i=0;i<n;i++)ys.push(n===1?cy:70+i*(200/(n-1)));
 var u=b;for(i=0;i<n;i++)u+=xs[i]*ws[i];var y=act(u);
 for(i=0;i<n;i++){var q=seg(p,.05+i*.08,.25+i*.08),x0=90,y0=ys[i];
  s+=L(x0+22,y0,cx-36,cy,K.line,1.6);
  s+=C(x0,y0,22,"#0f172a",{st:K.cyan,sw:2})+T(x0,y0+5,f(xs[i],2),{s:12,m:1})+T(x0-38,y0+5,(sc.names?sc.names[i]:"x"+(i+1)),{s:12,c:K.soft});
  var mx=lerp(x0+22,cx-36,.5),my=lerp(y0,cy,.5);
  s+=T(mx,my-8,"w"+(i+1)+"="+f(ws[i],2),{s:11,c:K.orange,m:1});
  if(q>0&&q<1)s+=C(lerp(x0+22,cx-36,ez(q)),lerp(y0,cy,ez(q)),5,K.yellow);
  var qq=seg(p,.3+i*.07,.4+i*.07);if(qq>0)s+=T(400,40+i*22,f(xs[i],2)+" × "+f(ws[i],2)+" = "+f(xs[i]*ws[i],3),{s:12,a:"start",m:1,o:qq,c:K.txt})}
 var qs=seg(p,.55,.65);s+=C(cx,cy,36,"#0f172a",{st:qs>0?K.yellow:K.line,sw:2.5})+T(cx,cy+7,"Σ",{s:24,w:700,c:qs>0?K.yellow:K.soft});
 if(qs>0)s+=T(400,52+n*22,"+ b("+f(b,2)+")  →  u = "+f(u,3),{s:13,a:"start",m:1,c:K.yellow,o:qs});
 var qa=seg(p,.68,.82),ax=430,ay=230,aw=110,ah=70;
 s+=L(cx+36,cy,ax,cy,K.line,1.6)+R(ax,cy-28,aw,56,"#0f172a",{st:qa>0?K.teal:K.line,sw:2,rx:8});
 var pts=[];for(var k=0;k<=40;k++){var uu=-4+8*k/40;pts.push([ax+6+(aw-12)*k/40,cy+18-36*cl((act(uu)-(sc.act==="tanh"?-1:0))/(sc.act==="tanh"?2:sc.act==="relu"?4:1),0,1)])}
 s+=P(poly(pts),K.teal,2,.9);if(qa>0){var px=ax+6+(aw-12)*cl((u+4)/8,0,1);s+=C(px,cy+18-36*cl(sc.act==="relu"?y/4:y,0,1),5,K.yellow,{o:qa})}
 s+=T(ax+aw/2,cy+46,"φ = "+(ACTN[sc.act||"step"]),{s:11,c:K.soft});
 var qo=seg(p,.85,.95);s+=L(ax+aw,cy,580,cy,qo>0?K.yellow:K.line,2)+C(598,cy,20,qo>0?"rgba(253,224,71,.18)":"#0f172a",{st:qo>0?K.yellow:K.line,sw:2})+T(598,cy+5,qo>0?f(y,sc.act==="step"?0:3):"y",{s:13,m:1,c:qo>0?K.yellow:K.soft});
 if(qo>0&&sc.out)s+=T(598,cy+40,sc.out[y>=.5?1:0],{s:12,c:K.yellow,o:qo});
 return s};

/* 2) 활성함수 도감 */
S.actfn=function(sc,p){var fs=sc.fns,s="",cols=3,pw=190,ph=140,u=lerp(-3.5,3.5,seg(p,.3,.95));
 for(var i=0;i<fs.length;i++){var fn=ACT[fs[i]],x=20+(i%cols)*(pw+15),y=24+Math.floor(i/cols)*(ph+30);
  var lo=fs[i]==="tanh"?-1.2:fs[i]==="step"||fs[i]==="sigmoid"?-.2:-1.2,hi=fs[i]==="step"||fs[i]==="sigmoid"?1.2:3.6;
  var X=function(v){return x+8+(pw-16)*(v+4)/8},Y=function(v){return y+ph-8-(ph-16)*(v-lo)/(hi-lo)};
  s+=axes(x,y,pw,ph,{zx:Y(0),zy:X(0)});var pts=[],q=seg(p,i*.04,.3+i*.04);
  for(var k=0;k<=Math.round(80*q);k++){var v=-4+8*k/80;pts.push([X(v),Y(cl(fn(v),lo,hi))])}
  if(pts.length>1)s+=P(poly(pts),PAL[i%PAL.length],2.4);
  s+=T(x+8,y+16,ACTN[fs[i]],{s:12,a:"start",w:700,c:PAL[i%PAL.length]});
  if(p>.3){var yv=fn(u);s+=L(X(u),y+4,X(u),y+ph-4,K.dim,1,.6,"3 3")+C(X(u),Y(cl(yv,lo,hi)),5,K.yellow);
   s+=T(x+pw-8,y+ph-12,"u="+f(u,1)+" → "+f(yv,2),{s:11,a:"end",m:1,c:K.yellow})}}
 return s};

/* 3) 산점도 + 움직이는 결정 경계 (퍼셉트론 학습 기록) */
S.scatter=function(sc,p){var pts=sc.pts,hist=sc.hist,s="",x0=50,y0=24,w=400,h=300;
 var xr=sc.xr||[-2.2,3.2],yr=sc.yr||[-2,2.6];var X=function(v){return x0+w*(v-xr[0])/(xr[1]-xr[0])},Y=function(v){return y0+h-h*(v-yr[0])/(yr[1]-yr[0])};
 var k=Math.min(hist.length-1,Math.floor(ez(seg(p,.08,.9))*(hist.length-1))),hw=hist[k],w1=hw[0],w2=hw[1],b=hw[2];
 s+=axes(x0,y0,w,h,{xl:sc.xl,yl:sc.yl});
 /* 경계선 */
 var ok=0,shade="";
 if(Math.abs(w1)+Math.abs(w2)>1e-9){var ln=[];
  if(Math.abs(w2)>1e-6){ln=[[xr[0],-(w1*xr[0]+b)/w2],[xr[1],-(w1*xr[1]+b)/w2]]}else{ln=[[-b/w1,yr[0]],[-b/w1,yr[1]]]}
  s+=E("clipPath",{id:"scclip"},R(x0,y0,w,h,"#000"));
  var far=[[X(ln[0][0]),Y(ln[0][1])],[X(ln[1][0]),Y(ln[1][1])]];
  var nx=w1,ny=w2,nn=Math.hypot(nx,ny);var dx=nx/nn*600,dy=-ny/nn*600;
  shade=E("path",{d:poly([far[0],far[1],[far[1][0]+dx,far[1][1]+dy],[far[0][0]+dx,far[0][1]+dy]])+"Z",fill:"rgba(253,224,71,.08)","clip-path":"url(#scclip)"});
  s+=shade+E("g",{"clip-path":"url(#scclip)"},L(far[0][0],far[0][1],far[1][0],far[1][1],K.yellow,2.5))}
 for(var i=0;i<pts.length;i++){var q=pts[i],yh=(w1*q[0]+w2*q[1]+b)>=0?1:0,good=yh===q[2];if(good)ok++;
  s+=C(X(q[0]),Y(q[1]),q[2]?5:4,q[2]?K.orange:"rgba(56,189,248,.75)",{st:good?null:K.red,sw:good?null:2})}
 var acc=ok/pts.length,ex=470;
 s+=T(ex,50,sc.cls[1],{s:13,a:"start",c:K.orange,w:700})+C(ex-10,46,5,K.orange)+T(ex,72,sc.cls[0],{s:13,a:"start",c:K.cyan,w:700})+C(ex-10,68,4,K.cyan);
 s+=T(ex-14,112,Z(3),{s:12,a:"start",c:K.soft})+T(ex-14,136,(hw[4]||k)+Z(4),{s:20,a:"start",w:800,m:1,c:K.yellow});
 s+=T(ex-14,170,Z(5),{s:12,a:"start",c:K.soft})+T(ex-14,194,String(hw[3]),{s:20,a:"start",w:800,m:1});
 s+=T(ex-14,228,Z(6),{s:12,a:"start",c:K.soft})+T(ex-14,252,f(acc,3),{s:20,a:"start",w:800,m:1,c:acc===1?K.green:K.txt});
 s+=T(ex-14,290,"w=("+f(w1,2)+", "+f(w2,2)+")",{s:11,a:"start",m:1,c:K.soft})+T(ex-14,308,"b="+f(b,2),{s:11,a:"start",m:1,c:K.soft});
 s+=T(ex-14,334,Z(7),{s:10.5,a:"start",c:K.red});
 return s};

/* 4) AND · OR · XOR — 직선 하나로 가를 수 있나 */
S.gates=function(sc,p){var s="",G=[["AND",[0,0,0,1]],["OR",[0,1,1,1]],["XOR",[0,1,1,0]]],P4=[[0,0],[0,1],[1,0],[1,1]];
 for(var g=0;g<3;g++){var x=24+g*205,y=40,sz=180;var X=function(v){return x+30+v*120},Y=function(v){return y+150-v*120};
  s+=R(x,y-10,sz+10,sz+20,"none",{st:K.grid,rx:10})+T(x+sz/2+5,y+8,G[g][0],{s:15,w:800,c:g===2?K.orange:K.teal});
  for(var k=0;k<4;k++)s+=C(X(P4[k][0]),Y(P4[k][1]),10,G[g][1][k]?K.orange:"#0f172a",{st:G[g][1][k]?null:K.cyan,sw:2.5});
  var q=seg(p,g*.2,g*.2+.18);
  if(g<2&&q>0){var c=g===0?1.5:.5;s+=L(X(c-1.25),Y(1.25),X(1.25),Y(c-1.25),K.yellow,2.5,q);
   s+=T(x+sz/2+5,y+sz+2,Z(8),{s:12,c:K.green,o:q})}
  if(g===2){var qa=seg(p,.4,.72);if(qa>0&&qa<1){var ang=Math.PI*qa*2.2,cx=X(.5),cy=Y(.5);s+=L(cx-110*Math.cos(ang),cy-110*Math.sin(ang),cx+110*Math.cos(ang),cy+110*Math.sin(ang),K.red,2,.8);s+=T(x+sz/2+5,y+sz+2,Z(9),{s:12,c:K.red})}
   var qb=seg(p,.74,.9);if(qb>0){s+=E("path",{d:poly([[X(-.25),Y(.75)],[X(.25),Y(1.25)],[X(1.25),Y(.25)],[X(.75),Y(-.25)]])+"Z",fill:"rgba(253,224,71,.14)",opacity:r2(qb)});
    s+=L(X(-.25),Y(.75),X(.75),Y(-.25),K.yellow,2.5,qb)+L(X(.25),Y(1.25),X(1.25),Y(.25),K.yellow,2.5,qb);s+=T(x+sz/2+5,y+sz+2,Z(10),{s:12,c:K.green,o:qb})}}}
 s+=T(320,330,"○ = 0   ● = 1",{s:12,c:K.soft});return s};

/* 5) 신경망 학습 — 앞으로 흐르고(주황) 거꾸로 고친다(빨강), 손실 곡선 */
S.net=function(sc,p){var Ls=sc.layers,s="",nL=Ls.length,x0=40,x1=sc.loss?400:600,y0=40,y1=300,cyc=sc.cycles||3;
 var cp=p*cyc,ci=Math.min(cyc-1,Math.floor(cp)),cq=cp-ci,fwd=sc.back===false?cq:cl(cq/.55,0,1),bwd=sc.back===false?0:cl((cq-.55)/.45,0,1);
 var pos=[];for(var l=0;l<nL;l++){var n=Ls[l],xx=x0+(x1-x0)*l/(nL-1);pos.push([]);for(var i=0;i<n;i++)pos[l].push([xx,n===1?(y0+y1)/2:y0+(y1-y0)*(i+.5)/n])}
 var rr=rng(7+ci*31),drp=function(l,i){return !!sc.drop&&l>0&&l<nL-1&&rng(101+ci*13+l*7+i*3)()<sc.drop};
 for(l=0;l<nL-1;l++){var act=fwd*(nL-1)>l&&fwd*(nL-1)<l+1.001,bk=bwd>0&&(1-bwd)*(nL-1)<=l+1&&(1-bwd)*(nL-1)>l-.001;
  for(i=0;i<pos[l].length;i++)for(var j=0;j<pos[l+1].length;j++){var w=rr()*2-1;if(drp(l,i)||drp(l+1,j))continue;
   s+=L(pos[l][i][0],pos[l][i][1],pos[l+1][j][0],pos[l+1][j][1],bk?K.red:act?(w>0?K.orange:K.cyan):K.line,bk||act?1.2:.6,bk||act?.75:.45)}}
 var rv=rng(3+ci*17);
 for(l=0;l<nL;l++)for(i=0;i<pos[l].length;i++){var v=rv(),lit=fwd*(nL-1)>=l-.001,rad=Math.max(7,Math.min(15,130/Math.max(Ls[l],6)));
  var X=pos[l][i][0],Y=pos[l][i][1];s+=C(X,Y,rad,"#0f172a",{st:l===0?K.green:l===nL-1?K.yellow:K.cyan,sw:2});
  if(lit){var hh=2*rad*v;s+=E("clipPath",{id:"nc"+l+"_"+i},C(X,Y,rad-1.5,"#000"))+E("rect",{x:r1(X-rad),y:r1(Y+rad-hh),width:r1(2*rad),height:r1(hh),fill:l===0?"rgba(74,222,128,.8)":"rgba(56,189,248,.75)","clip-path":"url(#nc"+l+"_"+i+")"})}
  if(bwd>0&&(1-bwd)*(nL-1)<=l+.001&&l>0)s+=C(X,Y,rad+3,"none",{st:K.red,sw:1.6,o:.8});
  if(drp(l,i))s+=C(X,Y,rad+1,"#0b1220",{st:K.dim,sw:1.5})+L(X-rad*.7,Y-rad*.7,X+rad*.7,Y+rad*.7,K.red,2)+L(X-rad*.7,Y+rad*.7,X+rad*.7,Y-rad*.7,K.red,2)}
 if(sc.labels){for(l=0;l<nL;l++)s+=T(pos[l][0][0],y1+28,sc.labels[l]||"",{s:11,c:K.soft})}
 if(sc.outs){var lo=pos[nL-1];for(i=0;i<lo.length;i++)s+=T(lo[i][0]+20,lo[i][1]+4,sc.outs[i],{s:11,a:"start",c:K.yellow})}
 if(sc.loss){var Lx=440,Ly=60,Lw=180,Lh=150,ls=sc.loss,mx=Math.max.apply(null,ls),mn=Math.min.apply(null,ls);
  s+=axes(Lx,Ly,Lw,Lh,{xl:sc.lossx||Z(5),yl:sc.lossy||Z(11)});var upto=Math.max(2,Math.round(ls.length*p)),pts=[];
  for(var k=0;k<upto;k++)pts.push([Lx+Lw*k/(ls.length-1),Ly+Lh-8-(Lh-16)*(ls[k]-mn)/((mx-mn)||1)]);s+=P(poly(pts),K.red,2.2);
  s+=C(pts[pts.length-1][0],pts[pts.length-1][1],4,K.yellow)+T(Lx+Lw,Ly+Lh+34,(sc.lossk||Z(11))+" "+f(ls[upto-1],3),{s:13,a:"end",m:1,c:K.yellow});
  if(sc.acc)s+=T(Lx,Ly+Lh+34,Z(12)+f(sc.acc[Math.min(sc.acc.length-1,Math.round((sc.acc.length-1)*p))],3),{s:13,a:"start",m:1,c:K.green})}
 s+=T(x0,24,bwd>0?Z(13):Z(14),{s:12.5,a:"start",c:bwd>0?K.red:K.orange,w:700});
 return s};

/* 6) 텐서의 차수와 모양 */
S.tensor=function(sc,p){var s="",items=[[Z(15),"()",1,1,1],[Z(16),"(3,)",1,3,1],[Z(17),"(2, 3)",2,3,1],[Z(18),"(4, 2, 3)",2,3,4]],cs=26,nums=[5,1,2,3,4,5,6];
 for(var t=0;t<4;t++){var q=ez(seg(p,t*.2,t*.2+.22)),x=30+t*152,y=110;if(q<=0)continue;
  var it=items[t];for(var d=it[4]-1;d>=0;d--){var ox=x+d*13,oy=y-d*13;
   for(var i=0;i<it[2];i++)for(var j=0;j<it[3];j++){var X=ox+j*cs,Y=oy+i*cs+40*(1-q);s+=R(X,Y,cs-3,cs-3,d===0?"#123b3a":"#0d2a2a",{st:d===0?K.teal:"#1f6f68",sw:1.2,o:q});
    if(d===0)s+=T(X+cs/2-1.5,Y+cs/2+3,String(t===0?5:(i*it[3]+j+1)),{s:11,m:1,o:q})}}
  s+=T(x+50,215,it[0],{s:13,w:700,c:K.yellow,o:q})+T(x+50,238,"shape "+it[1],{s:12,m:1,c:K.soft,o:q})}
 var q2=seg(p,.85,1);s+=T(320,290,Z(19),{s:13,o:q2});
 s+=T(320,314,Z(20),{s:12.5,c:K.cyan,o:q2});return s};

/* 7) 계산 그래프 — 값은 앞으로, 기울기는 거꾸로 */
S.graph=function(sc,p){var s="",N=sc.nodes,idx={},i;for(i=0;i<N.length;i++)idx[N[i][0]]=N[i];
 var nf=N.length,fq=seg(p,0,.5),bq=seg(p,.5,.95);
 for(i=0;i<sc.edges.length;i++){var a=idx[sc.edges[i][0]],b=idx[sc.edges[i][1]];var ai=N.indexOf(a),bi=N.indexOf(b);
  var on=fq*nf>bi-.5,bk=bq*nf>(nf-1-ai)-.5&&bq>0;s+=arrow(a[2]+(b[2]>a[2]?34:0),a[3],b[2]-(b[2]>a[2]?34:0),b[3],bk?K.orange:on?K.teal:K.line,bk||on?2.2:1.4);}
 for(i=0;i<nf;i++){var n=N[i],lit=fq*nf>i-.3,blit=bq*nf>(nf-1-i)-.3&&bq>0;var op=n[5]==="op";
  s+=op?C(n[2],n[3],26,"#0f172a",{st:lit?K.yellow:K.line,sw:2}):R(n[2]-34,n[3]-20,68,40,"#0f172a",{st:lit?K.teal:K.line,sw:2,rx:10});
  s+=T(n[2],n[3]+5,n[1],{s:op?18:13,w:700,c:op?K.yellow:K.txt});
  if(lit&&sc.fwd[n[0]]!=null)s+=T(n[2],n[3]-30,sc.fwd[n[0]],{s:12,m:1,c:K.teal});
  if(blit&&sc.bwd[n[0]]!=null)s+=T(n[2],n[3]+44,sc.bwd[n[0]],{s:12,m:1,c:K.orange})}
 s+=T(320,24,bq>0?Z(21):Z(22),{s:13,w:700,c:bq>0?K.orange:K.teal});return s};

/* 8) 순환 단계(학습 반복문 등) */
S.cycle=function(sc,p){var st=sc.steps,n=st.length,s="",cx=320,cy=185,R0=125,cur=Math.floor((p*(sc.turns||2)*n))%n;
 s+=C(cx,cy,R0,"none",{st:K.grid,sw:2});
 for(var i=0;i<n;i++){var a=-Math.PI/2+2*Math.PI*i/n,x=cx+R0*Math.cos(a),y=cy+R0*Math.sin(a),on=i===cur;
  var a2=-Math.PI/2+2*Math.PI*(i+.5)/n;s+=C(cx+R0*Math.cos(a2),cy+R0*Math.sin(a2),3,on?K.yellow:K.line);
  s+=R(x-70,y-22,140,44,on?"rgba(253,224,71,.15)":"#0f172a",{st:on?K.yellow:K.line,sw:on?2.5:1.5,rx:12});
  s+=T(x,y-2,(i+1)+". "+st[i][0],{s:13,w:700,c:on?K.yellow:K.txt,m:st[i][2]?1:0})+T(x,y+15,st[i][1]||"",{s:10.5,c:K.soft})}
 s+=T(cx,cy-4,sc.center||"",{s:15,w:800,c:K.teal})+T(cx,cy+18,sc.center2||"",{s:12,c:K.soft});return s};

/* 9) 블록이 이어지는 흐름(구조도) — 가로 또는 세로 */
S.flow=function(sc,p){var B=sc.blocks,n=B.length,s="",gap=sc.gap==null?14:sc.gap,vert=sc.dir==="v";
 var tot=vert?280:600,bw=(tot-gap*(n-1))/n,x0=20,y0=vert?320:180,pp=ez(seg(p,0,.85));
 var cur=Math.min(n-1,Math.floor(pp*n));
 for(var i=0;i<n;i++){var b=B[i],q=seg(p,i/n*.85,(i+1)/n*.85),hh=(b[2]||.5)*(vert?40:220),dep=Math.min(6,b[3]||1),col=b[4]?K[b[4]]||b[4]:K.teal;
  var X,Y,w;if(vert){w=sc.width||360;X=(W-w)/2;Y=y0-(i+1)*bw-i*gap+gap;hh=bw}else{w=bw;X=x0+i*(bw+gap);Y=y0-hh/2}
  for(var d=dep-1;d>=0;d--)s+=R(X+d*4,Y-d*4,w-(vert?0:dep*4),hh,i<=cur&&q>0?"rgba(15,23,42,.95)":"#0f172a",{st:i<=cur&&q>0?col:K.line,sw:i===cur?2.6:1.4,rx:6,o:.35+.65*Math.max(.25,q)});
  var tx=X+(vert?w/2:(w-dep*4)/2),ty=Y+hh/2;
  s+=T(tx,ty+(vert?5:-2),b[0],{s:vert?13:Math.min(12.5,w/5.2),w:700,c:i<=cur&&q>0?"#fff":K.soft});
  if(b[1])s+=T(tx,vert?ty+5:Y+hh+18,b[1],{s:vert?11:Math.min(11,w/5.6),c:i<=cur&&q>0?col:K.dim,m:1,a:vert?"middle":"middle"});
  if(vert&&b[1]){}
  if(i<n-1){if(vert)s+=arrow(W/2,Y-1,W/2,Y-gap+2,i<cur?K.yellow:K.line,1.6);else s+=arrow(X+w-dep*4+1,y0,X+w+gap-1,y0,i<cur?K.yellow:K.line,1.6)}}
 if(vert&&B.length){for(i=0;i<n;i++){}}
 if(sc.note)s+=T(320,vert?20:340,sc.note,{s:12.5,c:K.soft});
 if(sc.skip){sc.skip.forEach(function(sk){var a=sk[0],b=sk[1],qq=seg(p,.5,.8);if(vert){var w2=sc.width||360,xl=(W-w2)/2-18,ya=y0-(a+1)*bw-a*gap+gap+bw/2,yb=y0-(b+1)*bw-b*gap+gap+bw/2;
   s+=P("M"+((W-w2)/2)+" "+r1(ya)+" C"+r1(xl-30)+" "+r1(ya)+" "+r1(xl-30)+" "+r1(yb)+" "+((W-w2)/2)+" "+r1(yb),K.orange,2.4,.3+.7*qq)+T(xl-34,(ya+yb)/2+4,sk[2]||Z(23),{s:11,a:"end",c:K.orange,o:.3+.7*qq})}
  else{var xa=x0+a*(bw+gap)+bw/2,xb=x0+b*(bw+gap)+bw/2;s+=P("M"+r1(xa)+" "+(y0-70)+" C"+r1(xa)+" "+(y0-150)+" "+r1(xb)+" "+(y0-150)+" "+r1(xb)+" "+(y0-70),K.orange,2.4,.3+.7*qq)+T((xa+xb)/2,y0-128,sk[2]||Z(24),{s:12,c:K.orange,w:700,o:.3+.7*qq})}})}
 /* 펄스 */
 if(p<.9){var k=pp*n,ii=Math.min(n-1,Math.floor(k));if(vert){var yy=y0-(k)*(bw+gap)+gap/2;s+=C(W/2+(sc.width||360)/2+16,cl(yy,30,330),6,K.yellow)}else{s+=C(x0+k*(bw+gap)-gap/2,y0+ (sc.pulseY||0),6,K.yellow)}}
 return s};

/* 10) 손실 곡선 위 경사하강 (1차원) */
S.descent=function(sc,p){var s="",kind=sc.kind||"convex",fn,df,xr=[-3,3];
 if(kind==="convex"){fn=function(x){return .5*x*x};df=function(x){return x}}else{fn=function(x){return .25*x*x*x*x-x*x+.35*x+1.2};df=function(x){return x*x*x-2*x+.35};xr=[-2.1,2.1]}
 var x0=40,y0=30,w=560,h=250,ys=[];for(var k=0;k<=120;k++){var xx=lerp(xr[0],xr[1],k/120);ys.push(fn(xx))}
 var mn=Math.min.apply(null,ys),mx=Math.max.apply(null,ys);var X=function(v){return x0+w*(v-xr[0])/(xr[1]-xr[0])},Y=function(v){return y0+h-(h-10)*(v-mn)/(mx-mn)};
 var pts=[];for(k=0;k<=120;k++)pts.push([X(lerp(xr[0],xr[1],k/120)),Y(ys[k])]);s+=axes(x0,y0,w,h,{xl:sc.xl||Z(25),yl:sc.yl||Z(26)})+P(poly(pts),K.soft,2.2);
 var runs=sc.runs,steps=sc.steps||10,shown=Math.floor(ez(seg(p,.05,.95))*steps);
 for(var r=0;r<runs.length;r++){var eta=runs[r][0],x=runs[r][2]!=null?runs[r][2]:(kind==="convex"?2.6:-1.9),col=K[runs[r][1]]||runs[r][1],tr=[[x,fn(x)]],div=false;
  for(var t=0;t<shown;t++){x=x-eta*df(x);if(!isFinite(x)||Math.abs(x)>xr[1]*1.6){div=true;break}tr.push([x,fn(x)])}
  var dpts=tr.map(function(q){return [X(cl(q[0],xr[0],xr[1])),Y(Math.min(q[1],mx))]});s+=P(poly(dpts),col,1.6,.8);
  for(t=0;t<dpts.length;t++)s+=C(dpts[t][0],dpts[t][1],t===dpts.length-1?7:3,col,{o:t===dpts.length-1?1:.6});
  s+=T(x0+10,y0+h+40+0*r,"",{});s+=T(60+r*190,y0+h+44,runs[r][3]+(div?Z(27):""),{s:12.5,a:"start",c:col,w:700})}
 s+=T(320,20,Z(28)+shown+Z(29),{s:13,m:1,c:K.yellow});return s};

/* 11) 등고선 위 최적화 경로 (여러 방법 비교) */
function optPath(name,a,b,eta,start,N,seed,noise){var x=start[0],y=start[1],vx=0,vy=0,gx2=0,gy2=0,mx=0,my=0,t=0,out=[[x,y]],rr=rng(seed||1);
 for(var k=1;k<=N;k++){var gx=a*x,gy=b*y;if(noise){gx+=noise*(rr()*2-1)*2;gy+=noise*(rr()*2-1)*6}
  if(name==="sgd"){x-=eta*gx;y-=eta*gy}
  else if(name==="momentum"){vx=.9*vx-eta*gx;vy=.9*vy-eta*gy;x+=vx;y+=vy}
  else if(name==="nag"){var lx=x+.9*vx,ly=y+.9*vy,gx1=a*lx,gy1=b*ly;vx=.9*vx-eta*gx1;vy=.9*vy-eta*gy1;x+=vx;y+=vy}
  else if(name==="adagrad"){gx2+=gx*gx;gy2+=gy*gy;x-=eta*gx/(Math.sqrt(gx2)+1e-8);y-=eta*gy/(Math.sqrt(gy2)+1e-8)}
  else if(name==="rmsprop"){gx2=.9*gx2+.1*gx*gx;gy2=.9*gy2+.1*gy*gy;x-=eta*gx/(Math.sqrt(gx2)+1e-8);y-=eta*gy/(Math.sqrt(gy2)+1e-8)}
  else if(name==="adam"){t++;mx=.9*mx+.1*gx;my=.9*my+.1*gy;gx2=.999*gx2+.001*gx*gx;gy2=.999*gy2+.001*gy*gy;var mhx=mx/(1-Math.pow(.9,t)),mhy=my/(1-Math.pow(.9,t)),vhx=gx2/(1-Math.pow(.999,t)),vhy=gy2/(1-Math.pow(.999,t));x-=eta*mhx/(Math.sqrt(vhx)+1e-8);y-=eta*mhy/(Math.sqrt(vhy)+1e-8)}
  if(!isFinite(x)||!isFinite(y)||Math.abs(x)>50||Math.abs(y)>50){out.push([cl(x,-50,50),cl(y,-50,50)]);break}out.push([x,y])}
 return out}
var OPTN;function NAMES2(){OPTN={sgd:"SGD",momentum:Z(30),nag:Z(31),adagrad:"AdaGrad",rmsprop:"RMSProp",adam:"Adam"}}NAMES2();
S.contour=function(sc,p){var s="",a=sc.a||1,b=sc.b||12,x0=30,y0=20,w=420,h=300,xr=sc.xr||[-5,1.5],yr=sc.yr||[-2.2,2.2];
 var X=function(v){return x0+w*(v-xr[0])/(xr[1]-xr[0])},Y=function(v){return y0+h-h*(v-yr[0])/(yr[1]-yr[0])};
 s+=E("clipPath",{id:"ctc"},R(x0,y0,w,h,"#000"));var g="";
 for(var lv=1;lv<=9;lv++){var c=.18*lv*lv;g+=E("ellipse",{cx:r1(X(0)),cy:r1(Y(0)),rx:r1(Math.sqrt(2*c/a)*w/(xr[1]-xr[0])),ry:r1(Math.sqrt(2*c/b)*h/(yr[1]-yr[0])),fill:"none",stroke:K.grid,"stroke-width":1.2})}
 g+=C(X(0),Y(0),5,K.green);var N=sc.steps||60,shown=Math.max(1,Math.floor(ez(seg(p,.05,.95))*N)),R0=sc.runs;
 for(var r=0;r<R0.length;r++){var path=optPath(R0[r][0],a,b,R0[r][1],sc.start||[-4.5,1.6],N,11+r,R0[r][2]||0).slice(0,shown+1),col=PAL[r%PAL.length];
  g+=P(poly(path.map(function(q){return [X(q[0]),Y(q[1])]})),col,2,.9);var last=path[path.length-1];g+=C(X(last[0]),Y(last[1]),5,col)}
 s+=R(x0,y0,w,h,"none",{st:K.grid,rx:6})+E("g",{"clip-path":"url(#ctc)"},g);
 for(r=0;r<R0.length;r++){var path2=optPath(R0[r][0],a,b,R0[r][1],sc.start||[-4.5,1.6],shown,11+r,R0[r][2]||0),lst=path2[path2.length-1],J=.5*(a*lst[0]*lst[0]+b*lst[1]*lst[1]);
  s+=R(470,30+r*44,14,14,PAL[r%PAL.length],{rx:3})+T(492,42+r*44,R0[r][3]||OPTN[R0[r][0]],{s:13,a:"start",w:700})+T(492,58+r*44,"J = "+(J>999?Z(32):f(J,J<.01?4:3)),{s:11.5,a:"start",m:1,c:K.soft})}
 s+=T(470,y0+h+10,Z(33)+shown+" / "+N,{s:12,a:"start",m:1,c:K.yellow});return s};

/* 12) 선 그래프가 그려지는 장면 */
S.lines=function(sc,p){var s="",x0=56,y0=30,w=sc.w||540,h=250,se=sc.series,n=0,lo=Infinity,hi=-Infinity,lg=sc.log;
 se.forEach(function(q){n=Math.max(n,q[2].length);q[2].forEach(function(v){if(v!=null&&isFinite(v)&&(!lg||v>0)){lo=Math.min(lo,v);hi=Math.max(hi,v)}})});
 if(sc.lo!=null)lo=sc.lo;if(sc.hi!=null)hi=sc.hi;var F=lg?function(v){return Math.log10(Math.max(v,1e-12))}:function(v){return v};var A0=F(lo),B0=F(hi);if(B0-A0<1e-9)B0=A0+1;
 var X=function(i){return x0+w*i/Math.max(1,n-1)},Y=function(v){return y0+h-h*(F(v)-A0)/(B0-A0)};
 s+=axes(x0,y0,w,h,{xl:sc.xl,yl:sc.yl});var tk=lg?[]:[lo,(lo+hi)/2,hi];if(lg){for(var e=Math.ceil(A0);e<=Math.floor(B0);e++)tk.push(Math.pow(10,e))}
 tk.forEach(function(t){s+=L(x0,Y(t),x0+w,Y(t),K.grid,1)+T(x0-6,Y(t)+4,lg?(t>=1e3?big(t):String(+t.toPrecision(2))):f(t,sc.dec==null?2:sc.dec),{s:10.5,a:"end",c:K.dim})});
 if(sc.xt)sc.xt.forEach(function(t){s+=T(X(t[0]),y0+h+14,t[1],{s:10.5,c:K.dim})});
 if(sc.ref)s+=L(x0,Y(sc.ref[0]),x0+w,Y(sc.ref[0]),K.soft,1.2,.8,"5 4")+T(x0+w-4,Y(sc.ref[0])-6,sc.ref[1],{s:11,a:"end",c:K.soft});
 var upto=Math.max(2,Math.round(n*ez(seg(p,.03,.85)))),LGX=[x0+8,y0+h+48];
 se.forEach(function(q,k){var col=K[q[1]]||q[1],pts=[];for(var i=0;i<Math.min(upto,q[2].length);i++)if(q[2][i]!=null&&isFinite(q[2][i])&&(!lg||q[2][i]>0))pts.push([X(i),Y(q[2][i])]);
  if(pts.length>1)s+=P(poly(pts),col,q[3]||2.4);if(pts.length)s+=C(pts[pts.length-1][0],pts[pts.length-1][1],4,col);
  var lx=LGX[0],ly=LGX[1],tw=String(q[0]).length*7.2+30;if(lx+tw>x0+w&&lx>x0+8){lx=x0+8;ly+=16}s+=R(lx,ly-5,12,4,col,{rx:2})+T(lx+16,ly,q[0],{s:11,a:"start",c:K.soft});LGX=[lx+tw,ly]});
 if(sc.mark){var mi=sc.mark[0];if(upto>mi){s+=L(X(mi),y0,X(mi),y0+h,K.yellow,1.6,.9,"4 3")+T(X(mi)+(mi>n*.7?-6:6),y0+16,sc.mark[1],{s:12,a:mi>n*.7?"end":"start",c:K.yellow,w:700})}}
 return s};

/* 13) 막대 */
S.bars=function(sc,p){var s="",R0=sc.rows,n=R0.length,x0=sc.lw||170,w=W-x0-90,bh=Math.min(30,(290-(n-1)*8)/n),y0=(H-(n*bh+(n-1)*8))/2+(sc.title?10:0),lg=sc.log;
 var mx=sc.max||Math.max.apply(null,R0.map(function(r){return sc.neg?Math.abs(r[1]):r[1]})),mn=lg?Math.min.apply(null,R0.map(function(r){return r[1]}))/3:0;
 var Xv=function(v){return lg?w*(Math.log10(v)-Math.log10(mn))/(Math.log10(mx)-Math.log10(mn)):w*(sc.neg?Math.abs(v):v)/mx};
 if(sc.title)s+=T(320,22,sc.title,{s:13,w:700,c:K.soft});
 for(var i=0;i<n;i++){var r=R0[i],q=ez(seg(p,i/n*.7,i/n*.7+.3)),y=y0+i*(bh+8),col=K[r[2]]||r[2]||K.teal;
  s+=T(x0-10,y+bh/2+4,r[0],{s:12,a:"end",c:K.txt})+R(x0,y,Math.max(2,Xv(r[1])*q),bh,col,{rx:5,o:.9});
  if(q>.6)s+=T(x0+Xv(r[1])*q+8,y+bh/2+4,(sc.fmt==="big"?big(r[1]):f(r[1],sc.dec==null?1:sc.dec))+(sc.unit||"")+(r[3]?"  "+r[3]:""),{s:12,a:"start",m:1,c:K.yellow,o:seg(q,.6,1)})}
 if(sc.ref){var rx=x0+Xv(sc.ref[0]);s+=L(rx,y0-10,rx,y0+n*(bh+8),K.soft,1.4,.9,"5 4")+T(rx,y0-14,sc.ref[1],{s:11,c:K.soft})}
 return s};

/* 14) 합성곱 · 풀링 창 밀기 */
S.conv=function(sc,p){var s="",I=sc.img,n=I.length,k=sc.k?sc.k.length:sc.ks||2,st=sc.stride||1,pad=sc.pad||0,mode=sc.mode||"conv";
 var N=n+2*pad,o=Math.floor((N-k)/st)+1,cs=Math.min(30,230/N),x0=30,y0=50,ox=410,oy=70,ocs=Math.min(40,170/o);
 var M=[];for(var i=0;i<N;i++){M.push([]);for(var j=0;j<N;j++){var ii=i-pad,jj=j-pad;M[i].push(ii>=0&&ii<n&&jj>=0&&jj<n?I[ii][jj]:0)}}
 var tot=o*o,cur=Math.min(tot-1,Math.floor(seg(p,.04,.92)*tot)),cr=Math.floor(cur/o),cc=cur%o;
 for(i=0;i<N;i++)for(j=0;j<N;j++){var isPad=i<pad||j<pad||i>=N-pad||j>=N-pad;
  s+=R(x0+j*cs,y0+i*cs,cs-2,cs-2,isPad?"#0f172a":heat(M[i][j],sc.lo||0,sc.hi||1,"cyan"),{st:isPad?K.line:null,rx:3});
  if(cs>=20)s+=T(x0+j*cs+cs/2-1,y0+i*cs+cs/2+4,f(M[i][j],0),{s:11,m:1,c:isPad?K.dim:K.txt})}
 var wx=x0+cc*st*cs,wy=y0+cr*st*cs;s+=R(wx-2,wy-2,k*cs+2,k*cs+2,"rgba(253,224,71,.12)",{st:K.yellow,sw:2.5,rx:4});
 var out=[],val=0,parts=[];for(var r=0;r<o;r++){out.push([]);for(var c=0;c<o;c++){var acc=mode==="max"?-1e9:0;
  for(var a=0;a<k;a++)for(var b=0;b<k;b++){var v=M[r*st+a][c*st+b];if(mode==="conv"){acc+=v*sc.k[a][b]}else if(mode==="max"){acc=Math.max(acc,v)}else acc+=v/(k*k)}
  out[r].push(acc)}}
 for(a=0;a<k;a++)for(b=0;b<k;b++){var vv=M[cr*st+a][cc*st+b];if(mode==="conv"&&sc.k[a][b]!==0)parts.push(f(vv,0)+"×"+f(sc.k[a][b],0))}
 val=out[cr][cc];var flat=[].concat.apply([],out),lo=Math.min.apply(null,flat),hi=Math.max.apply(null,flat);
 for(r=0;r<o;r++)for(c=0;c<o;c++){var idx=r*o+c,done=idx<=cur;s+=R(ox+c*ocs,oy+r*ocs,ocs-2,ocs-2,done?heat(out[r][c],lo,hi,"orange"):"#0f172a",{st:idx===cur?K.yellow:K.line,sw:idx===cur?2.5:1,rx:3});
  if(done&&ocs>=22)s+=T(ox+c*ocs+ocs/2-1,oy+r*ocs+ocs/2+4,f(out[r][c],mode==="avg"?1:0),{s:11,m:1})}
 if(sc.k&&mode==="conv"){var kx=ox,ky=oy+o*ocs+24;s+=T(kx,ky-6,Z(34),{s:11,a:"start",c:K.soft});for(a=0;a<k;a++)for(b=0;b<k;b++){s+=R(kx+b*22,ky+a*22,20,20,sc.k[a][b]>0?"rgba(251,146,60,.5)":sc.k[a][b]<0?"rgba(56,189,248,.45)":"#0f172a",{st:K.line,rx:3})+T(kx+b*22+10,ky+a*22+14,f(sc.k[a][b],0),{s:10.5,m:1})}}
 s+=T(x0,y0-18,Z(35)+n+"×"+n+(pad?Z(36)+pad:""),{s:12,a:"start",c:K.soft})+T(ox,oy-18,Z(37)+o+"×"+o+(st>1?Z(38)+st+")":""),{s:12,a:"start",c:K.soft});
 var eq=mode==="conv"?(parts.slice(0,5).join(" + ")+(parts.length>5?" + …":"")+" = "+f(val,0)):mode==="max"?Z(39)+f(val,0):Z(40)+f(val,2);
 s+=T(320,338,eq,{s:13,m:1,c:K.yellow});return s};

/* 15) 겹친 채널을 1×1 필터가 꿰뚫는 장면 (영상의 1×1 합성곱처럼) */
S.layers3d=function(sc,p){var s="",ch=sc.chs,nc=ch.length,n=ch[0].length,ws=sc.ws,cs=14,skx=.55,sky=.5,ox=120,oy0=40,gapz=46;
 function pt(i,j,z){return [ox+j*cs+i*cs*skx,oy0+z+i*cs*sky]}
 function plane(z,M,col,lo,hi,mask){var g="";for(var i=0;i<n;i++)for(var j=0;j<n;j++){var a=pt(i,j,z),b=pt(i,j+1,z),c=pt(i+1,j+1,z),d=pt(i+1,j,z);var v=M?M[i][j]:0;
   g+=E("path",{d:poly([a,b,c,d])+"Z",fill:M&&(!mask||mask(i,j))?heat(v,lo,hi,col):"rgba(15,23,42,.6)",stroke:"rgba(148,163,184,.12)","stroke-width":.6})}
  var A1=pt(0,0,z),B1=pt(0,n,z),C1=pt(n,n,z),D1=pt(n,0,z);g+=E("path",{d:poly([A1,B1,C1,D1])+"Z",fill:"none",stroke:col==="orange"?K.orange:K.cyan,"stroke-width":1.2});return g}
 var tot=n*n,q=ez(seg(p,.1,.92)),cur=Math.min(tot-1,Math.floor(q*tot)),ci=Math.floor(cur/n),cj=cur%n;
 var out=[];for(var i=0;i<n;i++){out.push([]);for(var j=0;j<n;j++){var v=0;for(var c=0;c<nc;c++)v+=ch[c][i][j]*ws[c];out[i].push(v)}}
 var flat=[].concat.apply([],out),lo=Math.min.apply(null,flat),hi=Math.max.apply(null,flat),zOut=nc*gapz+40;
 s+=plane(zOut,out,"orange",lo,hi,function(i,j){return i*n+j<=cur});
 var top=pt(ci+.5,cj+.5,0),bot=pt(ci+.5,cj+.5,zOut);
 for(c=nc-1;c>=0;c--)s+=plane(c*gapz,ch[c],"cyan",0,1);
 s+=L(top[0],top[1]-14,bot[0],bot[1],K.orange,2.4);
 for(c=0;c<nc;c++){var pc=pt(ci+.5,cj+.5,c*gapz);s+=C(pc[0],pc[1],3.5,"#fff")}
 s+=C(bot[0],bot[1],4.5,K.yellow);
 for(c=0;c<nc;c++){var y=60+c*34,v1=ch[c][ci][cj];s+=T(30,pt(0,0,c*gapz)[1]+n*cs*sky/2+4,sc.names?sc.names[c]:"C"+(c+1),{s:12,c:K.cyan,m:1});
  s+=R(430,y-14,46,22,"rgba(56,189,248,.18)",{st:K.cyan,rx:4})+T(453,y+2,f(v1,2),{s:12,m:1})+T(500,y+2,"× "+f(ws[c],2)+" = "+f(v1*ws[c],2),{s:12,a:"start",m:1,c:K.orange})}
 s+=L(430,60+nc*34-14,610,60+nc*34-14,K.line,1)+R(430,60+nc*34-4,60,26,"rgba(253,224,71,.2)",{st:K.yellow,rx:4})+T(460,60+nc*34+14,f(out[ci][cj],2),{s:13,m:1,w:700,c:K.yellow})+T(500,60+nc*34+14,"= Σ cₖwₖ",{s:12,a:"start",c:K.yellow});
 s+=T(30,pt(0,0,zOut)[1]+n*cs*sky/2+4,"OUT",{s:12,c:K.orange,m:1});
 s+=T(530,340,n+"×"+n+"×"+nc+" → "+n+"×"+n+"×1",{s:12,m:1,c:K.soft});return s};

/* 16) 순환 신경망 펼치기 · 시간 역전파 */
S.rnn=function(sc,p){var s="",T0=sc.words.length,x0=70,dx=(W-140)/(T0-1),cy=180,mode=sc.mode||"unroll";
 var fq=mode==="bptt"?seg(p,0,.45):seg(p,.02,.95),bq=mode==="bptt"?seg(p,.5,.98):0,cur=fq*T0;
 for(var t=0;t<T0;t++){var x=x0+t*dx,on=cur>t,glow=Math.floor(cur)===t&&fq<1;
  s+=R(x-34,cy-30,68,60,"#0f172a",{st:on?K.teal:K.line,sw:glow?3:1.8,rx:12})+T(x,cy+5,"h"+(t+1),{s:14,w:700,c:on?K.teal:K.soft,m:1});
  s+=arrow(x,cy+80,x,cy+32,on?K.cyan:K.line,1.6)+R(x-40,cy+82,80,26,"#0f172a",{st:K.line,rx:6})+T(x,cy+100,sc.words[t],{s:12,c:on?K.cyan:K.soft});
  if(sc.outs){s+=arrow(x,cy-32,x,cy-70,on?K.yellow:K.line,1.6);if(on)s+=T(x,cy-78,sc.outs[t],{s:12,c:K.yellow})}
  if(on&&sc.h){var hv=sc.h[t];for(var k=0;k<hv.length;k++)s+=R(x-28+k*(56/hv.length),cy+16,56/hv.length-2,8,heat(hv[k],-1,1,"div"),{rx:2})}
  if(t<T0-1)s+=arrow(x+34,cy,x+dx-36,cy,cur>t+1?K.teal:K.line,cur>t+1?2.4:1.4);
  if(bq>0&&mode==="bptt"){var bt=(T0-1)-bq*(T0-1),g=Math.pow(sc.decay||.5,(T0-1-t));if(bt<=t+.01){s+=arrow(x+dx-36,cy-14,x+34,cy-14,K.red,Math.max(.6,4*g),Math.max(.25,g));
    if(t<T0-1)s+=T(x+dx/2,cy-22,"×"+f(sc.decay||.5,2),{s:11,m:1,c:K.red,o:Math.max(.4,g)});s+=T(x,cy+136,Z(41)+f(g,g<.01?4:3),{s:11.5,m:1,c:K.red,o:Math.max(.45,g)})}}}
 s+=T(320,26,mode==="bptt"?(bq>0?Z(42):Z(43)):Z(44),{s:13,w:700,c:bq>0?K.red:K.teal});return s};

/* 17) 입력 · 출력 개수에 따른 순환 신경망의 쓰임 */
S.rnntypes=function(sc,p){var s="",TY=[[Z(45),Z(46),[1],[1]],[Z(47),Z(48),[1,0,0],[1,1,1]],[Z(49),Z(50),[1,1,1],[0,0,1]],[Z(51),Z(52),[1,1,0,0],[0,0,1,1]],[Z(53),Z(54),[1,1,1],[1,1,1]]];
 var cur=Math.min(TY.length-1,Math.floor(p*TY.length));
 for(var k=0;k<TY.length;k++){var x=14+k*125,y=40,on=k===cur,t=TY[k],n=t[2].length,cw=Math.min(28,100/n);
  s+=R(x,y,116,250,on?"rgba(45,212,191,.08)":"#0f172a",{st:on?K.teal:K.grid,sw:on?2.4:1.2,rx:12})+T(x+58,y+22,t[0],{s:13,w:800,c:on?K.yellow:K.txt});
  for(var i=0;i<n;i++){var cx=x+58+(i-(n-1)/2)*(cw+6);s+=R(cx-cw/2,y+110,cw,cw,on?"rgba(45,212,191,.35)":"#1e293b",{st:K.teal,rx:5});
   if(t[2][i])s+=arrow(cx,y+190,cx,y+110+cw+2,on?K.cyan:K.line,1.6)+R(cx-cw/2,y+192,cw,16,on?"rgba(56,189,248,.5)":"#1e293b",{rx:4});
   if(t[3][i])s+=arrow(cx,y+108,cx,y+70,on?K.yellow:K.line,1.6)+R(cx-cw/2,y+54,cw,16,on?"rgba(253,224,71,.5)":"#1e293b",{rx:4});
   if(i<n-1)s+=L(cx+cw/2,y+110+cw/2,cx+cw/2+6,y+110+cw/2,K.teal,2)}
  s+=T(x+58,y+236,t[1],{s:10.5,c:on?K.txt:K.soft})}
 s+=T(320,326,Z(55),{s:12,c:K.soft});return s};

/* 18) LSTM 셀 — 잊을지, 새로 쓸지, 내보낼지 */
S.lstm=function(sc,p){var s="",x0=110,y0=60,w=420,h=230,v=sc.v,ph=Math.floor(p*4.2);
 s+=R(x0,y0,w,h,"#0f172a",{st:K.line,sw:2,rx:22});
 s+=arrow(30,y0+40,x0+w+70,y0+40,K.yellow,3)+T(40,y0+30,"cₜ₋₁ = "+f(v.c0,2),{s:12,a:"start",m:1,c:K.yellow})+T(W-30,y0+30,"cₜ = "+(ph>=2?f(v.c1,2):"?"),{s:12,a:"end",m:1,c:K.yellow});
 s+=arrow(30,y0+h-30,x0+50,y0+h-30,K.cyan,2)+T(40,y0+h-12,"hₜ₋₁, xₜ",{s:12,a:"start",c:K.cyan});
 var G=[["f",.18,Z(56),v.f,0],["i",.42,Z(57),v.i,1],["g",.56,Z(58),v.g,1],["o",.8,Z(59),v.o,3]];
 for(var k=0;k<G.length;k++){var gx=x0+w*G[k][1],on=ph>=G[k][4],gy=y0+h-70;var isT=G[k][0]==="g";
  s+=L(gx,y0+h-30,gx,gy+18,on?K.cyan:K.line,1.4)+R(gx-30,gy-18,60,36,on?(isT?"rgba(167,139,250,.25)":"rgba(45,212,191,.25)"):"#111827",{st:on?(isT?K.violet:K.teal):K.line,sw:2,rx:8});
  s+=T(gx,gy-1,(isT?"tanh":"σ")+" "+G[k][0],{s:12,w:700,m:1,c:on?"#fff":K.soft})+T(gx,gy+13,on?f(G[k][3],2):"",{s:11,m:1,c:K.yellow})+T(gx,gy+36,G[k][2],{s:10.5,c:K.soft});
  if(G[k][0]==="f")s+=L(gx,gy-18,gx,y0+52,on?K.teal:K.line,1.6)+C(gx,y0+40,12,"#0f172a",{st:K.orange,sw:2})+T(gx,y0+45,"×",{s:14,c:K.orange});
  if(G[k][0]==="g")s+=L(gx,gy-18,gx,y0+52,on?K.violet:K.line,1.6)+C(gx,y0+40,12,"#0f172a",{st:K.orange,sw:2})+T(gx,y0+45,"+",{s:14,c:K.orange})}
 var ox=x0+w*.8;s+=L(ox,y0+40,ox+50,y0+40,K.yellow,0)+R(ox+40,y0+90,56,28,"#111827",{st:ph>=3?K.violet:K.line,rx:6})+T(ox+68,y0+108,"tanh",{s:11,c:K.soft});
 s+=arrow(ox+30,y0+h-70,ox+30,y0+h+20,ph>=3?K.cyan:K.line,1.6)+T(ox+30,y0+h+36,ph>=3?"hₜ = "+f(v.h1,3):"hₜ",{s:12,m:1,c:K.cyan});
 var eq=ph<1?Z(60):ph<2?Z(61):ph<3?"cₜ = f·cₜ₋₁ + i·g = "+f(v.f,2)+"×"+f(v.c0,2)+" + "+f(v.i,2)+"×"+f(v.g,2)+" = "+f(v.c1,3):"hₜ = o · tanh(cₜ) = "+f(v.o,2)+" × tanh("+f(v.c1,2)+") = "+f(v.h1,3);
 s+=T(320,26,eq,{s:13,m:1,c:K.yellow});return s};

/* 19) 오토인코더(나비넥타이) */
function img8(x,y,cs,v,o){var s="";for(var i=0;i<8;i++)for(var j=0;j<8;j++)s+=R(x+j*cs,y+i*cs,cs-1,cs-1,heat(v[i*8+j],0,1,"teal"),{rx:1,o:o});return s}
S.ae=function(sc,p){var s="",cs=13,lx=24,rx=W-24-8*cs,cy=180,top=cy-52;
 var q1=seg(p,.05,.4),q2=seg(p,.4,.55),q3=seg(p,.55,.92);
 s+=T(lx+4*cs,top-14,Z(62),{s:11,c:K.soft});s+=img8(lx,top,cs,sc.orig);
 var Ls=[64,32,16,sc.code];var bx=lx+8*cs+30;
 for(var i=0;i<4;i++){var h1=Ls[i]*2.2+8,x=bx+i*38;s+=R(x,cy-h1/2,16,h1,i===3?"rgba(253,224,71,.85)":heat(1,0,1,"teal"),{rx:4,o:i===3?(q2>0?1:.3):seg(q1,i/4,(i+1)/4)*.7+.15})}
 for(i=0;i<3;i++){var h2=Ls[2-i]*2.2+8,x2=bx+4*38+i*38+8;s+=R(x2,cy-h2/2,16,h2,heat(1,0,1,"orange"),{rx:4,o:seg(q3,i/3,(i+1)/3)*.7+.15})}
 s+=E("path",{d:poly([[bx,cy-75],[bx+3*38+16,cy-12],[bx+3*38+16,cy+12],[bx,cy+75]])+"Z",fill:"rgba(45,212,191,.06)"})+E("path",{d:poly([[bx+3*38+16,cy-12],[bx+6*38+24,cy-75],[bx+6*38+24,cy+75],[bx+3*38+16,cy+12]])+"Z",fill:"rgba(251,146,60,.06)"});
 s+=T(bx+60,cy+100,Z(63),{s:12,c:K.teal})+T(bx+3*38+8,cy-80,Z(64)+sc.code+Z(65),{s:12,w:700,c:K.yellow,o:.4+.6*q2})+T(bx+5*38,cy+100,Z(66),{s:12,c:K.orange});
 if(q2>0&&sc.z)s+=T(bx+3*38+8,cy+130,"z = ("+sc.z.map(function(v){return f(v,1)}).join(", ")+")",{s:12,m:1,c:K.yellow,o:q2});
 s+=T(rx+4*cs,top-14,Z(67),{s:11,c:K.soft});s+=img8(rx,top,cs,q3>0?sc.rec:sc.rec.map(function(){return 0}),.25+.75*q3);
 if(q3>.95&&sc.mse!=null)s+=T(rx+4*cs,top+8*cs+22,Z(68)+f(sc.mse,4),{s:12,m:1,c:K.yellow});
 return s};

/* 20) GAN — 위조범과 감별사 */
S.gan=function(sc,p){var s="",rr=rng(5),rd=sc.rounds||4,cp=p*rd,ri=Math.min(rd-1,Math.floor(cp)),mu=lerp(-2.4,0,ez(Math.min(1,(ri+(cp-ri))/rd))),sdf=lerp(.45,1,Math.min(1,cp/rd));
 s+=R(30,40,110,70,"#0f172a",{st:K.violet,sw:2,rx:10})+T(85,70,Z(69),{s:13,c:K.violet})+T(85,90,Z(70),{s:10.5,c:K.soft});
 s+=arrow(140,75,190,75,K.violet,2)+R(190,45,90,60,"rgba(251,146,60,.15)",{st:K.orange,sw:2.5,rx:12})+T(235,72,"G",{s:22,w:800,c:K.orange})+T(235,92,Z(71),{s:11,c:K.soft});
 s+=R(30,140,110,70,"#0f172a",{st:K.teal,sw:2,rx:10})+T(85,170,Z(72),{s:12,c:K.teal})+T(85,190,Z(73),{s:10.5,c:K.soft});
 s+=arrow(280,75,370,115,K.orange,2)+arrow(140,175,370,140,K.teal,2);
 s+=R(370,95,90,60,"rgba(45,212,191,.15)",{st:K.teal,sw:2.5,rx:12})+T(415,122,"D",{s:22,w:800,c:K.teal})+T(415,142,Z(74),{s:11,c:K.soft});
 var dfake=lerp(.08,.5,Math.min(1,cp/rd)),wob=.04*Math.sin(cp*9)*(1-Math.min(1,cp/rd));
 s+=arrow(460,125,500,125,K.yellow,2)+T(560,110,Z(75),{s:11,c:K.soft})+R(510,118,100,14,"#1e293b",{rx:7})+R(510,118,100*cl(dfake+wob,0,1),14,K.yellow,{rx:7})+T(560,150,f(cl(dfake+wob,0,1),2),{s:15,w:800,m:1,c:K.yellow});
 /* 분포 */
 var x0=40,y0=230,w=560,h=95,X=function(v){return x0+w*(v+4)/8};s+=L(x0,y0+h,x0+w,y0+h,K.line,1.2);
 var pr=[],pf=[];for(var k=0;k<=80;k++){var xx=-4+8*k/80;pr.push([X(xx),y0+h-h*.9*Math.exp(-xx*xx/2)]);pf.push([X(xx),y0+h-h*.9*Math.exp(-(xx-mu)*(xx-mu)/(2*sdf*sdf))])}
 s+=P(poly(pr),K.teal,2.4)+P(poly(pf),K.orange,2.4);s+=T(x0+4,y0+12,Z(76)+(ri+1)+Z(77),{s:11.5,a:"start",c:K.soft});
 s+=T(320,24,ri<rd-1?Z(78):Z(79),{s:13,w:700,c:K.yellow});return s};

/* 21) 어텐션 — 토큰 사이의 호(arc)와 가중치 지도 */
S.attn=function(sc,p){var s="",tk=sc.toks,n=tk.length,M=sc.W,nq=sc.q?sc.q.length:n,qx=sc.q||tk,cur=Math.min(nq-1,Math.floor(seg(p,.02,.96)*nq)),x0=40,w=sc.map?360:560,dx=w/(n-1||1),by=250;
 var two=!!sc.q;
 for(var j=0;j<n;j++){var x=x0+j*dx;s+=R(x-30,by,60,28,"#0f172a",{st:K.cyan,rx:7})+T(x,by+19,tk[j],{s:Math.min(13,90/Math.max(2,tk[j].length)),c:K.cyan,w:700})}
 if(two){for(var i=0;i<nq;i++){var xq=x0+i*(w/(nq-1||1));s+=R(xq-30,54,60,28,i===cur?"rgba(253,224,71,.25)":"#0f172a",{st:i===cur?K.yellow:K.line,rx:7})+T(xq,73,qx[i],{s:Math.min(13,90/Math.max(2,qx[i].length)),c:i===cur?K.yellow:K.soft,w:700})}}
 var row=M[cur],xqc=two?x0+cur*(w/(nq-1||1)):x0+cur*dx;
 for(j=0;j<n;j++){var v=row[j];if(v==null)continue;var xj=x0+j*dx,op=.15+.85*v,sw=1+10*v;
  if(two)s+=P("M"+r1(xqc)+" 84 C"+r1(xqc)+" 170 "+r1(xj)+" 160 "+r1(xj)+" "+(by-2),K.yellow,sw,op);
  else if(j!==cur){var hgt=Math.min(150,30+Math.abs(j-cur)*dx*.45);s+=P("M"+r1(xqc)+" "+by+" C"+r1(xqc)+" "+(by-hgt)+" "+r1(xj)+" "+(by-hgt)+" "+r1(xj)+" "+by,K.yellow,sw,op)}
  else s+=C(xj,by-14,4+8*v,"rgba(253,224,71,"+r2(op)+")");
  s+=T(xj,by+46,f(v,2),{s:11.5,m:1,c:v>.3?K.yellow:K.soft})}
 if(!two){s+=R(xqc-32,by-2,64,32,"none",{st:K.yellow,sw:2.5,rx:8})}
 if(sc.map){var mx=440,my=60,cs=Math.min(26,170/Math.max(n,nq));s+=T(mx,my-10,sc.mapt||Z(80),{s:11.5,a:"start",c:K.soft});
  s+=grid(mx,my,cs,M.map(function(r,i){return r.map(function(v){return v==null?0:v})}),0,1,"yellow",{mask:function(i,j){return i<=cur&&M[i][j]!=null},num:cs>=22?function(v){return f(v,1)}:null});
  s+=R(mx-1,my+cur*cs-1,n*cs+1,cs+1,"none",{st:K.yellow,sw:2,rx:2})}
 if(sc.note)s+=T(320,24,sc.note,{s:13,w:700,c:K.yellow});return s};

/* 22) 위치 표시(사인·코사인) */
S.posenc=function(sc,p){var s="",PE=sc.PE,nP=PE.length,D=PE[0].length,cs=Math.min(22,300/D),x0=40,y0=40,upto=Math.round(ez(seg(p,.02,.7))*nP);
 s+=T(x0,y0-12,Z(81),{s:11.5,a:"start",c:K.soft});
 s+=grid(x0,y0,cs,PE,-1,1,"div",{mask:function(i){return i<upto}});
 for(var i=0;i<nP;i+=3)s+=T(x0-8,y0+i*cs+cs/2+4,String(i),{s:10,a:"end",c:K.dim});
 var gx=x0+D*cs+30,gw=W-gx-20,gy=50,gh=250,dims=[0,2,6];
 for(var k=0;k<dims.length;k++){var d=dims[k],pts=[];for(var t=0;t<=100;t++){var pos=t/100*(nP-1),v=Math.sin(pos/Math.pow(10000,d/D));pts.push([gx+gw*t/100,gy+40+k*85-30*v])}
  s+=P(poly(pts),PAL[k],2)+T(gx,gy+12+k*85,Z(82)+d+" (sin)",{s:11,a:"start",c:PAL[k]})}
 var mp=Math.max(0,upto-1);s+=L(gx+gw*mp/(nP-1),gy,gx+gw*mp/(nP-1),gy+gh,K.yellow,1.4,.8,"4 3")+T(gx+gw*mp/(nP-1),gy+gh+16,Z(83)+mp,{s:11,c:K.yellow});
 s+=T(320,340,Z(84),{s:12,c:K.soft,o:seg(p,.7,.85)});return s};

/* 23) 행렬 계산 단계(카드가 차례로 나타남) */
function mat(x,y,M,cs,col,lab,o){var s=T(x,y-8,lab,{s:12,a:"start",w:700,c:col,o:o});for(var i=0;i<M.length;i++)for(var j=0;j<M[i].length;j++){s+=R(x+j*cs*1.9,y+i*cs,cs*1.9-3,cs-3,"rgba(15,23,42,.9)",{st:col,rx:4,o:o})+T(x+j*cs*1.9+cs*.93,y+i*cs+cs*.62,f(M[i][j],2),{s:11,m:1,o:o})}return s}
S.mats=function(sc,p){var s="",st=sc.steps,n=st.length;
 for(var k=0;k<n;k++){var q=ez(seg(p,k/n*.85,k/n*.85+.18)),c=st[k];if(q<=0)continue;s+=mat(c[1],c[2],c[3],c[5]||22,K[c[4]]||K.teal,c[0],q);
  if(c[6])s+=arrow(c[6][0],c[6][1],c[6][2],c[6][3],K.soft,1.6,q)}
 var cur=Math.min(n-1,Math.floor(seg(p,0,.999)*n/0.85*.999));if(sc.caps)s+=T(320,340,sc.caps[Math.min(n-1,Math.floor(p*n))]||"",{s:12.5,c:K.yellow});return s};

/* 24) 다음 글자 예상 — 확률 막대와 온도 */
S.tokens=function(sc,p){var s="",st=sc.steps,n=st.length,tau=sc.temps?sc.temps[Math.min(sc.temps.length-1,Math.floor(p*sc.temps.length))]:1;
 var cp=sc.temps?((p*sc.temps.length)%1):p,k=Math.min(n-1,Math.floor(cp*n)),text=sc.prompt;for(var i=0;i<k;i++)text+=st[i][0];
 s+=R(30,40,580,54,"#0f172a",{st:K.line,rx:10})+T(46,74,text+"▍",{s:16,a:"start",m:1,c:"#fff"});
 var cand=st[k][1],ws=cand.map(function(c){return Math.pow(c[1],1/tau)}),zs=ws.reduce(function(a,b){return a+b},0)+(st[k][2]||[]).reduce(function(a,v){return a+Math.pow(v,1/tau)},0);
 for(var j=0;j<cand.length;j++){var pr=ws[j]/zs,y=128+j*36,on=cand[j][0]===st[k][0];
  s+=R(120,y,440,26,"#1e293b",{rx:6})+R(120,y,440*pr,26,on?K.yellow:K.teal,{rx:6,o:on?.95:.6})+T(104,y+18,"'"+(cand[j][0]===" "?"␣":cand[j][0]==="\n"?"↵":cand[j][0])+"'",{s:14,a:"end",m:1,c:on?K.yellow:K.txt})+T(570,y+18,f(pr,3),{s:12,a:"start",m:1,c:on?K.yellow:K.soft})}
 s+=T(320,24,sc.temps?Z(85)+tau+" — pᵢ ∝ pᵢ^(1/τ)":Z(86),{s:13,w:700,c:K.orange});return s};

/* 25) 두 줄 짝 맞추기(생물 뉴런 ↔ 인공 뉴런 등) */
S.pair=function(sc,p){var s="",A0=sc.top,B0=sc.bot,n=A0.length,dx=560/n,x0=40;
 s+=T(30,40,sc.tt,{s:13,a:"start",w:800,c:K.teal})+T(30,226,sc.bt,{s:13,a:"start",w:800,c:K.orange});
 for(var i=0;i<n;i++){var q=ez(seg(p,i/n*.8,i/n*.8+.22)),x=x0+i*dx;
  s+=R(x+4,56,dx-18,62,"#0f172a",{st:K.teal,sw:2,rx:12,o:.3+.7*q})+T(x+dx/2-5,84,A0[i][0],{s:14,w:700,o:.3+.7*q})+T(x+dx/2-5,104,A0[i][1],{s:10.5,c:K.soft,o:q});
  s+=R(x+4,242,dx-18,62,"#0f172a",{st:K.orange,sw:2,rx:12,o:.3+.7*q})+T(x+dx/2-5,270,B0[i][0],{s:14,w:700,m:1,o:.3+.7*q})+T(x+dx/2-5,290,B0[i][1],{s:10.5,c:K.soft,o:q});
  if(q>0)s+=L(x+dx/2-5,122,x+dx/2-5,238,K.yellow,2,q,"5 4")+C(x+dx/2-5,lerp(122,238,(p*3+i*.2)%1),3.5,K.yellow,{o:q});
  if(i<n-1)s+=arrow(x+dx-14,87,x+dx+4,87,K.teal,1.6,q)+arrow(x+dx-14,273,x+dx+4,273,K.orange,1.6,q)}
 return s};

/* 26) 실제 경로(좌표 목록)를 평면에 그리기 */
S.paths=function(sc,p){var s="",x0=50,y0=30,w=sc.w||400,h=280,se=sc.series,xr=sc.xr,yr=sc.yr;
 var X=function(v){return x0+w*(v-xr[0])/(xr[1]-xr[0])},Y=function(v){return y0+h-h*(v-yr[0])/(yr[1]-yr[0])};
 s+=E("clipPath",{id:"pthc"},R(x0,y0,w,h,"#000"));var g="";if(sc.bowl){for(var lv=1;lv<=8;lv++)g+=E("ellipse",{cx:r1(X(sc.bowl[0])),cy:r1(Y(sc.bowl[1])),rx:r1(lv*w/16),ry:r1(lv*h/16*(sc.bowl[2]||.5)),fill:"none",stroke:K.grid})}
 var q=ez(seg(p,.03,.9));
 se.forEach(function(sr,k){var col=K[sr[1]]||sr[1],pts=sr[2],m=Math.max(1,Math.round(pts.length*q));var pp=pts.slice(0,m).map(function(a){return [X(a[0]),Y(a[1])]});g+=P(poly(pp),col,2,.9)+C(pp[pp.length-1][0],pp[pp.length-1][1],5,col);
  s+=R(x0+w+24,y0+10+k*46,14,14,col,{rx:3})+T(x0+w+46,y0+22+k*46,sr[0],{s:12.5,a:"start",w:700})+(sr[3]?T(x0+w+46,y0+38+k*46,sr[3],{s:11,a:"start",c:K.soft}):"")});
 s+=R(x0,y0,w,h,"none",{st:K.grid,rx:6})+E("g",{"clip-path":"url(#pthc)"},g);if(sc.goal)s+=C(X(sc.goal[0]),Y(sc.goal[1]),6,"none",{st:K.green,sw:2});
 s+=T(x0+w/2,y0+h+20,sc.xl||"",{s:11,c:K.soft})+T(x0+4,y0-8,sc.yl||"",{s:11,a:"start",c:K.soft});return s};

/* 27) 점과 맞춘 곡선 */
S.xy=function(sc,p){var s="",x0=60,y0=30,w=sc.w||520,h=260,pts=sc.pts,xr=sc.xr,yr=sc.yr;
 var X=function(v){return x0+w*(v-xr[0])/(xr[1]-xr[0])},Y=function(v){return y0+h-h*(v-yr[0])/(yr[1]-yr[0])};
 s+=axes(x0,y0,w,h,{xl:sc.xl,yl:sc.yl});var q=seg(p,0,.4),m=Math.round(pts.length*q);
 for(var i=0;i<m;i++)s+=C(X(pts[i][0]),Y(pts[i][1]),3.2,"rgba(56,189,248,.75)");
 (sc.fits||[]).forEach(function(ft,k){var qq=ez(seg(p,.4+k*.2,.65+k*.2)),fp=ft[2],mm=Math.max(2,Math.round(fp.length*qq));if(qq<=0)return;
  s+=P(poly(fp.slice(0,mm).filter(function(a){return a[1]>=yr[0]&&a[1]<=yr[1]}).map(function(a){return [X(a[0]),Y(a[1])]})),K[ft[1]]||ft[1],2.6)+R(x0+14,y0+12+k*22,14,4,K[ft[1]]||ft[1],{rx:2})+T(x0+34,y0+17+k*22,ft[0],{s:12,a:"start",c:K.txt})});
 return s};

/* 28) 두 분포와 문턱 */
S.hist=function(sc,p){var s="",x0=50,y0=40,w=540,h=230,bins=sc.bins||30,lo=sc.lo||0,hi=sc.hi,A1=sc.a,B1=sc.b;
 function hcount(arr){var c=[];for(var i=0;i<bins;i++)c.push(0);arr.forEach(function(v){c[Math.max(0,Math.min(bins-1,Math.floor((v-lo)/(hi-lo)*bins)))]++});return c}
 var ca=hcount(A1),cb=hcount(B1),mx=Math.max.apply(null,ca.concat(cb)),bw=w/bins,q=ez(seg(p,.03,.6));
 for(var i=0;i<bins;i++){var ha=h*ca[i]/mx*q,hb=h*cb[i]/mx*q;s+=R(x0+i*bw,y0+h-ha,bw-1,ha,"rgba(45,212,191,.55)",{rx:1})+R(x0+i*bw,y0+h-hb,bw-1,hb,"rgba(251,146,60,.5)",{rx:1})}
 s+=L(x0,y0+h,x0+w,y0+h,K.line,1.2);for(var t=0;t<=4;t++){var v=lo+(hi-lo)*t/4;s+=T(x0+w*t/4,y0+h+16,f(v,sc.dec==null?3:sc.dec)+(t===4?"+":""),{s:10.5,c:K.dim})}
 s+=R(x0+8,y0+4,12,12,"rgba(45,212,191,.8)",{rx:2})+T(x0+26,y0+14,sc.an,{s:12,a:"start"})+R(x0+8,y0+24,12,12,"rgba(251,146,60,.8)",{rx:2})+T(x0+26,y0+34,sc.bn,{s:12,a:"start"});
 (sc.th||[]).forEach(function(th,k){var qq=seg(p,.6+k*.12,.75+k*.12);if(qq<=0)return;var x=x0+w*(th[0]-lo)/(hi-lo),col=K[th[2]]||th[2]||K.yellow;
  s+=L(x,y0,x,y0+h,col,2.2,qq,"6 4")+T(x+(k%2?-6:6),y0+56+k*18,th[1],{s:12,a:k%2?"end":"start",c:col,w:700,o:qq})});
 s+=T(x0+w/2,y0+h+36,sc.xl||"",{s:11,c:K.soft});return s};

/* 29) 3×3 두 번 = 5×5 (받아들이는 넓이) */
S.rf=function(sc,p){var s="",cs=30,x0=40,y0=60,n=7;var q1=seg(p,.1,.4),q2=seg(p,.45,.75),q3=seg(p,.78,.95);
 s+=T(x0,y0-16,Z(87),{s:12,a:"start",c:K.soft})+T(310,y0-16,Z(88),{s:12,a:"start",c:K.soft})+T(490,y0-16,Z(89),{s:12,a:"start",c:K.soft});
 for(var i=0;i<n;i++)for(var j=0;j<n;j++){var in5=i>=1&&i<=5&&j>=1&&j<=5;s+=R(x0+j*cs,y0+i*cs,cs-2,cs-2,in5&&q2>0?"rgba(253,224,71,"+r2(.15+.5*q2)+")":"#1e293b",{rx:3})}
 for(i=0;i<5;i++)for(j=0;j<5;j++){var in3=i>=1&&i<=3&&j>=1&&j<=3;s+=R(310+j*28,y0+20+i*28,26,26,in3&&q1>0?"rgba(56,189,248,"+r2(.2+.6*q1)+")":"#1e293b",{rx:3})}
 for(i=0;i<3;i++)for(j=0;j<3;j++)s+=R(490+j*28,y0+48+i*28,26,26,i===1&&j===1?K.orange:"#1e293b",{rx:3});
 if(q1>0)s+=arrow(487,y0+48+42,310+4*28+2,y0+20+2*28+13,K.cyan,1.8,q1);if(q2>0)s+=arrow(308,y0+20+70,x0+6*cs+4,y0+3.5*cs,K.yellow,1.8,q2);
 s+=T(320,300,Z(90),{s:13,c:K.yellow,o:q2});
 s+=T(320,328,Z(91),{s:12.5,m:1,c:K.txt,o:q3});return s};

/* 30) 분포 바로잡기(배치 정규화) */
S.dist=function(sc,p){var s="",x0=40,y0=50,w=560,h=200,X=function(v){return x0+w*(v+6)/14};
 var st=[[3,2.6,Z(92)],[-2.5,.6,Z(93)],[4,1.4,Z(94)]],q=seg(p,0,.45),q2=ez(seg(p,.5,.85));
 s+=L(x0,y0+h,x0+w,y0+h,K.line,1.2)+L(X(0),y0,X(0),y0+h,K.grid,1,1,"4 3")+T(X(0),y0+h+16,"0",{s:11,c:K.dim});
 for(var k=0;k<3;k++){var mu=lerp(st[k][0],0,q2),sd=lerp(st[k][1],1,q2),qq=seg(q,k/3,(k+1)/3),pts=[];if(qq<=0)continue;
  for(var t=0;t<=90;t++){var v=-6+14*t/90;pts.push([X(v),y0+h-h*.9*Math.exp(-(v-mu)*(v-mu)/(2*sd*sd))*Math.min(1,.6/sd+.2)])}
  s+=P(poly(pts),PAL[k],2.4,qq)+T(X(mu),y0+h-h*.9*Math.min(1,.6/sd+.2)-8,st[k][2],{s:11,c:PAL[k],o:qq})}
 s+=T(320,26,q2>0?Z(95):Z(96),{s:13,w:700,c:q2>0?K.yellow:K.soft,m:q2>0?1:0});return s};

/* 31) 시험 등 '보고한 숫자 대 실제' 비교는 bars로 충분 */

/* ===== 하루봇 3 · 판단 편 장면 ===== */
/* 겹친 원: 인공지능 ⊃ 머신러닝 ⊃ 딥러닝 */
S.nest=function(sc,p){var s="",R=sc.rings,n=R.length,cx=250,cy=190;
 for(var i=0;i<n;i++){var q=ez(seg(p,i*.22,i*.22+.3)),rr=165-i*48,col=PAL[i];if(q<=0)continue;
  s+=E("ellipse",{cx:cx+i*22,cy:cy+i*8,rx:r1(rr*1.25*q),ry:r1(rr*.95*q),fill:"rgba(15,23,42,.6)",stroke:col,"stroke-width":2.4,opacity:r2(.3+.7*q)});
  s+=T(cx+i*22,cy-rr*.95*q+24+i*4,R[i][0],{s:14,w:800,c:col,o:q})}
 for(i=0;i<n;i++){var q2=seg(p,.55+i*.1,.7+i*.1);s+=R0(470,70+i*84,160,70,"#0f172a",{st:PAL[i],sw:1.6,rx:8,o:.3+.7*q2})+T(550,94+i*84,R[i][0],{s:13,w:700,c:PAL[i],o:q2})+T(550,116+i*84,R[i][1],{s:10.5,c:K.soft,o:q2})}
 return s};
function R0(x,y,w,h,f,o){return R(x,y,w,h,f,o)}
/* 방향 w로 사영: 직선이 돌고, 점들이 그 위의 숫자 하나가 된다 */
S.proj=function(sc,p){var s="",pts=sc.pts,x0=40,y0=30,w=300,h=300,lim=sc.lim||2.6,sep=sc.sep,step=sc.step||3;
 var X=function(v){return x0+w/2+v*w/(2*lim)},Y=function(v){return y0+h/2-v*h/(2*lim)};
 var k=Math.min(sep.length-1,Math.floor(ez(seg(p,.05,.85))*(sep.length-1))),deg=k*step,th=deg*Math.PI/180,ux=Math.cos(th),uy=Math.sin(th);
 s+=axes(x0,y0,w,h,{xl:sc.xl,yl:sc.yl});var g0=L(X(-lim*1.5*ux),Y(-lim*1.5*uy),X(lim*1.5*ux),Y(lim*1.5*uy),K.yellow,2.4);
 var A1=[],B1=[];pts.forEach(function(q){var v=q[0]*ux+q[1]*uy;(q[2]?A1:B1).push(v);var px=v*ux,py=v*uy;
  g0+=L(X(q[0]),Y(q[1]),X(px),Y(py),K.grid,.8)+C(X(q[0]),Y(q[1]),3.4,q[2]?K.orange:"rgba(56,189,248,.8)")});
 s+=E("clipPath",{id:"prjc"},R(x0,y0,w,h,"#000"))+E("g",{"clip-path":"url(#prjc)"},g0);
 var hx=380,hw=240,hy=230,bins=24,ca=[],cb=[],i;for(i=0;i<bins;i++){ca.push(0);cb.push(0)}
 function put(arr,c){arr.forEach(function(v){c[cl(Math.floor((v+lim)/(2*lim)*bins),0,bins-1)]++})}put(A1,ca);put(B1,cb);var mx=Math.max.apply(null,ca.concat(cb))||1;
 for(i=0;i<bins;i++){s+=R(hx+i*hw/bins,hy-90*ca[i]/mx,hw/bins-1,90*ca[i]/mx,"rgba(251,146,60,.6)",{rx:1})+R(hx+i*hw/bins,hy-90*cb[i]/mx,hw/bins-1,90*cb[i]/mx,"rgba(56,189,248,.5)",{rx:1})}
 s+=L(hx,hy,hx+hw,hy,K.line,1.2)+T(hx+hw/2,hy+18,Z(97),{s:11,c:K.soft});
 s+=T(hx,50,Z(98),{s:12,a:"start",c:K.soft})+T(hx,76,deg+"°",{s:22,a:"start",w:800,m:1,c:K.yellow})+T(hx+110,50,Z(99),{s:12,a:"start",c:K.soft})+T(hx+110,76,f(sep[k],2),{s:22,a:"start",w:800,m:1,c:sep[k]>=Math.max.apply(null,sep)*.97?K.green:K.txt});
 s+=T(hx,104,sc.cls[1],{s:12,a:"start",c:K.orange,w:700})+T(hx+110,104,sc.cls[0],{s:12,a:"start",c:K.cyan,w:700});
 return s};
/* 표본 평균의 흔들림: 표본 크기별 점 띠 */
S.means=function(sc,p){var s="",G=sc.groups,ks=Object.keys(G),x0=100,w=420,lo=sc.lo,hi=sc.hi,X=function(v){return x0+w*(v-lo)/(hi-lo)};
 s+=L(X(sc.pop),40,X(sc.pop),330,K.yellow,1.8,.9,"5 4")+T(X(sc.pop),32,Z(100)+f(sc.pop,2),{s:12,c:K.yellow,w:700});
 ks.forEach(function(k,j){var arr=G[k],y=90+j*90,q=seg(p,j*.25,j*.25+.35),m=Math.round(arr.length*q),sd=0,mu=0;
  s+=T(x0-12,y+4,"n = "+k,{s:13,a:"end",w:700,m:1})+L(x0,y+22,x0+w,y+22,K.grid,1);
  for(var i=0;i<m;i++){var r=rng(i*7+j)();s+=C(X(arr[i]),y-16+32*r,2.6,PAL[j],{o:.75})}
  if(m>1){for(i=0;i<m;i++)mu+=arr[i];mu/=m;for(i=0;i<m;i++)sd+=(arr[i]-mu)*(arr[i]-mu);sd=Math.sqrt(sd/(m-1));
   s+=T(x0+w+8,y+4,Z(101)+f(sd,2),{s:11.5,a:"start",m:1,c:K.soft})}});
 for(var t=0;t<=4;t++){var v=lo+(hi-lo)*t/4;s+=T(X(v),350,f(v,0)+(sc.unit||""),{s:10.5,c:K.dim})}
 return s};
/* K겹 교차검증: 묶음이 돌아가며 검증을 맡는다 */
S.kfold=function(sc,p){var s="",Kf=sc.scores.length,x0=120,w=440,bw=w/Kf,y0=50,rh=42,cur=Math.min(Kf,Math.floor(seg(p,.02,.9)*(Kf+1)));
 for(var r=0;r<Kf;r++){var y=y0+r*(rh+10),on=r<cur;
  s+=T(x0-12,y+rh/2+5,(r+1)+Z(102),{s:12,a:"end",c:on?K.txt:K.dim});
  for(var c=0;c<Kf;c++){var val=c===r;s+=R(x0+c*bw+2,y,bw-4,rh,on?(val?K.orange:"rgba(45,212,191,.35)"):"#0f172a",{st:val?K.orange:K.line,sw:1.2,rx:6,o:on?1:.5})+(on?T(x0+c*bw+bw/2,y+rh/2+5,val?Z(103):Z(104),{s:12,c:val?"#111":K.txt,w:700}):"")}
  if(on)s+=T(x0+w+12,y+rh/2+5,f(sc.scores[r],3),{s:14,a:"start",m:1,w:800,c:K.yellow})}
 if(cur>=Kf){var mu=0,sd=0;sc.scores.forEach(function(v){mu+=v});mu/=Kf;sc.scores.forEach(function(v){sd+=(v-mu)*(v-mu)});sd=Math.sqrt(sd/Kf);
  s+=T(320,y0+Kf*(rh+10)+22,Z(105)+f(mu,3)+" ± "+f(sd,3)+(sc.unit||""),{s:15,w:800,m:1,c:K.green})}
 return s};
/* 2차원 판단 지도: 점(종 색) + 판정 영역(여러 장면을 넘김) */
S.map=function(sc,p){var s="",pts=sc.pts,fr=sc.frames,x0=40,y0=26,w=sc.w||380,h=300,xr=sc.xr,yr=sc.yr,cols=sc.cols||PAL;
 var X=function(v){return x0+w*(v-xr[0])/(xr[1]-xr[0])},Y=function(v){return y0+h-h*(v-yr[0])/(yr[1]-yr[0])};
 var k=fr&&fr.length?Math.min(fr.length-1,Math.floor(seg(p,.05,.95)*fr.length)):-1,F=k>=0?fr[k]:null;
 if(F&&F.g){var g=F.g,n=g.length,m=g[0].length,cw=w/m,ch=h/n;for(var i=0;i<n;i++)for(var j=0;j<m;j++){var c=g[i].charCodeAt?g[i].charCodeAt(j)-48:g[i][j];if(c>=0)s+=R(x0+j*cw,y0+(n-1-i)*ch,cw+.4,ch+.4,cols[c%cols.length],{rx:0,o:.2})}}
 s+=axes(x0,y0,w,h,{xl:sc.xl,yl:sc.yl});
 var qp=seg(p,0,.15);pts.forEach(function(q,i){if(i/pts.length>qp*1.2)return;var bad=F&&F.bad&&F.bad.indexOf(i)>=0;s+=C(X(q[0]),Y(q[1]),F&&F.ws?Math.min(10,2.2+2.4*Math.sqrt(F.ws[i])):(q[3]?6:3.6),cols[q[2]%cols.length],{st:bad?K.red:(q[3]?"#fff":null),sw:bad||q[3]?2:null,o:.9});if(q[4])s+=T(X(q[0])+7,Y(q[1])-6,q[4],{s:11,a:"start",c:cols[q[2]%cols.length]})});
 if(F&&F.lines)F.lines.forEach(function(ln){s+=L(X(ln[0]),Y(ln[1]),X(ln[2]),Y(ln[3]),K[ln[4]]||ln[4]||K.yellow,ln[5]||2.2,1,ln[6]||null)});
 if(F&&F.rings)F.rings.forEach(function(rg){s+=C(X(rg[0]),Y(rg[1]),rg[2]*w/(xr[1]-xr[0]),"none",{st:K[rg[3]]||K.yellow,sw:1.6})});
 var ex=x0+w+24;if(sc.leg)sc.leg.forEach(function(lg,i){s+=C(ex+6,40+i*20,5,cols[i%cols.length])+T(ex+18,44+i*20,lg,{s:11.5,a:"start"})});
 if(F){var ly=60+(sc.leg?sc.leg.length*20:0);s+=T(ex,ly,F.t||"",{s:13,a:"start",w:800,c:K.yellow});(F.kv||[]).forEach(function(kv,i){s+=T(ex,ly+26+i*40,kv[0],{s:11.5,a:"start",c:K.soft})+T(ex,ly+46+i*40,kv[1],{s:17,a:"start",w:800,m:1,c:kv[2]?K[kv[2]]:K.txt})})}
 return s};

/* 1차원 베이즈: 두 가우시안 × 사전확률, 결정경계가 움직인다 */
S.bayes1d=function(sc,p){var s="",x0=50,y0=40,w=540,h=220,lo=sc.lo,hi=sc.hi,A=sc.a,B=sc.b,X=function(v){return x0+w*(v-lo)/(hi-lo)};
 var pr=sc.priors,q=ez(seg(p,.45,.75)),pa=lerp(.5,pr[0],q),pb=1-pa;
 function gs(x,m,sd){return Math.exp(-(x-m)*(x-m)/(2*sd*sd))/(Math.sqrt(2*Math.PI)*sd)}
 var mx=0,n=160,i,ca=[],cb=[];for(i=0;i<=n;i++){var v=lo+(hi-lo)*i/n;ca.push(gs(v,A[0],A[1])*pa);cb.push(gs(v,B[0],B[1])*pb);mx=Math.max(mx,gs(v,A[0],A[1])*.75,gs(v,B[0],B[1])*.5)}
 var Y=function(v){return y0+h-h*v/mx},qa=seg(p,0,.25);
 s+=L(x0,y0+h,x0+w,y0+h,K.line,1.2);
 s+=P(poly(ca.map(function(v,i){return [X(lo+(hi-lo)*i/n),Y(v*qa)]})),K.orange,2.6)+P(poly(cb.map(function(v,i){return [X(lo+(hi-lo)*i/n),Y(v*qa)]})),K.cyan,2.6);
 var bd=lo;for(i=0;i<=n;i++){if(ca[i]>=cb[i]){bd=lo+(hi-lo)*i/n;break}}
 if(p>.25){var bx=X(bd);s+=L(bx,y0,bx,y0+h,K.yellow,2.2,1,"6 4")+T(bx+6,y0+14,Z(106)+f(bd,3),{s:12.5,a:"start",c:K.yellow,w:700})}
 (sc.pts||[]).forEach(function(t,k){var hit=(t[0]>=bd)===(t[1]===0);s+=C(X(t[0]),y0+h+14+(k%3)*7,4,t[1]===0?K.orange:K.cyan,{st:hit?null:K.red,sw:hit?null:2})});
 for(var t=0;t<=4;t++){var v2=lo+(hi-lo)*t/4;s+=T(X(v2),y0+h+48,f(v2,2),{s:10.5,c:K.dim})}
 s+=T(x0+w,y0+h+64,sc.xl||"",{s:11,a:"end",c:K.soft});
 s+=R(x0+8,y0+2,12,4,K.orange,{rx:2})+T(x0+26,y0+7,sc.an+" × P = "+f(pa,2),{s:12,a:"start"})+R(x0+8,y0+20,12,4,K.cyan,{rx:2})+T(x0+26,y0+25,sc.bn+" × P = "+f(pb,2),{s:12,a:"start"});
 return s};

/* 잔차: 점과 직선, 세로 막대(잔차)와 제곱의 넓이 */
S.resid=function(sc,p){var s="",x0=60,y0=30,w=380,h=270,pts=sc.pts,xr=sc.xr,yr=sc.yr,ln=sc.line;
 var X=function(v){return x0+w*(v-xr[0])/(xr[1]-xr[0])},Y=function(v){return y0+h-h*(v-yr[0])/(yr[1]-yr[0])};
 s+=axes(x0,y0,w,h,{xl:sc.xl,yl:sc.yl});var q=ez(seg(p,.1,.4)),k=lerp(0,ln[0],q),b=lerp((yr[0]+yr[1])/2,ln[1],q);
 s+=E("clipPath",{id:"rsc"},R(x0,y0,w,h,"#000"));s+=E("g",{"clip-path":"url(#rsc)"},L(X(xr[0]),Y(k*xr[0]+b),X(xr[1]),Y(k*xr[1]+b),K.yellow,2.4));
 var E2=0,q2=seg(p,.45,.7);pts.forEach(function(pt){var yh=k*pt[0]+b,e=pt[1]-yh;E2+=e*e;
  if(q2>0)s+=L(X(pt[0]),Y(pt[1]),X(pt[0]),Y(pt[1]-e*q2),e>0?K.orange:K.cyan,2.2);s+=C(X(pt[0]),Y(pt[1]),5,"#fff")});
 var ex=470;s+=T(ex,60,Z(107),{s:12,a:"start",c:K.soft})+T(ex,84,f(k,2),{s:20,a:"start",w:800,m:1,c:K.yellow})+T(ex,116,Z(108),{s:12,a:"start",c:K.soft})+T(ex,140,f(b,1),{s:20,a:"start",w:800,m:1});
 s+=T(ex,180,Z(109),{s:12,a:"start",c:K.soft})+T(ex,206,big(E2),{s:20,a:"start",w:800,m:1,c:q>=1?K.green:K.txt});
 s+=T(ex,240,Z(110),{s:11,a:"start",c:K.orange})+T(ex,258,Z(111),{s:11,a:"start",c:K.cyan});return s};

/* K-평균 단계: 점 색 = 군집, 대표 벡터(별)가 옮겨 간다 */
S.kmsteps=function(sc,p){var s="",ZZ=sc.Z,st=sc.steps,x0=40,y0=26,w=380,h=300,xr=sc.xr,yr=sc.yr,X=function(v){return x0+w*(v-xr[0])/(xr[1]-xr[0])},Y=function(v){return y0+h-h*(v-yr[0])/(yr[1]-yr[0])};
 var n=st.length,pos=seg(p,.05,.9)*(n+.5),k=Math.min(n-1,Math.floor(pos)),blank=pos<.4&&k===0&&sc.blank;s+=axes(x0,y0,w,h,{xl:sc.xl,yl:sc.yl});
 var S0=st[k];ZZ.forEach(function(z,i){var c=blank?"#64748b":PAL[S0.lab[i]%PAL.length];s+=C(X(z[0]),Y(z[1]),3.4,c,{o:.85})});
 S0.m.forEach(function(m,j){var prev=k>0?st[k-1].m[j]:m,t=ez(cl(pos-k,0,1)),mx=lerp(prev[0],m[0],t),my=lerp(prev[1],m[1],t);
  s+=P("M"+r1(X(mx))+" "+r1(Y(my)-11)+"L"+r1(X(mx)+4)+" "+r1(Y(my)-3)+"L"+r1(X(mx)+11)+" "+r1(Y(my)-3)+"L"+r1(X(mx)+5)+" "+r1(Y(my)+2)+"L"+r1(X(mx)+7)+" "+r1(Y(my)+10)+"L"+r1(X(mx))+" "+r1(Y(my)+5)+"L"+r1(X(mx)-7)+" "+r1(Y(my)+10)+"L"+r1(X(mx)-5)+" "+r1(Y(my)+2)+"L"+r1(X(mx)-11)+" "+r1(Y(my)-3)+"L"+r1(X(mx)-4)+" "+r1(Y(my)-3)+"Z","#fff",1.4,1,PAL[j%PAL.length])});
 var ex=x0+w+24;s+=T(ex,50,Z(112),{s:12,a:"start",c:K.soft})+T(ex,76,blank?Z(113):(k+1)+" / "+n,{s:20,a:"start",w:800,m:1,c:K.yellow});
 s+=T(ex,112,Z(114),{s:12,a:"start",c:K.soft})+T(ex,138,blank?"—":f(S0.J,2),{s:20,a:"start",w:800,m:1,c:k===n-1?K.green:K.txt});
 if(sc.note)s+=T(ex,176,sc.note,{s:11,a:"start",c:K.soft});s+=T(ex,200,Z(115),{s:11,a:"start",c:K.soft});return s};
/* 그림 색 묶기: 원래 그림과 K색 그림 */
S.seg=function(sc,p){var s="",Hh=sc.H,Ww=sc.W,M=sc.m,img=sc._img,lab=sc._lab;if(!img){img=[];lab=[];for(var q0=0;q0<sc.img.length;q0+=6)img.push([parseInt(sc.img.substr(q0,2),16),parseInt(sc.img.substr(q0+2,2),16),parseInt(sc.img.substr(q0+4,2),16)]);for(q0=0;q0<sc.lab.length;q0++)lab.push(+sc.lab[q0]);sc._img=img;sc._lab=lab}var cs=Math.min(7,270/Ww),q=seg(p,.35,.8),ox=30,oy=60,ox2=ox+Ww*cs+40;
 s+=T(ox,oy-14,Z(116),{s:12,a:"start",c:K.soft})+T(ox2,oy-14,Z(117)+M.length+Z(118),{s:12,a:"start",c:K.soft});
 for(var i=0;i<Hh;i++)for(var j=0;j<Ww;j++){var k=i*Ww+j,c=img[k];s+=E("rect",{x:r1(ox+j*cs),y:r1(oy+i*cs),width:r1(cs+.3),height:r1(cs+.3),fill:"rgb("+c[0]+","+c[1]+","+c[2]+")"});
  if(i*Ww+j<q*Hh*Ww){var m=M[lab[k]];s+=E("rect",{x:r1(ox2+j*cs),y:r1(oy+i*cs),width:r1(cs+.3),height:r1(cs+.3),fill:"rgb("+m[0]+","+m[1]+","+m[2]+")"})}}
 M.forEach(function(m,j){s+=R(ox2+j*60,oy+Hh*cs+20,40,20,"rgb("+m[0]+","+m[1]+","+m[2]+")",{rx:4,o:q})});return s};

/* 숫자 사진 복원: 원본과 주성분 m개 복원 */
/* 결정 트리: 마디가 깊이 순서로 자라고, 한 마리의 길이 따라 내려간다 */
S.tree=function(sc,p){var s="",N=sc.nodes,W=sc.w||660,top=40,dy=78,pos={},maxd=0,cols=sc.cols||PAL;
 function lay(i,d,a,b){var x=(a+b)/2;pos[i]=[x,top+d*dy,d];if(d>maxd)maxd=d;var nd=N[i];if(nd.l>=0){lay(nd.l,d+1,a,x);lay(nd.r,d+1,x,b)}}
 lay(0,0,20,W-20);var shown=seg(p,0,.6)*(maxd+1),path=[],q=sc.path||[];
 var pp=seg(p,.62,.95)*q.length;
 for(var i=0;i<N.length;i++){var nd=N[i],P0=pos[i];if(P0[2]>shown)continue;
  if(nd.l>=0){[nd.l,nd.r].forEach(function(c,k){var P1=pos[c];if(P1[2]>shown)return;var on=q.indexOf(i)>=0&&q.indexOf(c)>=0&&q.indexOf(c)<pp;s+=L(P0[0],P0[1]+16,P1[0],P1[1]-16,on?K.yellow:K.line,on?3:1.6);
   s+=T((P0[0]+P1[0])/2+(k?14:-14),(P0[1]+P1[1])/2,k?Z(119):Z(120),{s:11,c:K.soft})})}}
 for(i=0;i<N.length;i++){nd=N[i];P0=pos[i];if(P0[2]>shown)continue;var leaf=nd.l<0,on=q.indexOf(i)>=0&&q.indexOf(i)<pp+1&&p>.62;
  var mx=0,mk=0;nd.v.forEach(function(v,k){if(v>mx){mx=v;mk=k}});
  var bw=Math.min(124,(W-40)/Math.pow(2,P0[2])-10);
  s+=R(P0[0]-bw/2,P0[1]-16,bw,32,leaf?cols[mk%cols.length]:K.panel,{st:on?K.yellow:K.line,sw:on?3:1.2,rx:8,o:leaf?.9:1});
  s+=T(P0[0],P0[1]+(leaf?5:-1),leaf?(sc.names||[])[mk]:(sc.F[nd.f]+" ≤ "+f(nd.th,3)),{s:bw<90?10.5:(leaf?12.5:11.5),w:700,c:leaf?"#0b1220":K.txt});
  if(!leaf)s+=T(P0[0],P0[1]+12,nd.n+Z(121),{s:10,c:K.soft})}
 if(sc.note&&p>.62)s+=T(W/2,top+(maxd+1)*dy-10,sc.note,{s:12.5,c:K.yellow,w:700});
 return s};

/* 작은 그림들: 8×8 숫자 사진(hex) 또는 무게 지도(−1~1)를 격자로 늘어놓고 차례로 보인다 */
S.imgs=function(sc,p){var s="",it=sc.items||[],n=it.length,cols=sc.cols||6,cs=sc.cs||9,gap=26,W=cols*(8*cs+gap),x0=(640-W)/2+gap/2,y0=30;
 var k=Math.ceil(seg(p,0,.7)*n);
 for(var q=0;q<Math.min(k,n);q++){var I=it[q],ox=x0+(q%cols)*(8*cs+gap),oy=y0+Math.floor(q/cols)*(8*cs+40);
  for(var i=0;i<64;i++){var c;if(typeof I[0]==="string"){var v=parseInt(I[0].charAt(i),17)/16,g=Math.round(15+v*225);c="rgb("+g+","+g+","+g+")"}else{var w=I[0][i];c=w>=0?"rgba(251,146,60,"+Math.abs(w).toFixed(2)+")":"rgba(56,189,248,"+Math.abs(w).toFixed(2)+")"}
   s+=R(ox+(i%8)*cs,oy+Math.floor(i/8)*cs,cs,cs,c,{rx:0})}
  s+=R(ox-1,oy-1,8*cs+2,8*cs+2,"none",{st:K.line,sw:1,rx:2});s+=T(ox+4*cs,oy+8*cs+16,I[1],{s:12,c:I[2]?K[I[2]]:K.txt,w:700})}
 return s};

/* 장면 속 상자: 24×24 장면(hex) 위에 정답(점선)·예측(실선)·후보(얇은 선) 상자, 또는 픽셀 분할 색 */
S.det=function(sc,p){var s="",it=sc.items||[],n=it.length,cs=sc.cs||7,gap=24,W=n*(24*cs+gap),x0=(640-W)/2+gap/2,y0=34,k=Math.ceil(seg(p,0,.5)*n),show=seg(p,.15,.85);
 for(var q=0;q<Math.min(k,n);q++){var I=it[q],ox=x0+q*(24*cs+gap),i;
  for(i=0;i<576;i++){var c;if(I.seg){var v=I.seg.charAt(i);c=v==="a"?"#0b1220":PAL[parseInt(v,11)%PAL.length]}else{var g=Math.round(15+parseInt(I.img.charAt(i),17)/16*225);c="rgb("+g+","+g+","+g+")"}
   s+=R(ox+(i%24)*cs,y0+Math.floor(i/24)*cs,cs,cs,c,{rx:0})}
  s+=R(ox-1,y0-1,24*cs+2,24*cs+2,"none",{st:K.line,sw:1,rx:2});
  if(sc.grid){for(var gI=1;gI<3;gI++){s+=L(ox+gI*8*cs,y0,ox+gI*8*cs,y0+24*cs,K.dim,1,1,"3 3")+L(ox,y0+gI*8*cs,ox+24*cs,y0+gI*8*cs,K.dim,1,1,"3 3")}}
  (I.boxes||[]).forEach(function(b,bi){if(b[4]!=="gt"&&bi/(I.boxes.length||1)>show*1.05)return;var col=b[4]==="gt"?"#ffffff":b[4]==="raw"?K.orange:K.yellow,st={st:col,sw:b[4]==="raw"?1:2.4,rx:1};
   s+=R(ox+b[0]*cs,y0+b[1]*cs,8*cs,8*cs,"none",st);if(b[4]==="gt")s=s.replace(/(<rect[^>]*stroke="#ffffff"[^>]*)(\/>)$/,'$1 stroke-dasharray="4 3"$2');
   if(b[4]!=="raw")s+=T(ox+b[0]*cs+3,y0+b[1]*cs+(b[4]==="gt"?8*cs+12:-4),String(b[2])+(b[3]!=null&&b[4]!=="gt"?" "+f(b[3],2):""),{s:11,a:"start",c:col,w:700})});
  s+=T(ox+12*cs,y0+24*cs+30,I.t||"",{s:12,c:K.soft})}
 return s};

S.digits=function(sc,p){var s="",ks=sc.ks,n=ks.length,k=Math.min(n-1,Math.floor(seg(p,.05,.95)*n)),cs=22,ox=60,oy=70,ox2=360;
 function draw(v,x,y){var g="";for(var i=0;i<8;i++)for(var j=0;j<8;j++){var t=Math.max(0,Math.min(16,v[i*8+j]))/16;g+=R(x+j*cs,y+i*cs,cs-1,cs-1,"rgba(226,232,240,"+r2(t)+")",{rx:2})}return R(x-4,y-4,8*cs+7,8*cs+7,"#0f172a",{rx:6,st:K.line})+g}
 s+=T(ox,oy-16,Z(122)+sc.y0+")",{s:12,a:"start",c:K.soft})+draw(sc.x0,ox,oy);
 var m=ks[k],v=sc.rec[m],e=0;for(var i=0;i<64;i++)e+=Math.pow(v[i]-sc.x0[i],2);e=Math.sqrt(e/64);
 s+=T(ox2,oy-16,Z(123)+m+Z(124),{s:12,a:"start",c:K.yellow,w:700})+draw(v,ox2,oy);
 s+=T(ox2,oy+8*cs+30,Z(125)+f(e,2)+Z(126)+f(sc.ratio[m-1]*100,1)+"%",{s:13,a:"start",m:1,c:K.txt});
 for(i=0;i<n;i++)s+=R(ox+i*36,oy+8*cs+56,30,14,i<=k?K.yellow:K.grid,{rx:3})+T(ox+i*36+15,oy+8*cs+84,ks[i],{s:10.5,c:i===k?K.yellow:K.dim});return s};



/* 격자 세계 — frames:[{v:값 표, p:행동 표(0 위·1 오른쪽·2 아래·3 왼쪽), path:[[r,c],…], t:제목}] */
S.gw=function(sc,p){var s="",nr=sc.NR,nc=sc.NC,cs=Math.min(48,560/nc,250/nr),x0=(W-cs*nc)/2,y0=62,fr=sc.frames,n=fr.length,k=Math.min(n-1,Math.floor(p*n)),q=p*n-k,F=fr[k],gap={},i,r,c;
 (sc.gap||[]).forEach(function(g){gap[g[0]+","+g[1]]=1});
 var lo=sc.lo==null?-15:sc.lo,hi=sc.hi==null?0:sc.hi;
 for(r=0;r<nr;r++)for(c=0;c<nc;c++){var x=x0+c*cs,y=y0+r*cs,key=r+","+c,isg=gap[key],v=F.v?F.v[r][c]:null;
  s+=R(x,y,cs-2,cs-2,isg?"#7f1d1d":(v!=null?heat(v,lo,hi,"teal"):"#1e293b"),{rx:4});
  var isS=r===sc.start[0]&&c===sc.start[1],isG=r===sc.goal[0]&&c===sc.goal[1];if(v!=null&&!isg&&!isS&&!isG&&cs>=34)s+=T(x+cs/2-1,y+12,f(v,0),{s:9.5,c:"#e2e8f0"});
  if(F.p&&!isg&&!(r===sc.goal[0]&&c===sc.goal[1])){var a=F.p[r][c],dx=[0,1,0,-1][a],dy=[-1,0,1,0][a],cx=x+cs/2-1,cy=y+cs/2+(v!=null?5:-1),L2=cs*.24;s+=arrow(cx-dx*L2,cy-dy*L2,cx+dx*L2,cy+dy*L2,K.yellow,1.6,.85)}}
 s+=T(x0+sc.start[1]*cs+cs/2,y0+sc.start[0]*cs+(F.p?13:cs/2+5),"S",{s:F.p?11:15,w:800,c:K.cyan});s+=T(x0+sc.goal[1]*cs+cs/2,y0+sc.goal[0]*cs+cs/2+5,"G",{s:15,w:800,c:"#0b1220"});
 if(F.path){var m=Math.max(1,Math.round(seg(q,.15,.9)*F.path.length)),pts=F.path.slice(0,m).map(function(z){return [x0+z[1]*cs+cs/2-1,y0+z[0]*cs+cs/2-1]});
  s+=P(poly(pts),F.pc?(K[F.pc]||F.pc):K.orange,3.2,.95);var e=pts[pts.length-1];s+=C(e[0],e[1],6,F.pc?(K[F.pc]||F.pc):K.orange)}
 if(F.t)s+=T(W/2,40,F.t,{s:14,w:700,c:K.txt});
 if(F.kv)F.kv.forEach(function(z,j){s+=T(x0+j*190,y0+nr*cs+34,z,{s:13,c:K.soft,a:"start"})});
 return s};
/* 과정 애니메이션 — 계산을 한 단계씩(단계 ◁ ▷로 넘김). steps:[{d:[도형…], clr}], bg:[도형…]
   도형: ["r",x,y,w,h,채움,테두리,글,글색,글크기] ["c",x,y,r,채움,테두리,글] ["t",x,y,글,크기,색,정렬,굵기] ["l",x1,y1,x2,y2,색,굵기,점선]
         ["a",x1,y1,x2,y2,색,굵기] ["p",[x,y,…],색,굵기,채움] ["mv",x1,y1,x2,y2,r,색,글] */
var FSC=1;function PC(c){return c==null?null:(K[c]||c)}
function prim(q,o,u){var k=q[0],s="";o=o==null?1:o;
 if(k==="r"){s+=R(q[1],q[2],q[3],q[4],PC(q[5])||K.panel,{st:PC(q[6])||null,sw:q[6]?1.6:null,o:o,rx:6});if(q[7]!=null&&q[7]!=="")s+=T(q[1]+q[3]/2,q[2]+q[4]/2+(q[9]||13)*.36,q[7],{s:Math.min((q[9]||13)*FSC,q[4]*.62),c:PC(q[8])||K.txt,o:o,w:700})}
 else if(k==="c"){s+=C(q[1],q[2],q[3],PC(q[4])||K.teal,{st:PC(q[5])||null,sw:q[5]?2:null,o:o});if(q[6]!=null&&q[6]!=="")s+=T(q[1],q[2]+4.5,q[6],{s:12,c:"#0b1220",o:o,w:800})}
 else if(k==="t")s+=T(q[1],q[2],q[3],{s:(q[4]||13)*FSC,c:PC(q[5])||K.txt,a:q[6]||"middle",w:q[7]||null,o:o});
 else if(k==="l")s+=L(q[1],q[2],q[3],q[4],PC(q[5])||K.line,q[6]||1.6,o,q[7]||null);
 else if(k==="a")s+=arrow(q[1],q[2],q[3],q[4],PC(q[5])||K.soft,q[6]||1.8,o);
 else if(k==="p"){var d="";for(var i=0;i<q[1].length;i+=2)d+=(i?"L":"M")+r1(q[1][i])+" "+r1(q[1][i+1]);s+=P(d,PC(q[2])||K.teal,q[3]||2,o,PC(q[4])||null)}
 else if(k==="mv"){var e=ez(u==null?1:u),x=lerp(q[1],q[3],e),y=lerp(q[2],q[4],e);s+=C(x,y,q[5]||7,PC(q[6])||K.yellow,{o:o});if(q[7])s+=T(x,y-(q[5]||7)-5,q[7],{s:12,c:PC(q[6])||K.yellow,w:700,o:o})}
 return s}
S.proc=function(sc,p){var st=sc.steps,n=st.length,x=p*n,k=Math.min(n-1,Math.floor(x)),q=Math.min(1,x-k),s="",i,j,from=0;
 for(i=0;i<=k;i++)if(st[i].clr)from=i;
 (sc.bg||[]).forEach(function(d){s+=prim(d,1)});
 for(i=from;i<k;i++)st[i].d.forEach(function(d){s+=prim(d,1,1)});
 var fa=ez(seg(q,0,.22)),mu=seg(q,.1,.7);st[k].d.forEach(function(d){s+=prim(d,d[0]==="mv"?1:fa,mu)});
 for(j=0;j<n;j++)s+=C(W-16-(n-1-j)*14,14,4.2,j<=k?K.yellow:"#334155");
 s+=T(W-24-(n-1)*14,18,(k+1)+" / "+n,{s:11,c:K.soft,a:"end"});
 return s};
/* ---------- 장면 재생기 ---------- */
var REDUCE=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;
function Player(el,cfg,only){var me=this;this.el=el;this.cfg=cfg;this.sc=only!=null?[cfg.scenes[only]]:cfg.scenes;this.base=only!=null?only:0;this.i=0;this.t=0;this.play=!REDUCE;this.vis=false;this.last=0;this.hold=0;this.drawn=-1;
 var mini=only!=null;el.classList.add("mstage");if(mini)el.classList.add("mini");
 el.innerHTML='<p class="ms-k">'+esc(cfg.kicker||Z(127))+'</p><h3 class="ms-t">'+esc(mini?this.sc[0].name:cfg.title||"")+'</h3><p class="ms-s"></p>'+
  '<div class="ms-v"><svg viewBox="0 0 '+W+" "+H+'" role="img" aria-label=""></svg></div><p class="ms-c" aria-live="polite"></p>'+
  Z(128)+(mini?"":'<div class="ms-list"></div>');
 this.svg=el.querySelector("svg");this.cap=el.querySelector(".ms-c");this.sub=el.querySelector(".ms-s");this.dots=el.querySelector(".ms-d");this.lk=el.querySelector(".ms-l");this.pl=el.querySelector(".ms-pl");
 if(mini){el.querySelector(".ms-p").style.display="none";el.querySelector(".ms-n").style.display="none"}
 for(var k=0;k<this.sc.length;k++){var d=document.createElement("i");d.innerHTML="<b></b>";d.title=this.sc[k].name;(function(k){d.addEventListener("click",function(){me.go(k)})})(k);this.dots.appendChild(d)}
 var ls=el.querySelector(".ms-list");if(ls)this.sc.forEach(function(s,k){var b=document.createElement("button");b.type="button";b.textContent=(k+1)+". "+s.name;b.addEventListener("click",function(){me.go(k)});ls.appendChild(b)});
 el.querySelector(".ms-p").addEventListener("click",function(){me.go((me.i-1+me.sc.length)%me.sc.length)});
 el.querySelector(".ms-n").addEventListener("click",function(){me.go((me.i+1)%me.sc.length)});
 this.sp=el.querySelector(".ms-sp");this.sn=el.querySelector(".ms-sn");
 function stepTo(dk){var sc=me.sc[me.i],n=sc.steps.length,k=Math.min(n-1,Math.floor(cl(me.t/me.dur(),0,.9999)*n));k=cl(k+dk,0,n-1);me.play=false;me.t=(k+.75)/n*me.dur();me.drawn=-1;me.draw();me.ui()}
 this.sp.addEventListener("click",function(){stepTo(-1)});this.sn.addEventListener("click",function(){stepTo(1)});
 this.pl.addEventListener("click",function(){me.play=!me.play;if(me.play&&me.t>=me.dur())me.t=0;me.ui()});
 if(REDUCE)this.t=this.dur();
 if("IntersectionObserver"in window){new IntersectionObserver(function(es){es.forEach(function(e){me.vis=e.isIntersecting})},{threshold:.25}).observe(el)}else this.vis=true;
 this.go(0,true)}
Player.prototype.dur=function(){return (this.sc[this.i].dur||8)*1000};
Player.prototype.go=function(k,keep){this.i=k;this.t=REDUCE?this.dur():0;this.hold=0;this.drawn=-1;var sc=this.sc[k];
 var isP=sc.t==="proc";this.sp.style.display=isP?"":"none";this.sn.style.display=isP?"":"none";if(isP&&REDUCE)this.t=.75/sc.steps.length*this.dur();
 this.sub.textContent=(this.sc.length>1?(k+1<10?"0":"")+(k+1)+" / ":"")+(this.sc.length>1?sc.name:(sc.sub||""));
 this.svg.setAttribute("aria-label",sc.name+" — "+(sc.alt||sc.name));
 if(sc.lv&&document.getElementById("s"+sc.lv)){this.lk.style.display="";this.lk.href="#s"+sc.lv;this.lk.textContent=this.sc.length>1?sc.lv+Z(129):"";}else this.lk.style.display="none";
 if(this.sc.length===1)this.lk.style.display="none";
 var ls=this.el.querySelectorAll(".ms-list button");for(var j=0;j<ls.length;j++)ls[j].classList.toggle("on",j===k);
 var ds=this.dots.children;for(j=0;j<ds.length;j++){ds[j].classList.toggle("on",j<k);ds[j].firstChild.style.width=j<k?"100%":"0"}
 this.ui();this.draw()};
Player.prototype.ui=function(){this.pl.textContent=this.play?"❚❚":Z(130);this.pl.setAttribute("aria-label",this.play?Z(131):Z(132))};
Player.prototype.draw=function(){var sc=this.sc[this.i],p=cl(this.t/this.dur(),0,1),key=Math.round(p*400);if(key===this.drawn)return;this.drawn=key;
 var fn=S[sc.t];var out="";FSC=sc.t==="proc"?Math.min(1.35,Math.max(1,560/((this.svg.clientWidth)||640))):1;try{out=fn?fn(sc,p):T(320,180,Z(133)+sc.t,{})}catch(e){out=T(320,180,Z(134)+e.message,{c:K.red});if(window.console)console.error(e)}
 this.svg.innerHTML=out;var cap=sc.cap;if(Array.isArray(cap)){var c="";for(var j=0;j<cap.length;j++)if(p>=cap[j][0])c=cap[j][1];cap=c}
 if(this.cap.getAttribute("data-c")!==cap){this.cap.innerHTML=cap||"";this.cap.setAttribute("data-c",cap||"")}
 var d=this.dots.children[this.i];if(d)d.firstChild.style.width=(p*100).toFixed(1)+"%"};
Player.prototype.tick=function(now){var dt=this.last?Math.min(100,now-this.last):0;this.last=now;if(!(this.play&&this.vis&&!document.hidden))return;
 if(this.t<this.dur()){this.t+=dt;this.draw()}else{this.hold+=dt;if(this.hold>1600){if(this.sc.length>1)this.go((this.i+1)%this.sc.length);else{this.t=0;this.hold=0}}}};
Player.prototype.seek=function(k,p){this.go(k);this.play=false;this.t=p*this.dur();this.drawn=-1;this.draw();this.ui()};

/* ---------- 15주 카드판(처음 화면) ---------- */
function Cards(el,cfg){var me=this;el.classList.add("mstage");var ic=cfg.icons||{};
 el.innerHTML='<p class="ms-k">'+esc(cfg.kicker||"")+'</p><h3 class="ms-t">'+esc(cfg.title||"")+'</h3><p class="ms-s">'+esc(cfg.sub||"")+'</p><div class="mcards" style="margin-top:12px"></div><div class="ms-b" style="margin-top:10px"><button type="button" class="ms-pl">❚❚</button><p class="ms-c" style="margin:0;flex:1;min-height:0"></p></div>';
 var box=el.querySelector(".mcards");this.items=cfg.cards.map(function(c,k){var a=document.createElement("a");if(c.href)a.href=c.href;else a.className="soon";if(c.boss)a.className+=" boss";
  a.innerHTML='<span class="n">'+c.w+'</span><span class="h">'+esc(c.h)+'</span><svg viewBox="0 0 120 54" width="100%" aria-hidden="true">'+(ICON[c.icon]?ICON[c.icon](0):"")+'</svg><span class="s">'+esc(c.s)+"</span>";box.appendChild(a);
  a.addEventListener("mouseenter",function(){me.k=k;me.paint()});return a});
 this.cards=cfg.cards;this.k=0;this.t=0;this.play=!REDUCE;this.vis=false;this.cap=el.querySelector(".ms-c");this.pl=el.querySelector(".ms-pl");
 this.pl.addEventListener("click",function(){me.play=!me.play;me.pl.textContent=me.play?"❚❚":Z(130)});
 if("IntersectionObserver"in window)new IntersectionObserver(function(es){es.forEach(function(e){me.vis=e.isIntersecting})},{threshold:.2}).observe(el);else this.vis=true;this.paint()}
Cards.prototype.paint=function(){var me=this;this.items.forEach(function(a,k){a.classList.toggle("on",k===me.k);var sv=a.querySelector("svg");var c=me.cards[k];if(ICON[c.icon])sv.innerHTML=ICON[c.icon](k===me.k?me.t:0)});
 var c=this.cards[this.k];this.cap.innerHTML="<b>"+c.w+(typeof c.w==="number"?Z(135):"")+"</b> "+esc(c.h)+" — "+esc(c.long||c.s)+(c.href?"":Z(136))};
Cards.prototype.tick=function(now){var dt=this.last?Math.min(100,now-this.last):0;this.last=now;if(!(this.play&&this.vis&&!document.hidden))return;this.t+=dt/2600;if(this.t>=1){this.t=0;this.k=(this.k+1)%this.items.length}this.paint()};

/* 작은 아이콘(카드용) — t: 0~1 움직임 */
var ICON={
 neuron:function(t){var s="";for(var i=0;i<3;i++)s+=L(18,12+i*15,60,27,K.line,1.2)+C(18,12+i*15,5,"#0f172a",{st:K.cyan,sw:1.5});var q=t%1;s+=C(lerp(18,60,q),lerp(12+15*(Math.floor(t*3)%3),27,q),2.5,K.yellow);return s+C(60,27,9,"#0f172a",{st:K.yellow,sw:1.8})+T(60,31,"Σ",{s:10,c:K.yellow})+L(69,27,100,27,K.teal,1.5)+C(104,27,4,K.teal)},
 mlp:function(t){var s="",X=[16,46,76,104],N=[3,4,4,2];for(var l=0;l<3;l++)for(var i=0;i<N[l];i++)for(var j=0;j<N[l+1];j++)s+=L(X[l],8+i*38/(N[l]-1||1),X[l+1],8+j*38/(N[l+1]-1||1),Math.floor(t*4)===l?K.orange:K.line,.7);for(l=0;l<4;l++)for(i=0;i<N[l];i++)s+=C(X[l],8+i*38/(N[l]-1||1),3.2,l<=t*4?K.cyan:"#0f172a",{st:K.cyan,sw:1});return s},
 tensor:function(t){var s="";for(var d=2;d>=0;d--)for(var i=0;i<2;i++)for(var j=0;j<3;j++)s+=R(40+j*12+d*6,10+i*12-d*6+8,11,11,"rgba(45,212,191,"+(d===Math.floor(t*3)?.6:.15)+")",{st:K.teal,sw:.8,rx:2});return s},
 descent:function(t){var pts=[];for(var k=0;k<=30;k++){var x=-2+4*k/30;pts.push([14+92*k/30,8+38*(x*x)/4])}var x2=lerp(-1.8,0,1-Math.pow(1-t,2));return P(poly(pts),K.soft,1.5)+C(14+92*(x2+2)/4,8+38*(x2*x2)/4,4,K.yellow)},
 optim:function(t){var s="";for(var k=1;k<4;k++)s+=E("ellipse",{cx:60,cy:27,rx:14*k,ry:5*k,fill:"none",stroke:K.grid});var pp=optPath("momentum",1,12,.05,[-4.5,1.6],Math.max(1,Math.floor(40*t)),1);return s+P(poly(pp.map(function(q){return [60+q[0]*9,27-q[1]*9]})),K.orange,1.4)},
 conv:function(t){var s="";for(var i=0;i<5;i++)for(var j=0;j<5;j++)s+=R(10+j*9,6+i*9,8,8,"rgba(56,189,248,.25)",{rx:1});var k=Math.floor(t*9)%9;s+=R(10+(k%3)*9-1,6+Math.floor(k/3)*9-1,27,27,"none",{st:K.yellow,sw:1.5,rx:2});for(i=0;i<3;i++)for(j=0;j<3;j++)s+=R(80+j*10,14+i*10,9,9,i*3+j<=k?"rgba(251,146,60,.7)":"#1e293b",{rx:1});return s},
 lenet:function(t){var s="",B=[[10,36],[30,28],[48,20],[64,14],[80,10],[94,6],[106,4]];B.forEach(function(b,k){s+=R(b[0],27-b[1]/2,8,b[1],k<=t*7?"rgba(45,212,191,.6)":"#1e293b",{rx:1})});return s},
 boss:function(t){return T(60,34,"VS",{s:22,w:800,c:K.orange})+C(22,27,12,"#0f172a",{st:K.teal,sw:2})+C(98,27,12,"#0f172a",{st:K.pink,sw:2})+T(22,31,Z(137),{s:7,c:K.teal})+T(98,31,Z(138),{s:7,c:K.pink})+R(40,46,40*t,3,K.yellow,{rx:1})},
 resnet:function(t){var s=R(14,20,22,14,"#1e293b",{st:K.teal,rx:3})+R(48,20,22,14,"#1e293b",{st:K.teal,rx:3})+arrow(36,27,48,27,K.line,1)+arrow(70,27,92,27,K.line,1)+C(98,27,6,"#0f172a",{st:K.yellow,sw:1.4})+T(98,30,"+",{s:9,c:K.yellow});return s+P("M8 27 C 8 4 98 4 98 21",K.orange,1.6,.4+.6*t)},
 ae:function(t){return E("path",{d:"M10 8 L52 22 L52 32 L10 46Z",fill:"rgba(45,212,191,.3)"})+E("path",{d:"M68 22 L110 8 L110 46 L68 32Z",fill:"rgba(251,146,60,"+r2(.1+.5*t)+")"})+R(54,21,12,12,K.yellow,{rx:2})},
 rnn:function(t){var s="";for(var i=0;i<4;i++){s+=R(8+i*28,18,20,18,i<=t*4?"rgba(45,212,191,.5)":"#1e293b",{st:K.teal,rx:3});if(i<3)s+=arrow(28+i*28,27,36+i*28,27,K.line,1)}return s},
 attn:function(t){var s="",x=[14,42,70,98],q=Math.floor(t*4)%4;for(var j=0;j<4;j++){s+=R(x[j]-11,38,22,10,"#1e293b",{st:K.cyan,rx:2});if(j!==q)s+=P("M"+x[q]+" 38 C"+x[q]+" 6 "+x[j]+" 6 "+x[j]+" 38",K.yellow,1+2*Math.abs(Math.sin(j+q)),.8)}return s},
 transformer:function(t){var s="";for(var k=0;k<4;k++)s+=R(30,6+k*11,60,9,k===Math.floor(t*4)%4?"rgba(253,224,71,.6)":"rgba(45,212,191,.25)",{st:K.teal,sw:.8,rx:2});return s},
 gpt:function(t){var w=Z(139),k=Math.floor(t*w.length);return T(10,22,w.slice(0,k+1)+"▍",{s:11,a:"start",c:"#fff"})+R(10,32,100*(.3+.6*Math.abs(Math.sin(t*6))),5,K.yellow,{rx:2})+R(10,41,60*(.4+.4*Math.abs(Math.cos(t*5))),5,K.teal,{rx:2})}
};

/* ---------- 시작 ---------- */
function boot(){if(!document.getElementById("motion-css")){var st=document.createElement("style");st.id="motion-css";st.textContent=CSS;document.head.appendChild(st)}
 var cfg=window.MOTION,players=[],cards=window.MOTION_CARDS;
 /* 장면 자료: <script type="application/json" id="motion-data">(외국어판에서는 번역됨) + id="motion-raw"(번역하지 않는 자료) */
 try{var md=document.getElementById("motion-data");if(md){var o=JSON.parse(md.textContent);if(o.str){STR=o.str;NAMES1();NAMES2()}if(o.cards)cards=o;if(o.scenes){cfg=o;var mr=document.getElementById("motion-raw");if(mr){var rw=JSON.parse(mr.textContent);(rw.scenes||[]).forEach(function(r,i){for(var k in r)if(cfg.scenes[i])cfg.scenes[i][k]=r[k]})}}}}catch(e){if(window.console)console.error(e)}
 Array.prototype.forEach.call(document.querySelectorAll(".mstage[data-set]"),function(el){if(!cfg||!cfg.scenes)return;var o=el.getAttribute("data-only");players.push(new Player(el,cfg,o==null?null:+o))});
 Array.prototype.forEach.call(document.querySelectorAll(".mcardboard"),function(el){if(cards)players.push(new Cards(el,cards))});
 window.HBMotion={players:players,scenes:S};
 /* 주소의 #표시가 접힌 글 안을 가리키면 펼쳐 보여 줌 */
 function openHash(){var id=decodeURIComponent((location.hash||"").slice(1));if(!id)return;var t=document.getElementById(id);if(!t)return;var d=t.closest&&t.closest("details");while(d){d.open=true;d=d.parentElement&&d.parentElement.closest("details")}}
 openHash();window.addEventListener("hashchange",openHash);
 function loop(now){players.forEach(function(p){p.tick(now)});requestAnimationFrame(loop)}requestAnimationFrame(loop)}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",boot);else boot();
})();
