# -*- coding: utf-8 -*-
"""하루봇 3 · 판단 편 — 페이지 빌드. 사용: python3 build.py  (index.html, wNN_*.html을 저장소 루트에 씁니다)"""
import html, json, re, base64, pathlib, importlib, csv
import items as IT
import data_common as C

ROOT = pathlib.Path(__file__).parent
REPO = ROOT.parent
AV = REPO / "assets" / "avatar"
SITE = C.SITE

def esc(s): return html.escape(str(s), quote=True)

# ---------- 아바타 ----------
AV_USED = set()
def av(who, mood="smile", cls=""):
    AV_USED.add((who, mood))
    return f'<span class="av av-{who}-{mood} {cls}" role="img" aria-label="{esc(C.CAST[who][0])}"></span>'
def av_css():
    out = []
    for who, mood in sorted(AV_USED):
        b = base64.b64encode((AV / f"{who}_{mood}.webp").read_bytes()).decode()
        out.append(f".av-{who}-{mood}{{background-image:url(data:image/webp;base64,{b})}}")
    return "\n".join(out)
def say(who, mood, text):
    return f'<div class="say" data-who="{who}">{av(who, mood)}<div><b>{esc(C.CAST[who][0])}</b> {text}</div></div>'
def talk(lines): return "".join(say(w, m, t) for w, m, t in lines)

# ---------- 스프라이트 · 하루봇 3 ----------
def icon(n, cls="ic"):
    return f'<svg class="spr {cls}" viewBox="0 0 12 12" aria-hidden="true"><use href="#it-{n}"/></svg>'
