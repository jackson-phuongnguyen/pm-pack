"""Sinh bản markdown (agent-readable) cho playbook, templates, operation. Chạy trong src/, ghi ra thư mục gốc repo."""
import importlib, os, re, shutil
from res import R
import checklist, loops, cadence, sot, extras, ai
R.update(ai.AIR)

ROOT = ".."
stages = [importlib.import_module(f"stage{i}").STAGE for i in range(1, 8)]
LAYER = {1: "strategy", 2: "strategy", 3: "development", 4: "development", 5: "development", 6: "operation", 7: "operation", "AI": "AI Companion"}


def slug(x):
    x = x.lower().replace("đ", "d")
    import unicodedata
    x = "".join(c for c in unicodedata.normalize("NFD", x) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", x).strip("-")


def stage_dir(st):
    return f"{st['num']}-{slug(st['name'])}"


def step_file(s):
    return f"{s['id']}-{slug(s['name'])}.md"


STEP_PATH = {}
for st in stages:
    for s in st["steps"]:
        STEP_PATH[s["id"]] = f"playbook/{stage_dir(st)}/{step_file(s)}"
for s in ai.STAGE["steps"]:
    STEP_PATH[s["id"]] = f"playbook/ai/{s['id'].lower()}-{slug(s['name'])}.md"


def esc(t):
    return str(t).replace("|", "\\|").replace("\n", " ")


def tpl_md(s):
    vert, groups = extras.layout(s)
    o = []
    def v():
        if not vert:
            return []
        x = ["| # | Trường | Mô tả / format | Ví dụ |", "|---|---|---|---|"]
        x += [f"| {i+1} | **{esc(s['tpl'][i][0])}** | {esc(s['tpl'][i][1])} | _{esc(s['tpl'][i][2])}_ |" for i in vert]
        return x + [""]
    def g():
        x = []
        for grp in groups:
            x += ["Bảng – mỗi dòng 1 mục:", "", "| # | " + " | ".join(esc(s["tpl"][i][0]) for i in grp) + " |", "|---|" + "---|" * len(grp),
                  "| _ví dụ_ | " + " | ".join("_" + esc(s["tpl"][i][2]) + "_" for i in grp) + " |", ""]
            x += [f"- **{s['tpl'][i][0]}:** {s['tpl'][i][1]}" for i in grp] + [""]
        return x
    o += (g() + v()) if groups and groups[0][0] == 0 else (v() + g())
    return o


def skeleton(s):
    vert, groups = extras.layout(s)
    o = [f"# {s['id']} · {s['name']} – <tên việc>", "", "## Kết luận", "", "<1–3 câu, có số liệu>", "", "## Template", ""]
    def v():
        x = []
        for i in vert:
            x += [f"### {s['tpl'][i][0]}", "<điền> — nguồn: <link / người / ngày>", ""]
        return x
    def g():
        x = []
        for grp in groups:
            x += ["| # | " + " | ".join(s["tpl"][i][0] for i in grp) + " |", "|---|" + "---|" * len(grp)]
            x += ["| " + str(k) + " |" + " |" * len(grp) for k in (1, 2, 3)] + [""]
        return x
    o += (g() + v()) if groups and groups[0][0] == 0 else (v() + g())
    o += ["## Eval (tự chấm)", "", "| Tiêu chí | Điểm 1–5 | Bằng chứng |", "|---|---|---|"]
    o += [f"| {c} |  |  |" for c, *_ in s["rubric"]]
    o += ["", "Điểm TB: __ · Thấp nhất: __ · PASS / CHƯA ĐẠT", "", "## Việc cần PO quyết", "", "- "]
    return "\n".join(o)


def step_md(st, s):
    o = [f"# {s['id']} · {s['name']}", "",
         (f"> **Tầng:** {LAYER[st['num']].title()} · **Stage:** {st['num']}. {st['name']} · **Output:** {st['output']} · **PIC:** {st['pic']} · **Timebox:** {s['timebox']}" if st['num'] != 'AI' else f"> 🤖 **AI Companion** – đọc [tổng quan](README.md) trước · **PIC:** {st['pic']} · **Timebox:** {s['timebox']}")
         + (f" · **Làm cùng:** {extras.COLLAB[s['id']]}" if s['id'] in extras.COLLAB else ""), "",
         "## 🎯 Câu hỏi cần chốt", "", f"**{s['q']}**", "",
         "## ✅ Kết luận", "", f"_Format:_ {s['concl']}", ""]
    if s["id"] in extras.CONCL_EX:
        o += [f"_Ví dụ:_ {extras.CONCL_EX[s['id']]}", ""]
    o += ["## Bối cảnh", "",
          f"- **Why:** {s['why']}", f"- **Khi nào dùng:** {s['when']}",
          f"- **Input (đọc từ SoT):** {s['inp']} – vị trí thật: [`operation/source-config.md`](../../operation/source-config.md)",
          f"- **Output (ghi vào SoT):** {s['out']}", ""]
    if s.get("lookup"):
        o += ["## Bảng tra cứu theo loại AI", "", "| Khái niệm | Ranking | Prediction | Generation | Agent |", "|---|---|---|---|---|"]
        o += ["| **" + esc(row[0]) + "** | " + " | ".join(esc(x) for x in row[1:]) + " |" for row in s["lookup"]] + [""]
    terms = extras.terms_in(s)
    if terms:
        o += ["<details><summary><b>Thuật ngữ trong step này</b></summary>", ""] + [f"- **{t}:** {d}" for t, d in terms] + ["", "</details>", ""]
    o += ["## A. Template output", ""] + tpl_md(s)
    o += ["<details><summary><b>Khung output – copy vào file của bạn để điền</b></summary>", "", "```markdown", skeleton(s), "```", "", "</details>", ""]
    o += ["## B. Guide – làm từng bước", ""]
    o += [f"{i}. **{t}.** {d}" for i, (t, d) in enumerate(s["steps"], 1)]
    o += ["", "**⚠️ Lỗi hay gặp**", ""] + [f"- {m}" for m in s["mistakes"]]
    o += ["", "## C. Eval – chấm 1–5 (5 = Great)", "",
          "2 và 4 là mức giữa. **PASS** khi điểm TB ≥ 3.5 và không tiêu chí nào < 3. Bằng chứng phải nằm ngay trong output (link, ảnh chụp, hoặc ghi người + ngày).", "",
          "| # | Tiêu chí (cách kiểm) | 1 – Yếu | 3 – Đạt | 5 – Great |", "|---|---|---|---|---|"]
    o += [f"| {i} | **{esc(c)}** – kiểm: {esc(k)} | {esc(a)} | {esc(b)} | {esc(g)} |" for i, (c, k, a, b, g) in enumerate(s["rubric"], 1)]
    o += ["", "## D. Resources", ""]
    for key in s["res"]:
        name, typ, url, learn = R[key]
        o.append(f"- [{name}]({url}) · _{typ}_ – {learn}")
    o += ["", "<details><summary><b>E. Agent mode</b> (dành cho AI agent)</summary>", "",
          f"1. Đọc input từ SoT: {s['inp']} (vị trí thật xem `operation/source-config.md`). Thiếu dữ liệu → ghi `N/A – cần <data> từ <nguồn>`, không ước đoán.",
          "2. Làm lần lượt các bước mục B; điền mục A theo khung output, mỗi trường ghi nguồn.",
          f"3. Viết Kết luận theo format: {s['concl']}",
          "4. Tự chấm mục C, mỗi tiêu chí 1 điểm + 1 dòng bằng chứng. Không cho 5 nếu thiếu bằng chứng định lượng.",
          f"5. Tiêu chí < 3 → làm lại bước liên quan, tối đa 2 vòng; vẫn < 3 → dừng, ghi lý do, chuyển {st['pic']}.",
          f"6. **Human gate:** {s['gate']}",
          f"7. Hoàn tất: ghi output vào SoT ({s['out']}) và cập nhật trạng thái trong checklist của việc.", "", "</details>", ""]
    return "\n".join(o)

def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(text)


# 1) playbook
shutil.rmtree(os.path.join(ROOT, "playbook"), ignore_errors=True)
idx = ["# Playbook – 47 step", "", "Bản markdown cho người & agent đọc. Mỗi file: Câu hỏi cần chốt, Kết luận, Template, Guide, Eval, Resources, Agent mode.", ""]
for layer, nums in [("Strategy", [1, 2]), ("Development", [3, 4, 5]), ("Operation", [6, 7])]:
    idx += [f"## {layer}", ""]
    for st in stages:
        if st["num"] not in nums:
            continue
        idx += [f"### {st['num']}. {st['name']}", f"_{st['desc']}_ · Output: {st['output']} · PIC: {st['pic']}", ""]
        for s in st["steps"]:
            write(STEP_PATH[s["id"]], step_md(st, s))
            idx.append(f"- [{s['id']} {s['name']}]({stage_dir(st)}/{step_file(s)}) – {s['q']}")
        idx.append("")
idx += ["## AI Companion", "", "Đi kèm mọi việc có AI / ML – [đọc tổng quan](ai/README.md)", ""]
idx += [f"- [{s['id']} {s['name']}](ai/{STEP_PATH[s['id']].split('/')[-1]}) – {s['q']}" for s in ai.STAGE["steps"]] + [""]
idx += ["---", "", "Thuật ngữ: [GLOSSARY.md](GLOSSARY.md) · Việc mẫu đã điền đầy đủ: [`work/_example/`](../work/_example/README.md)"]
write("playbook/README.md", "\n".join(idx))
gl = ["# Glossary", "", "Thuật ngữ dùng trong playbook. Mỗi file step cũng có mục *Thuật ngữ trong step này*.", "", "| Thuật ngữ | Nghĩa |", "|---|---|"]
gl += [f"| **{t}** | {esc(d)} |" for t, d in sorted(extras.GLOSSARY, key=lambda x: x[0].lower())]
write("playbook/GLOSSARY.md", "\n".join(gl))

# 1b) AI Companion – playbook/ai/
def _ai_overview():
    o = ["# AI Companion – đọc trước khi bắt đầu", "",
         "Đi kèm **mọi việc có AI / ML** (Ranking, Prediction, Generation, Agent). Owner: DS / ML lead. File sống lâu hơn feature: giữ eval set và Eval Log; nhiều feature dùng chung 1 model thì dùng chung 1 AI Companion.", "",
         "## 4 câu hỏi của mọi sản phẩm AI (làm theo thứ tự)", "",
         "1. **Output tốt là gì?** – định nghĩa chất lượng & metric → [AI-1](" + STEP_PATH["AI-1"].split("/")[-1] + ")",
         "2. **Đo được trước khi ra mắt không?** – eval set & baseline → [AI-2](" + STEP_PATH["AI-2"].split("/")[-1] + "), [AI-3](" + STEP_PATH["AI-3"].split("/")[-1] + ")",
         "3. **Ngoài đời có tốt thật không?** – ra mắt an toàn & A/B → [AI-4](" + STEP_PATH["AI-4"].split("/")[-1] + ") + Experiment Design ở template chính",
         "4. **Giữ được chất lượng không?** – monitoring & cập nhật eval set → Operation: Daily Pulse, Weekly Review", "",
         "Thiết kế hệ thống (harness, data, memory, context, ngân sách, fallback): [AI-S](" + STEP_PATH["AI-S"].split("/")[-1] + ")", "",
         "## 4 loại AI (MECE – theo output cuối user nhận)", "", "| Loại | Output | Ví dụ | Offline metric tiêu biểu |", "|---|---|---|---|"]
    o += [f"| **{a}** | {b} | {c} | {d} |" for a, b, c, d in ai.CLASSIFY]
    o += ["", ai.CLASSIFY_RULE, "", "**Mức tự chủ** (trục phụ): " + " → ".join(ai.AUTONOMY) + ". Tự chủ càng cao, AI-4 càng phải chặt.", "",
          "## Khung 5 khâu", "", "Mọi hệ thống AI đều đi qua 5 khâu. Ranking, Prediction (và phần lớn Generation) chạy **pipeline cố định 1 lượt**; Agent **lặp nhiều vòng** và để model tự quyết bước tiếp theo.", "",
          "| Khâu | Câu hỏi | Ranking | Prediction | Generation | Agent |", "|---|---|---|---|---|---|"]
    o += [f"| **{k}** | {q} | {a} | {b} | {c} | {d} |" for k, q, a, b, c, d in ai.PIPELINE]
    o += ["", "**Phần xuyên suốt**", ""] + [f"- **{k}:** {d}" for k, d in ai.CROSS]
    o += ["", "## Áp dụng theo loại việc", "", "| Tab | New Feature | Small Improvement | Bug | Strategy | Incident |", "|---|---|---|---|---|---|"]
    for s in ai.STAGE["steps"]:
        a = ai.APPLY[s["id"]]
        o.append(f"| [{s['id']} {s['name']}]({STEP_PATH[s['id']].split('/')[-1]}) | " + " | ".join(esc(a[w]) for w in ["New Feature", "Small Improvement", "Bug", "Strategy", "Incident"]) + " |")
    o += ["", "**Phân loại lỗi AI:** chất lượng tụt so với lần đã ĐẠT cổng → **Bug** · chưa bao giờ đạt kỳ vọng → **Small Improvement / New Feature** · có hại, lộ dữ liệu, tụt diện rộng ngay lúc này → **Incident**.", "",
          "## RACI", "", "| Vai trò | Phụ trách | RACI |", "|---|---|---|"] + [f"| {a} | {b} | {c} |" for a, b, c in ai.RACI]
    o += ["", "## Vòng lặp eval set", "", "Weekly Review lấy mẫu output / trace → tìm ca lỗi → thêm vào eval set (AI-2) → mở Bug AI hoặc Small Improvement → qua cổng AI-3 → release → Daily Pulse theo dõi. Mỗi vòng eval set lớn thêm – tài sản quan trọng nhất của sản phẩm AI.", "",
          "## Thư viện tài liệu", ""] + [f"- [{n}]({u}) · _{t}_ – {l}" for n, t, u, l in ai.AIR.values()]
    o += ["", "Checklist & Eval Log để điền: [`templates/ai-companion.md`](../../templates/ai-companion.md) · bản sheet: `templates/ai-companion.xlsx`"]
    return "\n".join(o)


write("playbook/ai/README.md", _ai_overview())
for s in ai.STAGE["steps"]:
    write(STEP_PATH[s["id"]], step_md(ai.STAGE, s))

# 2) templates md (checklist)
TPL_PATH = {}
for t in checklist.TYPES:
    name = slug(t["name"])
    TPL_PATH[t["tab"]] = f"templates/{name}.md"
    o = [f"# {t['layer']} · {t['name']} – Checklist", "",
         f"- **Dùng khi:** {t['when']}", f"- **Timeline:** {t['timeline']}", f"- **Xong khi:** {t['final']}", "",
         "| Thông tin | |", "|---|---|", "| Tên việc | |", "| PO | |", "| Ngày bắt đầu | |",
         "| Đụng tiền / dữ liệu cá nhân / khuyến mãi? | Có / Không |", "| Có dùng AI / ML không? (Ranking, Prediction, Generation, Agent) | Có / Không |", "| AI Companion (nếu có AI) | `ai/README.md` trong thư mục việc |", "",
         "Trạng thái: `[ ]` chưa làm · `[~]` đang làm · `[x]` xong · `[-]` bỏ qua (ghi lý do). Mới làm lần đầu? Xem việc mẫu đã điền đầy đủ: [`work/_example/`](../work/_example/README.md).", "",
         "## Checklist", ""]
    o += ["| # | Trạng thái | Step | Việc cần làm | Làm cùng | Timebox | Hướng dẫn | Eval |", "|---|---|---|---|---|---|---|---|"]
    for n, (sid, task, done, kind) in enumerate(t["rows"], 1):
        s = checklist.STEP[sid]
        tag = {"risk": " ⚠️ bắt buộc nếu đụng tiền / dữ liệu / khuyến mãi", "opt": " _(tuỳ chọn)_",
               "ai": " 🤖 bắt buộc nếu dùng AI → `ai-companion`", "ai-opt": " 🤖 nếu dùng AI _(tuỳ chọn)_ → `ai-companion`"}.get(kind, "")
        o.append(f"| {n} | [ ] | **{(s['id'] + ' · ') if sid.startswith('AI-') else ''}{s['name']}**{tag} | {esc(task or s['q'])} | {extras.COLLAB.get(sid, '–')} | {esc(s['timebox'])} | [{s['id']}](../{STEP_PATH[sid]}) |  |")
    o += ["", "Output mỗi step: `<id>-<tên>.md` trong thư mục việc – dùng **Khung output** ở cuối mục A của file hướng dẫn. Tiêu chí \"xong\" nằm ở mục C (Eval) của từng step.", ""]
    o += ["Dòng 🤖 là **cổng AI**: làm trong AI Companion (`templates/ai-companion.md`, output lưu ở `ai/` của thư mục việc). Không dùng AI → đánh `[-]` các dòng 🤖.", ""]
    o += ["---", "", "Không có bước Monitor / Engage: theo dõi, readout, post-launch review và báo stakeholder chạy tự động ở tầng Operation (`operation/`)."]
    write(TPL_PATH[t["tab"]], "\n".join(o))

aic = ["# AI Companion – Checklist", "", "> Copy vào thư mục việc thành `ai/README.md`. Owner: DS / ML lead. Đọc [`playbook/ai/README.md`](../playbook/ai/README.md) trước.", "",
       "| Thông tin | |", "|---|---|", "| Feature / thư mục việc | |", "| Loại AI (chính) | Ranking / Prediction / Generation / Agent – theo output cuối |", "| Mức tự chủ | Gợi ý – người quyết / Tự động 1 bước / Tự động nhiều bước |", "| Loại việc hiện tại | New Feature / Small Improvement / Bug / Strategy / Incident |",
       "| Model / component | |", "| DS / ML owner | |", "| PO | |", "",
       "## Các cổng", "", "Mức áp dụng xem cột theo loại việc hiện tại. Output lưu cùng thư mục `ai/`: `<id>-<tên>.md`.", "",
       "| # | Trạng thái | Tab | Câu hỏi cần chốt | New Feature | Small Improvement | Bug | Strategy | Incident | Hướng dẫn | Eval |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for i, s in enumerate(ai.STAGE["steps"], 1):
    a = ai.APPLY[s["id"]]
    aic.append(f"| {i} | [ ] | **{s['id']} {s['name']}** | {esc(s['q'])} | " + " | ".join(esc(a[w]) for w in ["New Feature", "Small Improvement", "Bug", "Strategy", "Incident"]) + f" | [{s['id']}](../{STEP_PATH[s['id']]}) |  |")
aic += ["", "## Checklist chi tiết", "", "Giữ lại dòng khớp **Loại AI** và **Loại việc** của bạn (`/pm-start` tự lọc). \"TỰ ĐỘNG\" = áp khi mức tự chủ khác \"Gợi ý\".", "",
        "| # | Trạng thái | Cổng | Việc | Loại AI | Loại việc |", "|---|---|---|---|---|---|"]
aic += [f"| {i} | [ ] | {gt} | {esc(t)} | {ty} | {', '.join(w)} |" for i, (gt, t, ty, w) in enumerate(ai.ITEMS, 1)]
aic += ["", "## Eval Log", "", "Mỗi lần chạy cổng AI-3 (hoặc `/pm-ai-eval`) thêm 1 dòng. Chỉ so các dòng cùng *Eval set version*.", "",
        "| " + " | ".join(ai.EVAL_LOG_COLS) + " |", "|" + "---|" * len(ai.EVAL_LOG_COLS), "| _" + "_ | _".join(ai.EVAL_LOG_EX) + "_ |"]
write("templates/ai-companion.md", "\n".join(aic))

# 3) operation md
shutil.rmtree(os.path.join(ROOT, "operation", "prompts"), ignore_errors=True)
op = ["# Operation – 5 loop chạy nền", "",
      "Agent chuẩn bị (gom, so ngưỡng, soạn); owner quyết ở human gate. Mỗi lần chạy ghi 1 dòng vào `operation/operation-log.xlsx` (tab theo loop).", "",
      "| # | Loop | Nhịp / trigger | Input | Output | Informed people | Informed channel | Owner | Prompt |", "|---|---|---|---|---|---|---|---|---|"]
for k, L in enumerate(loops.LOOPS, 1):
    p = f"prompts/{k}-{slug(L['key'])}.md"
    write(f"operation/{p}", f"# Loop {k} · {L['key']}\n\n```text\n{loops.prompt(L)}\n```\n")
    op.append(f"| {k} | **{L['key']}** | {L['cadence']} · {esc(L['trigger'])} | {esc(', '.join(L['input']))} | tab `{L['tab']}` + {cadence.WRITES[L['key']]} | {esc(L['people'])} | {esc(L['channel'])} | {L['owner']} | [prompt]({p}) |")
op += ["", "## Human gate & escalate", ""]
for L in loops.LOOPS:
    op.append(f"- **{L['key']}** – gate: {L['gate']} · escalate: {L['escalate']} · SLA: {L['sla']} · thời gian owner: {L['owner_time']}")
op += ["", "## Informed matrix", "", "| Stakeholder | Nhận gì | Từ loop | Tần suất |", "|---|---|---|---|"]
op += [f"| {a} | {esc(b)} | {esc(c)} | {esc(d)} |" for a, b, c, d, _ in cadence.INFORMED]
op += ["", "Nguồn dữ liệu: [`source-config.md`](source-config.md)"]
write("operation/README.md", "\n".join(op))

sc = ["# Source Config", "",
      "Mỗi loại thông tin chỉ có 1 nơi lưu. **Claude đọc file này để biết lấy dữ liệu ở đâu** – điền cột Tool, Link, Cách kết nối, Quyền agent, Owner khi setup.", "",
      "- Cách kết nối: `API` / `Connector (MCP)` / `Export định kỳ` / `Thủ công`",
      "- Quyền agent: `Read` / `Read-write` / `Không`",
      "- Dữ liệu nhạy cảm = Có → agent chỉ đọc bản đã ẩn danh, không ghi.", "",
      "| Nhóm | Source | Chứa gì | Tool | Link | Cách kết nối | Quyền agent | Nhạy cảm? | Owner | Loop đọc | Loop ghi |", "|---|---|---|---|---|---|---|---|---|---|---|"]
sc += [f"| {g} | **{n}** | {esc(w)} |  |  |  |  |  | {esc(o)} | {cadence.loops_using(n, 3)} | {cadence.loops_using(n, 5)} |" for g, n, w, o, f in sot.SOT]
if not os.path.exists(os.path.join(ROOT, "operation/source-config.md")):  # không ghi đè phần team đã điền
    write("operation/source-config.md", "\n".join(sc))
print("md ok")

# 4) README cho từng thư mục (để duyệt trên GitHub dễ hiểu)
_rows = ["| Template | Dùng khi | Timeline | Mở |", "|---|---|---|---|"]
for t in checklist.TYPES:
    n = slug(t["name"])
    _rows.append(f"| **{t['name']}** ({t['layer']}) | {esc(t['when'])} | {esc(t['timeline'])} | [Claude (.md)]({n}.md) · [Sheet (.xlsx)]({n}.xlsx) |")
_rows.append("| **AI Companion** (đi kèm) | Việc có AI / ML – Ranking, Prediction, Generation, Agent | Sống cùng model | [Claude (.md)](ai-companion.md) · [Sheet (.xlsx)](ai-companion.xlsx) |")
write("templates/README.md", "\n".join([
    "# Templates – mỗi việc 1 bản copy", "",
    "Chưa biết chọn template nào? Đi theo [cây quyết định](../README.md#chọn-đúng-template) ở trang chủ, hoặc gõ `/pm-start <mô tả việc>` trong Claude Code.", "",
    *_rows, "",
    "## Cách dùng", "",
    "- **Với Claude:** `/pm-start` tự copy `.md` vào `work/<ngày>-<tên>/README.md` và đánh dấu dòng không áp dụng.",
    "- **Trên sheet:** tải `.xlsx`, copy 1 file cho mỗi việc, làm theo tab **0-Checklist** (hoặc **0-AI Checklist**). Ô vàng là ô cần điền; mỗi dòng có link tới tab step chứa Template, Guide, Eval.",
    "- **AI Companion:** tab đầu chọn ① Loại AI · ② Loại việc · ③ Mức tự chủ → cột *Cần làm?* tự tính, dòng xám là không áp dụng.", "",
    "> File trong thư mục này sinh từ `src/` – đừng sửa tay, sửa `src/` rồi chạy `bash src/build.sh`."]))
_lib = ["# Library – 7 worksheet theo stage", "", "Toàn bộ 47 step, mỗi step 1 tab: Câu hỏi cần chốt · Template · Guide · Eval 1–5 · Resources · Agent mode. Dùng để **tra cứu và đào tạo**; khi làm việc thật thì dùng [`templates/`](../templates/README.md).", "",
        "| Tầng | Stage | Output | Số step | File | Đọc dạng markdown |", "|---|---|---|---|---|---|"]
for i in range(1, 8):
    st = importlib.import_module(f"stage{i}").STAGE
    fn = f"{st['num']}-{st['name']}"
    _lib.append(f"| {LAYER[st['num']].title()} | **{st['num']}. {st['name']}** | {esc(st['output'])} | {len(st['steps'])} | [{slug(fn)}.xlsx]({slug(fn)}.xlsx) | [playbook](../playbook/README.md) |")
_lib += ["", "> Sinh từ `src/` – đừng sửa tay."]
write("library/README.md", "\n".join(_lib))
if not os.path.exists(os.path.join(ROOT, "work", "README.md")):
    write("work/README.md", "\n".join([
        "# Work – việc đang làm", "", "Mỗi việc 1 thư mục `YYYY-MM-DD-<slug>/` (tạo bằng `/pm-start`):", "",
        "```", "work/2026-12-01-lo-trinh-hoc/", "├── README.md                  # checklist copy từ templates/, trạng thái từng step",
        "├── 3.1-problem-definition.md  # output từng step: Kết luận → Template đã điền → Eval tự chấm", "├── 3.4-solution-design.md", "└── ai/                        # chỉ khi có AI: README.md (AI Checklist + Eval Log), ai-1 … ai-4", "```", "",
        "Mẫu đã điền đầy đủ: [`_example/`](_example/README.md) (Small Improvement – nút đổi giờ nhắc học).", "",
        "> Thư mục này của team – build không ghi đè."]))
