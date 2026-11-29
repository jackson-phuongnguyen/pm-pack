import html, importlib, os, shutil, re
from res import R

E = html.escape
stages = [importlib.import_module(f"stage{i}").STAGE for i in range(1, 8)]
os.makedirs("site/files", exist_ok=True)
def fslug(st):
    return f'{st["num"]}-' + re.sub(r"[^a-z0-9]+", "-", st["name"].lower()).strip("-") + ".xlsx"
for st in stages:
    shutil.copy(f'out/{st["num"]}-{st["name"]}.xlsx', f"site/files/{fslug(st)}")
import sot, checklist
import templates
os.makedirs("site/files/templates", exist_ok=True)
for t in checklist.TYPES:
    shutil.copy(f"out/templates/{t['tab']}.xlsx", f"site/files/templates/{templates.SLUG[t['tab']]}.xlsx")
ck_rows = "".join(f"<tr><td>{i}</td><td>{E(q)}</td><td><b>{E(checklist.TYPES[k]['name'])}</b></td><td>{E(checklist.TYPES[k]['timeline'])}</td><td>{len(checklist.TYPES[k]['rows'])} việc</td><td><a class='btn sm' href='files/templates/{templates.SLUG[checklist.TYPES[k]['tab']]}.xlsx' download>⬇ Template</a></td></tr>" for i,(q,k) in enumerate(checklist.Q,1))
ck_html = f"""<section id="start"><div class="sh"><div class="cn big">★</div><div><h2>Bắt đầu từ đây: Template theo loại việc</h2>
<p>Chọn loại việc, tải đúng 1 template là đủ: sheet Checklist ở đầu, mỗi dòng bấm vào là tới tab step có đủ Template, Guide, Eval, Resources và Agent mode. Mỗi việc copy 1 file.</p></div></div>
<p><b>Chọn loại việc:</b> trả lời lần lượt, dừng ở câu "Có" đầu tiên.</p>
<div class="tw"><table><thead><tr><th>#</th><th>Câu hỏi</th><th>Loại việc</th><th>Timeline</th><th>Checklist</th><th>Tải</th></tr></thead><tbody>{ck_rows}</tbody></table></div>
<p class="warn">⚠️ Overlay: đụng tiền, dữ liệu cá nhân hoặc khuyến mãi thì bắt buộc thêm Risk &amp; Compliance Review.</p></section>"""
shutil.copy("out/0-Source of Truth Directory.xlsx", "site/files/0-source-of-truth-directory.xlsx")
sot_rows = "".join(f"<tr><td><span class='tag'>{E(g)}</td><td><b>{E(n)}</b></td><td>{E(w)}</td><td>{E(sot.uses(n,'out'))}</td><td>{E(sot.uses(n,'inp'))}</td><td>{E(o)}</td><td>{E(f)}</td></tr>" for g,n,w,o,f in sot.SOT)
sot_html = f"""<section id="sot"><div class="sh"><div class="cn big">0</div><div><h2>Source of Truth Directory</h2>
<p>Mỗi loại thông tin chỉ có 1 nơi lưu. Tải template, điền link và owner cho từng SoT.</p>
<a class="btn" href="files/0-source-of-truth-directory.xlsx" download>⬇ Tải template SoT (.xlsx)</a></div></div>
<div class="tw"><table><thead><tr><th>Nhóm</th><th>Source of Truth</th><th>Chứa gì</th><th>Ghi ở step</th><th>Đọc ở step</th><th>Owner</th><th>Cập nhật</th></tr></thead><tbody>{sot_rows}</tbody></table></div></section>"""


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
<div class="concl"><b>Kết luận cần chốt (format):</b> {E(s['concl'])}</div>
<dl class="meta">
<dt>Why</dt><dd>{E(s['why'])}</dd>
<dt>Khi nào dùng</dt><dd>{E(s['when'])}</dd>
<dt>Input (SoT)</dt><dd>{E(s['inp'])}</dd>
<dt>Output (SoT)</dt><dd>{E(s['out'])}</dd>
<dt>Timebox</dt><dd>{E(s['timebox'])}</dd>
</dl>
<h4>A. Template output</h4>{tpl}
<h4>B. Guide – làm từng bước</h4><ol>{guide}</ol>
<p class="warn">⚠️ Lỗi hay gặp</p><ul>{mis}</ul>
<h4>C. Eval – chấm 1–5</h4>
<p class="muted">2 và 4 là mức giữa. PASS khi điểm TB ≥ 3.5 và không tiêu chí nào &lt; 3.</p>{rub}
<h4>D. Resources</h4><ul class="res">{res}</ul>
<h4>E. Agent mode</h4><ol class="agent">{''.join(f'<li>{a if "&lt;" in a else E(a)}</li>' for a in agent)}</ol>
</div></details>"""


nav = "".join(f'<a href="#stage{st["num"]}">{st["num"]}. {E(st["name"])}</a>' for st in stages)
cards = ""
for st in stages:
    fn = f'{st["num"]}-{st["name"]}.xlsx'
    rows = "".join(f'<li><a href="#{slug(s)}">{E(s["id"])} {E(s["name"])}</a></li>' for s in st["steps"])
    cards += f"""<a class="card" href="#stage{st['num']}"><div class="cn">{st['num']}</div><div><b>{E(st['name'])}</b><br><span class="muted">{E(st['desc'])}</span><br><span class="tag">{E(st['output'])}</span> <span class="tag">{E(st['pic'])}</span> <span class="tag">{E(st['freq'])}</span></div></a>"""
sections = ""
for st in stages:
    fn = f'{st["num"]}-{st["name"]}.xlsx'
    sections += f"""
