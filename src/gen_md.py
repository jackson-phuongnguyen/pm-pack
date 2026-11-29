"""Sinh bản markdown (agent-readable) cho playbook, templates, operation. Chạy trong src/, ghi ra thư mục gốc repo."""
import importlib, os, re, shutil
from res import R
import checklist, loops, cadence, sot

ROOT = ".."
stages = [importlib.import_module(f"stage{i}").STAGE for i in range(1, 8)]
LAYER = {1: "strategy", 2: "strategy", 3: "development", 4: "development", 5: "development", 6: "operation", 7: "operation"}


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


def esc(t):
    return str(t).replace("|", "\\|").replace("\n", " ")


def step_md(st, s):
    o = [f"# {s['id']} · {s['name']}", "",
         f"> **Tầng:** {LAYER[st['num']].title()} · **Stage:** {st['num']}. {st['name']} · **Output:** {st['output']} · **PIC:** {st['pic']} · **Timebox:** {s['timebox']}", "",
         "## 🎯 Câu hỏi cần chốt", "", f"**{s['q']}**", "",
         "## ✅ Kết luận", "", f"_Format:_ {s['concl']}", "", "> _(viết 1–3 câu, có số liệu)_", "",
         "## Bối cảnh", "",
         f"- **Why:** {s['why']}", f"- **Khi nào dùng:** {s['when']}",
         f"- **Input (đọc từ SoT):** {s['inp']}", f"- **Output (ghi vào SoT):** {s['out']}", "",
         "## A. Template output", "", "| # | Trường | Mô tả / format | Ví dụ | Điền |", "|---|---|---|---|---|"]
    o += [f"| {i} | **{esc(a)}** | {esc(b)} | _{esc(c)}_ |  |" for i, (a, b, c) in enumerate(s["tpl"], 1)]
    o += ["", "## B. Guide – làm từng bước", ""]
    o += [f"{i}. **{t}.** {d}" for i, (t, d) in enumerate(s["steps"], 1)]
    o += ["", "**⚠️ Lỗi hay gặp**", ""] + [f"- {m}" for m in s["mistakes"]]
    o += ["", "## C. Eval – chấm 1–5 (5 = Great)", "",
          "2 và 4 là mức giữa. **PASS** khi điểm TB ≥ 3.5 và không tiêu chí nào < 3. Mỗi điểm phải kèm bằng chứng.", "",
          "| # | Tiêu chí (cách kiểm) | 1 – Yếu | 3 – Đạt | 5 – Great | Tự chấm | Reviewer | Bằng chứng |", "|---|---|---|---|---|---|---|---|"]
    o += [f"| {i} | **{esc(c)}** – kiểm: {esc(k)} | {esc(a)} | {esc(b)} | {esc(g)} |  |  |  |" for i, (c, k, a, b, g) in enumerate(s["rubric"], 1)]
    o += ["", "## D. Resources", ""]
    for key in s["res"]:
        name, typ, url, learn = R[key]
        o.append(f"- [{name}]({url}) · _{typ}_ – {learn}")
    o += ["", "## E. Agent mode", "",
          f"1. Đọc input từ SoT: {s['inp']} (vị trí thật xem `operation/source-config.md`). Thiếu dữ liệu → ghi `N/A – cần <data> từ <nguồn>`, không ước đoán.",
          "2. Làm lần lượt các bước mục B; điền mục A, mỗi trường ghi nguồn.",
          f"3. Viết Kết luận theo format: {s['concl']}",
          "4. Tự chấm mục C, mỗi tiêu chí 1 điểm + 1 dòng bằng chứng. Không cho 5 nếu thiếu bằng chứng định lượng.",
          f"5. Tiêu chí < 3 → làm lại bước liên quan, tối đa 2 vòng; vẫn < 3 → dừng, ghi lý do, chuyển {st['pic']}.",
          f"6. **Human gate:** {s['gate']}",
          f"7. Hoàn tất: ghi output vào SoT ({s['out']}) và cập nhật trạng thái trong checklist của việc.", ""]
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
write("playbook/README.md", "\n".join(idx))

# 2) templates md (checklist)
TPL_PATH = {}
for t in checklist.TYPES:
    name = slug(t["name"])
    TPL_PATH[t["tab"]] = f"templates/{name}.md"
    o = [f"# {t['layer']} · {t['name']} – Checklist", "",
         f"- **Dùng khi:** {t['when']}", f"- **Timeline:** {t['timeline']}", f"- **Xong khi:** {t['final']}", "",
         "| Thông tin | |", "|---|---|", "| Tên việc | |", "| PO | |", "| Ngày bắt đầu | |",
         "| Đụng tiền / dữ liệu cá nhân / khuyến mãi? | Có / Không |", "",
         "Trạng thái: `[ ]` chưa làm · `[~]` đang làm · `[x]` xong · `[-]` bỏ qua (ghi lý do).", "",
         "## Checklist", ""]
    for n, (sid, task, done, kind) in enumerate(t["rows"], 1):
        s = checklist.STEP[sid]
        task = task or s["q"]
        done = done or s["concl"]
        tag = " ⚠️ _bắt buộc nếu đụng tiền / dữ liệu / khuyến mãi_" if kind == "risk" else (" _(tuỳ chọn)_" if kind == "opt" else "")
        o += [f"{n}. [ ] **{s['name']}**{tag} — {task}",
              f"   - Done khi: {done}",
              f"   - Hướng dẫn: [`{STEP_PATH[sid]}`](../{STEP_PATH[sid]}) · Output: `{s['id']}-{slug(s['name'])}.md` · Eval: ___", ""]
    o += ["---", "", "Không có bước Monitor / Engage: theo dõi, readout, post-launch review và báo stakeholder chạy tự động ở tầng Operation (`operation/`)."]
    write(TPL_PATH[t["tab"]], "\n".join(o))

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
