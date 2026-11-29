import html, importlib, os, shutil, re
from res import R
import extras

E = html.escape
stages = [importlib.import_module(f"stage{i}").STAGE for i in range(1, 8)]
REPO = "https://github.com/jackson-phuongnguyen/pm-pack"
RAW, BLOB, TREE = REPO + "/raw/main/", REPO + "/blob/main/", REPO + "/tree/main/"
OUT = "../docs"
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
for d in ("templates", "operation", "library"):
    os.makedirs(f"../{d}", exist_ok=True)
def fslug(st):
    return f'{st["num"]}-' + re.sub(r"[^a-z0-9]+", "-", st["name"].lower()).strip("-") + ".xlsx"
for st in stages:
    shutil.copy(f'out/{st["num"]}-{st["name"]}.xlsx', f"../library/{fslug(st)}")
import sot, checklist, templates, cadence, gen_md
cadence.build(); cadence.build_log()
shutil.copy("out/0-Operating Cadence.xlsx", "../operation/operating-cadence.xlsx")
shutil.copy("out/operation-log.xlsx", "../operation/operation-log.xlsx")
TPL = {t["tab"]: t for t in checklist.TYPES}
for t in checklist.TYPES:
    shutil.copy(f"out/templates/{t['tab']}.xlsx", f"../{templates.SLUG[t['tab']]}.xlsx")
LAYER_STAGE = {"Strategy": [1, 2], "Development": [3, 4, 5], "Operation": [6, 7]}
def dl(t):
    return f"<a class='btn sm' href='{RAW}{templates.SLUG[t]}.xlsx'>⬇ {E(t)}</a> <a class='btn sm ghost' href='{BLOB}{gen_md.TPL_PATH[t]}'>md</a>"