<section id="stage{st['num']}">
<div class="sh"><div class="cn big">{st['num']}</div><div><h2>{E(st['name'])}</h2><p>{E(st['desc'])}</p>
<p><b>Output:</b> {E(st['output'])} · <b>PIC:</b> {E(st['pic'])} · <b>Tần suất:</b> {E(st['freq'])}</p>
<p class="stageq">🎯 {E(st['stage_q'])}</p>
<a class="btn" href="files/{fslug(st)}" download>⬇ Tải worksheet (.xlsx)</a></div></div>
{''.join(step_html(st, s) for s in st['steps'])}
</section>"""

total = sum(len(st["steps"]) for st in stages)
page = f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Product Development Playbook</title>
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
.stageq{{font-weight:600}}a.btn.sm{{padding:4px 10px;margin:0;font-size:13px}}.btn{{display:inline-block;margin-top:8px;padding:8px 14px;background:var(--acc);color:#fff;border-radius:8px;text-decoration:none;font-size:14px}}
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
<header><div class="in"><h1>Product Development Playbook</h1>
<p>Quy trình phát triển sản phẩm 7 stage · {total} step. Mỗi step có Câu hỏi cần chốt, Template, Guide, Eval 1–5, Resources và Agent mode.</p>
<p>Dùng để junior PO học dần, và để AI agent tự làm, tự kiểm.</p></div></header>
<nav><div class="in"><a href="#start">Bắt đầu</a><a href="#how">Cách dùng</a><a href="#sot">Source of Truth</a>{nav}</div></nav>
<main>
{ck_html}
<h3>7 stage</h3>
<div class="grid">{cards}</div>
<h3 id="how">Cách dùng</h3>
<div class="how">
<div class="box"><b>Junior PO</b><ol>
<li>Chọn step theo tình huống đang gặp. Đọc Câu hỏi cần chốt trước.</li>
<li>Đọc Guide và Resources nếu chưa quen phương pháp.</li>
<li>Điền Template trong worksheet (ô vàng), mỗi số có nguồn.</li>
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
{sot_html}
{sections}
</main><footer>Product Development Playbook · Worksheet .xlsx import được vào Google Sheets / Excel / Lark Sheets.</footer>
</body></html>"""
open("site/index.html", "w").write(page)
open("site/.nojekyll", "w").write("")
print("ok", total)
