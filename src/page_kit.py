# -*- coding: utf-8 -*-
"""강의 슬라이드 지침서 — 강의하시는 분이 주차와 강의 시간을 골라 슬라이드 제작 지침서(마크다운)를 받는 페이지."""
from build import esc, say, page, ROOT
import data_common as C
import importlib

META = dict(title="강의 슬라이드 지침서 만들기 · 하루봇 3 판단 편",
            desc="주차와 강의 시간을 고르면, 하루봇 3 · 판단 편 웹페이지를 그 시간에 맞는 강의 슬라이드로 옮기는 제작 지침서(마크다운)를 만들어 줍니다.",
            foot="지침서는 브라우저에서 만들어지며 어디에도 보내지 않습니다.")

def build():
    weeks = []
    for w, fn, t, s_, it, part, live in C.WEEKS:
        if not live: continue
        m = importlib.import_module("page_w%02d" % w if isinstance(w, int) else {"중간": "page_mid", "기말": "page_fin"}[w])
        weeks.append(m.lecture_data())
    opts = "".join(f'<option value="{w}"{"" if live else " disabled"}>{w}{"주" if isinstance(w, int) else ""} · {esc(t.split(" — ")[0])}{"" if live else " (준비 중)"}</option>'
                   for w, fn, t, *_rest, live in [(x[0], x[1], x[2], x[6]) for x in C.WEEKS])
    mins = "".join(f'<option value="{m}"{" selected" if m == 90 else ""}>{m}분</option>' for m in [50, 75, 90, 100, 120, 150, 180])
    body = f'''<header class="hero" id="hero"><div class="wrap"><p class="kicker">강의하시는 분께</p>
<h1>강의 슬라이드 지침서 만들기<br><small>주차와 강의 시간을 고르면, 그 시간에 맞춘 제작 지침서가 나옵니다</small></h1>
<p class="lead">웹페이지는 혼자 읽는 교재라 시간을 정하지 않았습니다. 수업에 쓰실 때는 여기서 강의 시간과 실습 비율을 고르세요. 슬라이드 수, 구간별 시간, 슬라이드마다 넣을 내용과 발표자 노트, 실습 진행표가 담긴 마크다운 지침서를 만들어 드립니다.</p>
<div class="dialog">{say("dr", "proud", "같은 내용도 50분 수업과 180분 수업은 짜임이 다르다. 시간이 짧으면 무엇을 말로만 짚을지까지 정해 준다.")}{say("haru", "think", "지침서를 그대로 생성 AI에 붙이면 슬라이드 초안이 나와요. 숫자는 꼭 노트북 결과와 맞춰 보세요.")}</div></div></header>
<section class="band"><div class="wrap"><div class="panel" aria-label="지침서 설정">
<h3>설정</h3>
<div class="ctls">
<label class="ctl"><span class="ctl-l">주차</span><select id="k-week">{opts}</select></label>
<label class="ctl"><span class="ctl-l">강의 시간</span><select id="k-min">{mins}</select></label>
<label class="ctl"><span class="ctl-l">실습 비율</span><input id="k-prac" type="range" min="0" max="50" step="5" value="25"><output id="k-prac-o"></output></label>
<label class="ctl"><span class="ctl-l">슬라이드 한 장에 쓰는 시간</span><input id="k-pace" type="range" min="1.5" max="4" step="0.5" value="2.5"><output id="k-pace-o"></output></label>
<label class="ctl"><span class="ctl-l">청중</span><select id="k-aud"><option value="ug">학부 입문(전공 무관)</option><option value="grad" selected>대학원(비전공 포함)</option><option value="work">직장인 재교육</option></select></label>
<label class="ctl"><span class="ctl-l">만들 형식</span><select id="k-fmt"><option value="pptx">PowerPoint — 딥 틸 강의 덱 스타일</option><option value="slides">Claude Slides</option><option value="html">단일 HTML 슬라이드</option></select></label>
</div>
<div class="btns" role="group" aria-label="넣을 것">
<label class="chip"><input id="k-code" type="checkbox" checked> 식 ↔ 코드 슬라이드</label>
<label class="chip"><input id="k-chars" type="checkbox" checked> 캐릭터 대사</label>
<label class="chip"><input id="k-hist" type="checkbox" checked> 연표</label>
<label class="chip"><input id="k-mis" type="checkbox" checked> 출근 미션</label>
<label class="chip"><input id="k-ai" type="checkbox" checked> AI 판단 코너</label>
<label class="chip"><input id="k-like" type="checkbox" checked> 닮은 점·다른 점</label></div>
<p class="verdict ok" id="k-sum" aria-live="polite"></p>
<div class="btns"><button type="button" class="btn" id="k-copy">지침서 복사</button><button type="button" class="btn" id="k-dl">마크다운으로 받기 (.md)</button></div>
<textarea id="k-out" rows="26" spellcheck="false" aria-label="만들어진 지침서" style="width:100%;font-family:ui-monospace,Consolas,monospace;font-size:.85rem;line-height:1.55;border:1px solid var(--rule);border-radius:10px;padding:14px"></textarea>
<p class="note">시간이 짧으면 단계마다 우선순위(상황 질문 → 말로 쓴 식 → 숫자로 한 번 → 식 ↔ 코드 → 시연 → 풀이 → 확인 질문)대로 슬라이드를 남기고, 남지 않은 것은 '줄인 부분'에 적어 줍니다.</p>
</div></div></section>'''
    js = (ROOT / "engine_kit.js").read_text(encoding="utf-8")
    nav = [("index.html", "처음 화면")] + [(f, (f"{w}주" if isinstance(w, int) else w)) for w, f, *_r in C.WEEKS if _r[-1]]
    return page(META, body, js, ("KIT", {"weeks": weeks}), nav)