layers_html = f"""<section id="start"><h2>3 tầng</h2>
<div class="grid3">
<div class="layer"><div class="lh">1 · STRATEGY</div><p>Đánh giá thực trạng, chọn bet, OKR, roadmap. Stage 1–2. Chạy đầu quý hoặc khi đổi chiến lược. Initiative được duyệt → chạy bằng template New Feature.</p>{dl("Strategy")}</div>
<div class="layer"><div class="lh">2 · DEVELOPMENT</div><p>Từ vấn đề tới launch. Stage 3–5 (Problem & Solution, Testing, GTM). Mỗi việc copy 1 template theo loại. Có AI / ML → kèm <a href='#ai'>AI Companion</a>.</p>{dl("Bug")} {dl("Small Improvement")} {dl("New Feature")}</div>
<div class="layer"><div class="lh">3 · OPERATION</div><p>5 vòng lặp chạy nền để người & agent luôn informed: Incident, Daily Pulse, Weekly Review, Release Follow-up, Business Review. Stage 6–7 + Source Config (nguồn dữ liệu & quyền kết nối). Không phải template – system là chính.</p><a class="btn sm" href="#cadence">Xem Operating Cadence</a> <a class='btn sm' href='{RAW}operation/operating-cadence.xlsx'>⬇ Cadence</a></div>
</div>
<h3>Chọn đúng chỗ</h3><p class="muted">Trả lời lần lượt, dừng ở câu "Có" đầu tiên.</p>
""" + "<div class='tw'><table><thead><tr><th>#</th><th>Câu hỏi</th><th>Tầng</th><th>Dùng</th><th></th></tr></thead><tbody>" + "".join(
    f"<tr><td>{i}</td><td>{E(q)}</td><td><span class='tag'>{E(layer)}</span></td><td><b>{E(res)}</b>{(' · ' + E(TPL[tab]['timeline']) + ' · ' + str(len(TPL[tab]['rows'])) + ' việc') if tab else ''}</td><td>{dl(tab) if tab else (chr(60) + 'a class=\'btn sm\' href=\'#cadence\'>Cadence' + chr(60) + '/a>')}</td></tr>"
    for i, (q, res, layer, tab) in enumerate(checklist.Q, 1)) + """</tbody></table></div>
<p class="warn">⚠️ Overlay: đụng tiền, dữ liệu cá nhân hoặc khuyến mãi thì bắt buộc thêm Risk &amp; Compliance Review.</p></section>"""
import loops as LP
loop_rows = "".join(f"<tr><td><b>{E(L['key'])}</b><br><span class='muted'>{E(L['cadence'])}</span></td><td>{E(L['trigger'])}</td><td>{E(', '.join(L['input']))}</td><td>tab <b>{E(L['tab'])}</b> + {E(cadence.WRITES[L['key']])}</td><td>{E(L['people'])}</td><td>{E(L['channel'])}</td><td>{E(L['gate'])}</td><td><a href='{BLOB}operation/prompts/{k}-{gen_md.slug(L['key'])}.md'>Prompt</a></td></tr>" for k, L in enumerate(LP.LOOPS, 1))
inf_rows = "".join(f"<tr><td><b>{E(a)}</b></td><td>{E(b)}</td><td>{E(c)}</td><td>{E(d)}</td></tr>" for a, b, c, d, _ in cadence.INFORMED)
cadence_html = f"""<section id="cadence"><div class="sh"><div class="cn big">⟳</div><div><h2>Operating Cadence</h2>
<p>Không phải quy trình phát triển: đây là hệ thống chạy nền. System / agent gom & soạn; người chỉ can thiệp ở human gate hoặc khi escalate.</p>
<a class="btn" href="{RAW}operation/operating-cadence.xlsx">⬇ Operating Cadence (spec + prompt)</a> <a class="btn" href="{RAW}operation/operation-log.xlsx">⬇ Operation Log (output)</a></div></div>
<div class="tw"><table><thead><tr><th>Loop</th><th>Trigger</th><th>Input</th><th>Output</th><th>Informed people</th><th>Informed channel</th><th>Human gate</th><th></th></tr></thead><tbody>{loop_rows}</tbody></table></div>
<p class="muted">Operating Cadence: Loops · Informed matrix · Source Config · L1–L5 (input, prompt, output template, informed). Operation Log: mỗi loop 1 tab, mỗi lần chạy 1 dòng có ngày cập nhật.</p><h3>Informed matrix</h3><div class="tw"><table><thead><tr><th>Stakeholder</th><th>Nhận gì</th><th>Từ loop</th><th>Tần suất</th></tr></thead><tbody>{inf_rows}</tbody></table></div></section>"""
import ai as AI
shutil.copy("out/templates/ai-companion.xlsx", "../templates/ai-companion.xlsx")
pipe_rows = "".join(f"<tr><td><b>{E(k)}</b></td><td>{E(q)}</td><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td><td>{E(d)}</td></tr>" for k, q, a, b, c, d in AI.PIPELINE)
cls_rows = "".join(f"<tr><td><b>{E(a)}</b></td><td>{E(b)}</td><td>{E(c)}</td><td>{E(d)}</td></tr>" for a, b, c, d in AI.CLASSIFY)
cross_rows = "".join(f"<li><b>{E(k)}:</b> {E(d)}</li>" for k, d in AI.CROSS)
WT = ["New Feature", "Small Improvement", "Bug", "Strategy", "Incident"]
apply_rows = "".join("<tr><td><b>" + E(x["id"] + " " + x["name"]) + "</b></td>" + "".join(f"<td>{E(AI.APPLY[x['id']][w])}</td>" for w in WT) + "</tr>" for x in AI.STAGE["steps"])
ai_html = f"""<section id="ai"><div class="sh"><div class="cn big">🤖</div><div><h2>AI Companion</h2>
<p>Đi kèm mọi việc có AI / ML (Ranking, Prediction, Generation, Agent). Tab đầu: chọn Loại AI + Loại việc + Mức tự chủ → ra checklist. Owner: DS / ML lead. File riêng, sống lâu hơn feature: giữ eval set và Eval Log. Template chính có các dòng 🤖 là <b>cổng</b> – phải ĐẠT trong AI Companion mới đi tiếp.</p>
<a class="btn" href="{RAW}templates/ai-companion.xlsx">⬇ AI Companion (.xlsx)</a> <a class="btn ghost" href="{BLOB}templates/ai-companion.md">Checklist .md</a> <a class="btn ghost" href="{BLOB}playbook/ai/README.md">Đọc tổng quan</a></div></div>
<h3>4 câu hỏi của mọi sản phẩm AI</h3><ol><li><b>Output tốt là gì?</b> → AI-1</li><li><b>Đo được trước khi ra mắt không?</b> → AI-2, AI-3</li><li><b>Ngoài đời có tốt thật không?</b> → AI-4 + A/B</li><li><b>Giữ được chất lượng không?</b> → Daily Pulse, Weekly Review</li></ol>
<h3>4 loại AI (MECE – theo output cuối user nhận)</h3><div class="tw"><table><thead><tr><th>Loại</th><th>Output</th><th>Ví dụ</th><th>Offline metric</th></tr></thead><tbody>{cls_rows}</tbody></table></div>
<p class="muted">{E(AI.CLASSIFY_RULE)} Trục phụ – mức tự chủ: {E(' → '.join(AI.AUTONOMY))}.</p>
<h3>Khung 5 khâu</h3><p class="muted">Ranking, Prediction, phần lớn Generation: pipeline cố định 1 lượt · Agent: vòng lặp, model tự quyết bước tiếp theo.</p>
<div class="tw"><table><thead><tr><th>Khâu</th><th>Câu hỏi</th><th>Ranking</th><th>Prediction</th><th>Generation</th><th>Agent</th></tr></thead><tbody>{pipe_rows}</tbody></table></div>
<p><b>Phần xuyên suốt</b></p><ul>{cross_rows}</ul>
<h3>Áp dụng theo loại việc</h3><div class="tw"><table><thead><tr><th>Tab</th>{''.join('<th>' + E(w) + '</th>' for w in WT)}</tr></thead><tbody>{apply_rows}</tbody></table></div>
<p class="warn">Lỗi AI: tụt so với lần đã ĐẠT cổng → Bug · chưa bao giờ đạt → Small Improvement / New Feature · có hại / lộ dữ liệu / tụt diện rộng ngay lúc này → Incident.</p>
"""
claude_html = f"""<section id="claude"><div class="sh"><div class="cn big">⌘</div><div><h2>Dùng với Claude</h2>
<p>Clone repo, mở bằng Claude Code: Claude tự đọc <code>CLAUDE.md</code>, playbook markdown và có sẵn 5 lệnh.</p></div></div>
<pre><code>git clone {REPO}.git
cd pm-pack
claude</code></pre>
<div class="tw"><table><thead><tr><th>Lệnh</th><th>Làm gì</th></tr></thead><tbody>
<tr><td><code>/pm-start</code> &lt;mô tả việc&gt;</td><td>Phân loại việc vào đúng tầng / template, tạo thư mục <code>work/&lt;ngày&gt;-&lt;tên&gt;/</code> kèm checklist.</td></tr>
<tr><td><code>/pm-step</code> &lt;step&gt;</td><td>Làm 1 step: đọc guide, lấy dữ liệu, điền template, viết kết luận, tự chấm eval có bằng chứng, cập nhật checklist.</td></tr>
<tr><td><code>/pm-review</code> &lt;file output&gt;</td><td>Chấm như reviewer theo rubric 1–5, chỉ ra chỗ cần sửa để PASS.</td></tr>
<tr><td><code>/pm-ai-eval</code></td><td>Chạy cổng offline AI-3 trên eval set, so baseline & slice, ghi Eval Log.</td></tr>
<tr><td><code>/pm-loop</code> &lt;tên loop&gt;</td><td>Chạy 1 loop Operation (Daily Pulse, Weekly Review…) theo prompt, ghi vào Operation Log.</td></tr>
</tbody></table></div>
<p class="muted">Trước khi chạy loop: điền <a href="{BLOB}operation/source-config.md">operation/source-config.md</a> (tool, link, cách kết nối, quyền agent). Không dùng Claude? Tải template .xlsx ở trên và làm trên Google Sheets / Excel / Lark.</p></section>"""
sot_rows = "".join(f"<tr><td><span class='tag'>{E(g)}</span></td><td><b>{E(n)}</b></td><td>{E(w)}</td><td>{E(cadence.loops_using(n,3))}</td><td>{E(cadence.loops_using(n,5))}</td><td>{E(o)}</td><td>{E(f)}</td></tr>" for g,n,w,o,f in sot.SOT)
sot_html = f"""<section id="sot"><h3>Source Config</h3>
<p>Mỗi loại thông tin chỉ có 1 nơi lưu. Khi setup, điền trong sheet <b>Source Config</b> của file Operating Cadence: tool, link, cách kết nối (API / Connector / Export / Thủ công), quyền agent, dữ liệu nhạy cảm, owner.</p>
<div class="tw"><table><thead><tr><th>Nhóm</th><th>Source of Truth</th><th>Chứa gì</th><th>Loop đọc</th><th>Loop ghi</th><th>Owner</th><th>Refresh</th></tr></thead><tbody>{sot_rows}</tbody></table></div></section>"""

