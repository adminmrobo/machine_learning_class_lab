# -*- coding: utf-8 -*-
"""code_wNN.py의 셀로 노트북을 만들고 실제로 실행해, 출력을 노트북과 out/wNN.json에 남깁니다.
사용: python3 make_nb.py 01"""
import sys, json, pathlib, importlib, nbformat
from nbclient import NotebookClient

ROOT = pathlib.Path(__file__).parent
REPO = ROOT.parent
wk = sys.argv[1] if len(sys.argv) > 1 else "01"
mod = importlib.import_module(f"code_w{wk}")
WKN = f"{int(wk)}주" if wk.isdigit() else {"mid": "중간 보스", "fin": "최종 보스"}.get(wk, wk)
TITLE = getattr(mod, "TITLE", f"{WKN} 실습")

# 실행할 때만 쓰는 준비 셀: GitHub 주소를 저장소 안의 파일로 바꿔 읽습니다(노트북에는 남기지 않음).
PATCH = f'''import pandas as _pd, pathlib as _pl
_orig = _pd.read_csv
def _local(p, *a, **k):
    if isinstance(p, str) and "machine_learning_class_lab/main/" in p:
        p = str(_pl.Path(r"{REPO}") / p.split("machine_learning_class_lab/main/")[1])
    return _orig(p, *a, **k)
_pd.read_csv = _local'''

nb = nbformat.v4.new_notebook()
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nb.cells.append(nbformat.v4.new_code_cell(PATCH))
nb.cells.append(nbformat.v4.new_markdown_cell(
    f"# {TITLE}\n\n하루봇 3 · 판단 편 — 머신러닝 기본서 {WKN} 실습 노트북입니다. 위에서부터 차례로 실행하세요. "
    "데이터는 GitHub에서 바로 읽습니다.\n\n글 · 안상선 ((주)M-Robo 대표) · CC BY-NC 4.0"))
for key, title, code, _ in mod.CELLS:
    nb.cells.append(nbformat.v4.new_markdown_cell(f"## {title}"))
    c = nbformat.v4.new_code_cell(code); c.metadata["key"] = key
    nb.cells.append(c)

# 패널 데이터를 같은 실행에서 뽑는 숨은 셀(있을 때만): out/wNN_panel.json을 쓰고 노트북에는 남기지 않음
DUMP = getattr(mod, "PANEL_DUMP", None)
if DUMP:
    c = nbformat.v4.new_code_cell("import json as _js, pathlib as _pl2, numpy as _np\n_OUT = _pl2.Path(r\"" + str(ROOT / "out" / f"w{wk}_panel.json") + "\")\n" + DUMP)
    c.metadata["dump"] = True; nb.cells.append(c)
NotebookClient(nb, timeout=1200, kernel_name="python3").execute()
nb.cells = [c for c in nb.cells if not c.metadata.get("dump")]

outs = {}
for c in nb.cells:
    if c.cell_type == "code" and "key" in c.metadata:
        c.outputs = [o for o in c.outputs if not (o.output_type == "stream" and o.get("name") == "stderr")]   # 경고 줄 빼기
        txt = "".join(o.get("text", "") for o in c.outputs if o.output_type == "stream")
        txt += "".join(o.get("data", {}).get("text/plain", "") for o in c.outputs if o.output_type == "execute_result")
        err = [o for o in c.outputs if o.output_type == "error"]
        if err:
            raise SystemExit(f"셀 {c.metadata['key']} 오류: {err[0]['ename']} {err[0]['evalue']}")
        outs[c.metadata["key"]] = txt.rstrip()
nb.cells = nb.cells[1:]                                   # 준비 셀 빼기
for c in nb.cells:
    c.metadata.pop("key", None)
    if c.cell_type == "code":
        c.execution_count = None
name = getattr(mod, "NB_NAME", f"w{wk}")
nbformat.write(nb, REPO / "notebooks" / f"{name}.ipynb")
(ROOT / "out").mkdir(exist_ok=True)
(ROOT / "out" / f"w{wk}.json").write_text(json.dumps(outs, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in outs.items():
    print(f"===== {k}\n{v}")