def _px(x, y, w, h, fill, extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{extra}/>'
def _box(x, y, w, h, line, fill): return _px(x+1, y, w-2, h, line) + _px(x, y+1, w, h-2, line) + _px(x+1, y+1, w-2, h-2, fill)
# 판단 회로판 자리: 1부 4 · 2부 4 · 3부 4 · 4부 3 = 15자리(1~15주)
SLOTS = [(68+i*9, 6+r*11) for r, k in enumerate([4, 4, 4, 3]) for i in range(k)]
FACES = ["smile", "spark", "proud", "think", "shock", "sad", "doubt"]
def hb2_svg(mode="live", mood="smile", cls="", label=None):
    """하루봇 3 그림. mode: 'live'(저장된 장착 상태) · 'full' · 정수 n(n번 도구 장착 차례)."""
    K, O, OL = "#2b2118", "#ea580c", "#fb923c"
    p = [_box(2, 6, 60, 42, K, O), _px(3, 7, 58, 1, OL), _px(3, 8, 1, 38, OL),
         _px(31, 7, 2, 2, K), _px(53, 43, 3, 2, "#22c55e", ' class="hb-led"'),
         _px(7, 10, 50, 32, K), _px(8, 11, 48, 30, "#cfd8e3"),
         f'<svg x="8" y="11" width="48" height="30" viewBox="0 5.5 48 30" preserveAspectRatio="xMidYMid slice"><use class="hb-face" href="#face-{mood}" width="48" height="48"/></svg>',
         _px(26, 48, 12, 3, K), _px(20, 51, 24, 3, K), _px(21, 51, 22, 2, "#94a3b8")]
    p += [_px(62, 26, 4, 2, K), _px(63, 26, 2, 1, "#22c55e")]          # 전선
    bd, ln = "#14532d", "#2b2118"                                       # 판단 회로판(초록 기판)
    p.append(_box(64, 2, 46, 50, ln, bd))
    for yy in (15.5, 26.5, 37.5): p.append(_px(66, yy, 42, .6, "#4ade80"))
    p.append('<text class="zone" x="104" y="5.6" text-anchor="end">판단 회로판</text>')
    for i, (x, y) in enumerate(SLOTS, start=1):
        if mode == "full": st = "done"
        elif isinstance(mode, int): st = "done" if i < mode else ("now" if i == mode else "")
        else: st = ""
        p.append(f'<g class="slot {st}" data-i="{i}"><rect class="sl-bg" x="{x}" y="{y}" width="7" height="7"/>'
                 f'<use class="sl-it" href="#it-{i}" x="{x+0.5}" y="{y+0.5}" width="6" height="6"/></g>')
    lab = label or "하루봇 3 — 하루의 얼굴이 나오는 모니터와 가슴의 판단 회로판. 1부~4부 열다섯 자리에 판단 도구를 끼웁니다"
    return (f'<svg class="hb2 {cls}" viewBox="0 0 112 58" shape-rendering="crispEdges" data-mode="{mode}" role="img" '
            f'aria-label="{esc(lab)}">{"".join(p)}</svg>')

def defs():
    out = []
    for m in FACES:
        b = base64.b64encode((AV / f"haru_{m}.webp").read_bytes()).decode()
        out.append(f'<image id="face-{m}" width="48" height="48" preserveAspectRatio="xMidYMid slice" href="data:image/webp;base64,{b}"/>')
    for n, it in IT.ITEMS.items():
        out.append(f'<symbol id="it-{n}" viewBox="0 0 12 12" shape-rendering="crispEdges">{IT.sprite_rects(it[5])}</symbol>')
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{"".join(out)}</defs></svg>'

def items_json():
    return json.dumps([{"n": n, "name": it[1], "func": it[2], "can": it[3], "svg": icon(n, "pop")} for n, it in IT.ITEMS.items()],
                      ensure_ascii=False).replace("</", "<\\/")

def popup():
    return (f'<div class="hbpop" hidden role="dialog" aria-modal="true" aria-labelledby="hbpop-t"><div class="hbwin">'
            f'<p class="hbp-k" id="hbpop-t">✦ 판단 도구 획득 ✦</p><div class="hbp-row"><div class="hbp-spr"></div>'
            f'<div class="hbp-bot">{hb2_svg("live", "spark", "pop", "도구를 끼운 하루봇 3")}</div></div>'
            f'<p class="hbp-n"></p><p class="hbp-m"></p><p class="hbp-lv"></p><button type="button" class="btn hbp-ok">확인 ▶</button></div></div>'
            f'<a class="hbhud" href="index.html#brain" aria-label="하루봇 3 판단 회로판 보기"><span class="hud-face"><svg viewBox="0 0 48 48"><use href="#face-think" class="hb-face"/></svg></span>'
            f'<span><b class="hb-lv">Lv.1</b><small>도구 <span class="hb-cnt">0</span>/15</small><small>하루 신뢰 <span class="hb-panic">0%</span></small></span></a>')

# ---------- 식 ↔ 코드 상자 ----------
def fxcode(cell, outs, title=None, note=None):
    key, ctitle, code, mapping = cell
    lines = code.split("\n")
    hi = set()
    rows = []
    for f, snip, mean in mapping:
        nums = [i+1 for i, l in enumerate(lines) if any(s in l for s in snip.split("|"))]
        hi.update(nums)
        rng = ", ".join(str(n) for n in nums)
        sample = "\n".join(re.sub(r"\s+#.*$", "", lines[n-1]).strip() for n in nums[:2])
        rows.append(f'<tr><td class="f">{esc(f)}</td><td class="l">{rng}</td><td class="c"><code>{esc(sample)}</code></td><td>{esc(mean)}</td></tr>')
    def hl(l):
        e = esc(l)
        return re.sub(r"(#.*)$", r'<span class="cm">\1</span>', e)
    body = "".join(f'<span class="ln{" hi" if i+1 in hi else ""}">{hl(l)}</span>' for i, l in enumerate(lines))
    out = outs.get(key, "")
    cid = f"code-{key}"
    return (f'<div class="fxcode"><h3>식 ↔ 코드 · {esc(title or ctitle)}<button type="button" class="copybtn" data-for="{cid}">코드 복사</button></h3>'
            f'<p class="fc-note">{note or "코드를 몰라도 됩니다. 왼쪽 식 하나가 코드 몇 번째 줄인지만 짝지어 보세요. 파란 줄이 식과 짝을 이루는 줄입니다."}</p>'
            f'<div class="scroll"><table class="fcmap"><tr><th>식</th><th>줄</th><th>코드</th><th>뜻</th></tr>{"".join(rows)}</table></div>'
            f'<pre class="codebox" id="{cid}">{body}</pre>'
            + (f'<p class="runlab">실행 결과 · 노트북에서 실제로 돌린 출력</p><pre class="runout">{esc(out)}</pre>' if out else "")
            + '</div>')

# ---------- 챕터 그림(있을 때만) ----------
def chimg(name, alt):
    """assets/img/<name>.webp가 있으면 히어로 아래에 넣는다(CHATGPT_IMAGE_PROMPTS.md로 받은 그림)."""
    if not (REPO / "assets" / "img" / f"{name}.webp").exists(): return ""
    return f'<div class="wrap"><figure class="chimg"><img src="assets/img/{name}.webp" width="1600" height="900" alt="{esc(alt)}" loading="lazy"></figure></div>'

def scimg(name, alt):
    """단계·의뢰 그림 assets/img/<name>.webp(3:2)가 있으면 그 자리에 넣는다."""
    if not (REPO / "assets" / "img" / f"{name}.webp").exists(): return ""
    return f'<figure class="scimg"><img src="assets/img/{name}.webp" width="1200" height="800" alt="{esc(alt)}" loading="lazy"></figure>'

# ---------- 공통 페이지 껍데기 ----------
CSS = (ROOT / "style.css").read_text(encoding="utf-8")
BJS = (ROOT / "brain.js").read_text(encoding="utf-8")

def page(meta, body, js="", data=None, nav=()):
    navs = "".join(f'<a href="{h}">{esc(t)}</a>' for h, t in nav)
    kit = "lecture_kit.html" + (f"?w={meta['week']}" if meta.get("week") else "")
    navs += f'<a class="kitlink" href="{kit}">🎓 강의 슬라이드 지침서</a>'
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": meta["title"], "description": meta["desc"],
          "inLanguage": "ko", "dateCreated": C.META["date"], "educationalLevel": "입문", "isPartOf": C.META["series"],
          "creator": {"@type": "Person", "name": C.META["author"], "url": C.META["site"], "affiliation": C.META["affil"]}}
    dj = f"window.{data[0]}={json.dumps(data[1], ensure_ascii=False, separators=(',', ':'))};" if data else ""
    import motion_data as MD
    if 'data-set="main"' in body: body = body + MD.blocks(meta["week"])
    if 'class="mcardboard"' in body: body = body + MD.blocks(cards=True)
    mot = '<script src="assets/motion.js" defer></script>' if ('data-set="main"' in body or 'class="mcardboard"' in body) else ""
    doc = f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(meta["title"])}</title><meta name="description" content="{esc(meta["desc"])}">
<meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6">{mot}
<meta property="og:title" content="{esc(meta["title"])}"><meta property="og:description" content="{esc(meta["desc"])}">
<meta property="og:image" content="{SITE}assets/img/og_cover.png"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}
/*AVCSS*/</style></head>
<body><a id="top"></a>{defs()}
<nav class="topnav"><div class="wrap"><a href="index.html">{esc(C.META["short"])}</a><span>{navs}<button type="button" class="sndbtn" aria-pressed="true">♪ 효과음 켬</button></span></div></nav>
{body}
<footer class="foot"><div class="wrap"><p>글 · {esc(C.META["author"])} (<a href="{C.META["site"]}">{C.META["site"]}</a>) · {esc(C.META["affil"])} · <a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">저자 소개</a></p>
<p class="src">{meta.get("foot", "")}</p>
<p class="src">글과 코드는 CC BY-NC 4.0. 캐릭터 그림(박사, 조수 하루, 초파리 연구원, 주판봇, 인턴 시아·모아, X1·X2·X3)은 저작권자의 허락 없이 재사용할 수 없습니다.</p></div></footer>
{popup()}<script>window.HB_ITEMS={items_json()};{dj}{BJS}
{js}</script></body></html>'''
    return doc

def write(name, doc):
    doc = doc.replace("/*AVCSS*/", av_css())
    AV_USED.clear()
    (REPO / name).write_text(doc, encoding="utf-8")
    print("built", name, len(doc.encode("utf-8")) // 1024, "KB")

def fish_rows():
    with open(REPO / "data" / "fish_market_full.csv", encoding="utf-8") as f:
        return [[r["species"], float(r["length2_cm"]), float(r["height_cm"])] for r in csv.DictReader(f)]

if __name__ == "__main__":
    import motion_data as _MD
    (REPO / "assets").mkdir(exist_ok=True)
    (REPO / "assets" / "motion.js").write_text(_MD.engine()[0], encoding="utf-8")
    import build as B, page_index
    B.write("index.html", page_index.build())
    for w, f, *_rest in C.WEEKS:
        if not _rest[-1]: continue
        mod = importlib.import_module("page_w%02d" % w if isinstance(w, int) else {"중간": "page_mid", "기말": "page_fin"}[w])
        B.write(f, mod.build())
        if hasattr(mod, "build_answers"): B.write(mod.ANSWERS_FILE, mod.build_answers())
    import page_kit
    B.write("lecture_kit.html", page_kit.build())