def slug(s):
    return "s" + s["id"].replace(".", "-")


def table(head, rows):
    h = "".join(f"<th>{E(x)}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def step_html(st, s):
    agent = [
        f"Đọc input từ SoT: {s['inp']}. Chỉ dùng dữ liệu có nguồn; thiếu data thì ghi “N/A – cần &lt;data&gt; từ &lt;nguồn&gt;”, không tự ước đoán số.",
        "Làm lần lượt các bước ở mục Guide; điền từng trường của Template, mỗi trường ghi rõ nguồn.",
        f"Viết Kết luận 1–3 câu theo format: {s['concl']}",
        "Tự chấm Eval: mỗi tiêu chí 1 điểm + 1 dòng bằng chứng. Không cho 5 nếu thiếu bằng chứng định lượng.",
        f"Có tiêu chí &lt; 3: làm lại bước liên quan, tối đa 2 vòng; vẫn &lt; 3 thì dừng, ghi lý do, chuyển {st['pic']}.",
        f"Human gate: {s['gate']}",
        f"Hoàn tất: ghi output vào SoT ({s['out']}) và cập nhật 0-Summary.",
    ]
    tpl = table(["Trường", "Mô tả / format", "Ví dụ"], [(f"<b>{E(a)}</b>", E(b), f"<i>{E(c)}</i>") for a, b, c in s["tpl"]])
    guide = "".join(f"<li><b>{E(t)}.</b> {E(d)}</li>" for t, d in s["steps"])
    mis = "".join(f"<li>{E(m)}</li>" for m in s["mistakes"])
    rub = table(["Tiêu chí", "1 – Yếu", "3 – Đạt", "5 – Great"],
                [(f"<b>{E(c)}</b><br><span class='muted'>Kiểm: {E(k)}</span>", E(a), E(b), f"<span class='great'>{E(g)}</span>") for c, k, a, b, g in s["rubric"]])
    res = ""
    for key in s["res"]:
        name, typ, url, learn = R[key]
        res += f'<li><a href="{E(url)}" target="_blank" rel="noopener">{E(name)}</a> <span class="tag">{E(typ)}</span> – {E(learn)}</li>'
    return f"""
<details class="step" id="{slug(s)}">
<summary><span class="sid">{E(s['id'])}</span><span class="sname">{E(s['name'])}</span><span class="sq">{E(s['q'])}</span></summary>
<div class="body">
<p class="muted"><a href="{BLOB}{gen_md.STEP_PATH[s['id']]}">Mở bản markdown</a> · <a href="{RAW + ('templates/ai-companion.xlsx' if st['num'] == 'AI' else 'library/' + fslug(st))}">{'AI Companion (.xlsx)' if st['num'] == 'AI' else 'worksheet stage'}</a></p>
<div class="concl"><b>Kết luận cần chốt (format):</b> {E(s['concl'])}{('<br><span class="muted"><b>Ví dụ:</b> ' + E(extras.CONCL_EX[s['id']]) + '</span>') if s['id'] in extras.CONCL_EX else ''}</div>
<dl class="meta">
<dt>Why</dt><dd>{E(s['why'])}</dd>
<dt>Khi nào dùng</dt><dd>{E(s['when'])}</dd>
<dt>Input (SoT)</dt><dd>{E(s['inp'])}</dd>
<dt>Output (SoT)</dt><dd>{E(s['out'])}</dd>
<dt>Timebox</dt><dd>{E(s['timebox'])}</dd>
<dt>Làm cùng</dt><dd>{E(extras.COLLAB.get(s['id'], '–'))}</dd>
<dt>Thuật ngữ</dt><dd>{' · '.join('<abbr title="' + E(d) + '">' + E(t) + '</abbr>' for t, d in extras.terms_in(s)) or '–'}</dd>
</dl>
<h4>A. Template output</h4>{tpl}
<h4>B. Guide – làm từng bước</h4><ol>{guide}</ol>
<p class="warn">⚠️ Lỗi hay gặp</p><ul>{mis}</ul>
<h4>C. Eval – chấm 1–5</h4>
<p class="muted">2 và 4 là mức giữa. PASS khi điểm TB ≥ 3.5 và không tiêu chí nào &lt; 3.</p>{rub}
<h4>D. Resources</h4><ul class="res">{res}</ul>
<h4>E. Agent mode</h4><ol class="agent">{''.join(f'<li>{a if "&lt;" in a else E(a)}</li>' for a in agent)}</ol>
</div></details>"""


gloss_html = "<section id='glossary'><h2>Glossary</h2><p class='muted'>Rê chuột lên thuật ngữ trong từng step để xem nghĩa.</p><div class='tw'><table><thead><tr><th>Thuật ngữ</th><th>Nghĩa</th></tr></thead><tbody>" + "".join(f"<tr><td><b>{E(t)}</b></td><td>{E(d)}</td></tr>" for t, d in sorted(extras.GLOSSARY, key=lambda x: x[0].lower())) + "</tbody></table></div></section>"
ai_html += "<h3>5 tab</h3>" + "".join(step_html(AI.STAGE, x) for x in AI.STAGE["steps"]) + "</section>"
nav = "".join(f'<a href="#stage{st["num"]}">{st["num"]}. {E(st["name"])}</a>' for st in stages)
cards = ""
for st in stages:
    fn = f'{st["num"]}-{st["name"]}.xlsx'
    rows = "".join(f'<li><a href="#{slug(s)}">{E(s["id"])} {E(s["name"])}</a></li>' for s in st["steps"])
    cards += f"""<a class="card" href="#stage{st['num']}"><div class="cn">{st['num']}</div><div><b>{E(st['name'])}</b><br><span class="muted">{E(st['desc'])}</span><br><span class="tag">{E(st['output'])}</span> <span class="tag">{E(st['pic'])}</span> <span class="tag">{E(st['freq'])}</span></div></a>"""
sections = "<h2 id='library' style='margin-top:56px'>Thư viện step (tra cứu & đào tạo)</h2><p class='muted'>Toàn bộ 47 step theo stage. Template ở trên đã chứa sẵn các step cần dùng.</p>"
LAYER_OF = {n: L for L, ns in LAYER_STAGE.items() for n in ns}
for st in stages:
    if st["num"] in (1, 3, 6):
        sections += f"<h3 class='layerh'>{LAYER_OF[st['num']].upper()}</h3>"
    fn = f'{st["num"]}-{st["name"]}.xlsx'
    sections += f"""
<section id="stage{st['num']}">
<div class="sh"><div class="cn big">{st['num']}</div><div><h2>{E(st['name'])}</h2><p>{E(st['desc'])}</p>
<p><b>Output:</b> {E(st['output'])} · <b>PIC:</b> {E(st['pic'])} · <b>Tần suất:</b> {E(st['freq'])}</p>
<p class="stageq">🎯 {E(st['stage_q'])}</p>
<a class="btn" href="{RAW}library/{fslug(st)}">⬇ Tải worksheet (.xlsx)</a></div></div>
{''.join(step_html(st, s) for s in st['steps'])}
</section>"""

total = sum(len(st["steps"]) for st in stages)
page = f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>PM Pack – Product Development Playbook</title>
<style>
:root{{--bg:#fafaf9;--fg:#1c1917;--mut:#78716c;--line:#e7e5e4;--acc:#1d4ed8;--soft:#eff6ff;--y:#fef9c3;--g:#ecfdf5}}
*{{box-sizing:border-box}}body{{margin:0;font:15px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif;background:var(--bg);color:var(--fg)}}
header{{background:#111827;color:#fff;padding:48px 24px 36px}}header .in,main{{max-width:1080px;margin:0 auto}}
header h1{{margin:0 0 8px;font-size:34px;letter-spacing:-.5px}}header p{{margin:4px 0;color:#d1d5db;max-width:760px}}
nav{{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line);overflow-x:auto;white-space:nowrap}}
nav .in{{max-width:1080px;margin:0 auto;padding:0 16px}}nav a{{display:inline-block;padding:12px 10px;color:var(--fg);text-decoration:none;font-size:14px}}nav a:hover{{color:var(--acc)}}
main{{padding:24px}}h2{{margin:0;font-size:24px}}h3{{margin-top:32px}}h4{{margin:22px 0 8px;font-size:15px;color:#1e3a8a}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:12px}}
.card{{display:flex;gap:14px;padding:16px;border:1px solid var(--line);border-radius:10px;background:#fff;color:inherit;text-decoration:none}}.card:hover{{border-color:var(--acc)}}
.cn{{flex:none;width:34px;height:34px;border-radius:8px;background:var(--soft);color:var(--acc);display:flex;align-items:center;justify-content:center;font-weight:700}}.cn.big{{width:52px;height:52px;font-size:22px}}
.how{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}}.box{{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px 20px}}
section{{margin-top:56px;scroll-margin-top:56px}}.sh{{display:flex;gap:16px;margin-bottom:16px}}.sh p{{margin:4px 0}}
.stageq{{font-weight:600}}.ghost{{background:#fff!important;color:var(--acc)!important;border:1px solid var(--acc)}}pre{{background:#111827;color:#e5e7eb;padding:14px 18px;border-radius:10px;overflow-x:auto}}code{{font-family:ui-monospace,Menlo,monospace;font-size:13px}}abbr{{text-decoration:underline dotted;cursor:help}}.btn+.btn{{margin-left:6px}}a.btn.sm{{padding:4px 10px;margin:0;font-size:13px}}.grid3{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px;margin:12px 0 8px}}.layer{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:18px}}.layer p{{min-height:84px}}.lh{{font-weight:800;letter-spacing:1px;color:var(--acc)}}.layerh{{margin-top:48px;letter-spacing:2px;color:var(--acc);border-bottom:2px solid var(--acc);padding-bottom:4px}}.btn{{display:inline-block;margin-top:8px;padding:8px 14px;background:var(--acc);color:#fff;border-radius:8px;text-decoration:none;font-size:14px}}
details.step{{background:#fff;border:1px solid var(--line);border-radius:10px;margin:10px 0;scroll-margin-top:56px}}
summary{{cursor:pointer;padding:14px 16px;display:grid;grid-template-columns:52px 260px 1fr;gap:10px;align-items:baseline;list-style:none}}summary::-webkit-details-marker{{display:none}}
.sid{{font-weight:700;color:var(--acc)}}.sname{{font-weight:600}}.sq{{color:var(--mut)}}
details[open] summary{{border-bottom:1px solid var(--line);background:var(--soft);border-radius:10px 10px 0 0}}
.body{{padding:6px 20px 20px}}.concl{{background:var(--y);padding:10px 14px;border-radius:8px;margin-top:12px}}
dl.meta{{display:grid;grid-template-columns:140px 1fr;gap:4px 12px;margin:14px 0}}dt{{font-weight:600;color:var(--mut)}}dd{{margin:0}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:14px}}th,td{{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}}th{{background:#f5f5f4}}
.great{{background:var(--g);display:block}}.muted{{color:var(--mut);font-size:13px}}.warn{{font-weight:600;color:#b45309;margin-bottom:0}}
.tag{{display:inline-block;font-size:12px;background:#f5f5f4;border:1px solid var(--line);border-radius:999px;padding:0 8px;color:#57534e}}
ol.agent li,.res li{{margin:4px 0}}a{{color:var(--acc)}}footer{{color:var(--mut);font-size:13px;text-align:center;padding:40px 20px}}
@media(max-width:720px){{summary{{grid-template-columns:44px 1fr}}.sq{{grid-column:1/-1}}dl.meta{{grid-template-columns:1fr}}}}
</style></head><body>
<header><div class="in"><h1>PM Pack</h1><p style="font-size:18px;color:#fff;margin-top:-4px">Product Development Playbook</p>
<p>3 tầng: Strategy · Development · Operation. 7 stage · {total} step. Mỗi step có Câu hỏi cần chốt, Template, Guide, Eval 1–5, Resources và Agent mode.</p>
<p>Dùng để junior PO học dần, và để AI agent tự làm, tự kiểm.</p></div></header>
<nav><div class="in"><a href="#start">3 tầng</a><a href="#claude">Dùng với Claude</a><a href="#ai">AI Companion</a><a href="#cadence">Operating Cadence</a><a href="#sot">Source Config</a><a href="#how">Cách dùng</a><a href="#glossary">Glossary</a><a href="#library">Thư viện</a>{nav}</div></nav>
<main>
{layers_html}
{claude_html}
{ai_html}
<h3 id="how">Cách dùng</h3>
<div class="how">
<div class="box"><b>Junior PO</b><ol>
<li>Chọn tầng &amp; template ở bảng "Chọn đúng chỗ". Mỗi việc copy 1 template.</li>
<li>Mới làm lần đầu: xem <a href='{TREE}work/_example'>việc mẫu đã điền đầy đủ</a> trước. Gặp thuật ngữ lạ: xem <a href='#glossary'>Glossary</a>.</li>
<li>Làm theo sheet Checklist; mỗi dòng mở tab step, điền Template (ô vàng), mỗi số có nguồn.</li>
<li>Viết Kết luận 1–3 câu ở đầu tab.</li>
<li>Tự chấm Eval, gửi reviewer chấm. Chưa PASS thì sửa theo mô tả mức 1/3/5.</li></ol></div>
<div class="box"><b>AI Agent</b><ol>
<li>Làm theo mục Agent mode của từng step.</li>
<li>Mọi điểm tự chấm phải có bằng chứng; không có bằng chứng thì tối đa 3.</li>
<li>Dừng ở human gate: Go/No-go, sign-off Risk/Legal, cam kết với stakeholder, liên hệ user.</li></ol></div>
<div class="box"><b>Thang điểm</b><ul>
<li><b>1 – Yếu:</b> thiếu, sai hoặc không có bằng chứng.</li>
<li><b>3 – Đạt:</b> đủ để ra quyết định, có bằng chứng cơ bản.</li>
<li><b>5 – Great:</b> sắc, định lượng, người khác dùng lại được ngay.</li>
<li><b>PASS:</b> TB ≥ 3.5 và không tiêu chí nào &lt; 3.</li></ul></div>
</div>
{cadence_html}
{sot_html}
{gloss_html}
{sections}
</main><footer>PM Pack · <a href='{REPO}'>GitHub</a> · Worksheet .xlsx import được vào Google Sheets / Excel / Lark Sheets.</footer>
</body></html>"""
open(f"{OUT}/index.html", "w").write(page)
open(f"{OUT}/.nojekyll", "w").write("")
print("ok", total)
