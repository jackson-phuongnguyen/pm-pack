import sys, importlib
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from res import R
import extras, ai
R.update(ai.AIR)

F = "Arial"
DARK = PatternFill("solid", fgColor="1F2937")
SEC = PatternFill("solid", fgColor="DBEAFE")
HEAD = PatternFill("solid", fgColor="F3F4F6")
FILL = PatternFill("solid", fgColor="FFF59D")
GOOD = PatternFill("solid", fgColor="E8F5E9")
thin = Side(style="thin", color="D1D5DB")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")
WIDTHS = {"A": 5, "B": 26, "C": 38, "D": 34, "E": 34, "F": 11, "G": 11, "H": 34}
COLS = "ABCDEFGH"


def put(ws, r, c1, c2, val, font=None, fill=None, h=None, box=True):
    ws.cell(r, c1, val)
    if c2 > c1:
        ws.merge_cells(start_row=r, start_column=c1, end_row=r, end_column=c2)
    for c in range(c1, c2 + 1):
        cell = ws.cell(r, c)
        cell.alignment = WRAP
        cell.font = font or Font(name=F, size=10)
        if fill:
            cell.fill = fill
        if box:
            cell.border = BOX
    if h:
        ws.row_dimensions[r].height = h


def est(text, width_chars):
    lines = 0
    for part in str(text).split("\n"):
        lines += max(1, -(-len(part) // max(width_chars, 1)))
    return max(16, 14 * lines + 4)


def section(ws, r, title):
    put(ws, r, 1, 8, title, Font(name=F, size=11, bold=True, color="1E3A8A"), SEC, 22)
    return r + 1


def header(ws, r, spans):
    for c1, c2, t in spans:
        put(ws, r, c1, c2, t, Font(name=F, size=10, bold=True), HEAD)
    return r + 1


def setw(ws):
    for k, v in WIDTHS.items():
        ws.column_dimensions[k].width = v
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.page_setup.orientation = "landscape"


def step_sheet(wb, stage, s):
    ws = wb.create_sheet(s["tab"])
    setw(ws)
    ws.sheet_view.showGridLines = False
    put(ws, 1, 1, 8, f'{s["id"]} · {s["name"]}', Font(name=F, size=14, bold=True, color="FFFFFF"), DARK, 26)
    meta = (f'Stage: {stage["name"]}   |   Output: {stage["output"]}   |   PIC: {stage["pic"]}   |   Tần suất: {stage["freq"]}   |   Timebox: {s["timebox"]}'
            if stage["num"] != "AI" else f'🤖 AI Companion – đọc tab AI-0 Overview trước   |   PIC: {stage["pic"]}   |   Timebox: {s["timebox"]}')
    put(ws, 2, 1, 8, meta, Font(name=F, size=9, color="4B5563"), None, 18, box=False)
    ws.cell(3, 1, "Ô vàng = ô cần điền. Đọc mục B (Guide) trước, điền mục A (Template), viết Kết luận, rồi tự chấm mục C.").font = Font(name=F, size=9, italic=True, color="6B7280")

    r = section(ws, 5, "🎯 CÂU HỎI CẦN CHỐT")
    put(ws, r, 1, 8, s["q"], Font(name=F, size=12, bold=True), None, 22); r += 1
    r = section(ws, r, "✅ KẾT LUẬN (viết sau cùng, 1–3 câu, có số liệu)")
    put(ws, r, 1, 8, "Format: " + s["concl"], Font(name=F, size=9, italic=True, color="6B7280"), None, est(s["concl"], 150)); r += 1
    if s["id"] in extras.CONCL_EX:
        ex = "Ví dụ: " + extras.CONCL_EX[s["id"]]
        put(ws, r, 1, 8, ex, Font(name=F, size=9, italic=True, color="166534"), None, est(ex, 150)); r += 1
    concl_row = r
    put(ws, r, 1, 8, "", Font(name=F, size=11), FILL, 60); r += 2

    info = [("Why – tránh rủi ro gì", s["why"]), ("Khi nào dùng (trigger)", s["when"])]
    if s["id"] in extras.COLLAB:
        info.append(("Làm cùng", extras.COLLAB[s["id"]]))
    info += [("Input – đọc từ SoT", s["inp"] + "  (vị trí thật: operation/source-config.md hoặc sheet Source Config)"), ("Output – ghi vào SoT", s["out"])]
    terms = extras.terms_in(s)
    if terms:
        info.append(("Thuật ngữ trong step này", "\n".join(f"{t}: {d}" for t, d in terms)))
    for label, val in info:
        put(ws, r, 1, 2, label, Font(name=F, size=10, bold=True), HEAD)
        put(ws, r, 3, 8, val, None, None, est(val, 170)); r += 1
    r += 1

    if s.get("lookup"):
        r = section(ws, r, "BẢNG TRA CỨU THEO LOẠI AI – khái niệm chung ứng với gì trong sản phẩm của bạn")
        r = header(ws, r, [(1, 2, "Khái niệm"), (3, 3, "Ranking"), (4, 4, "Prediction"), (5, 5, "Generation"), (6, 8, "Agent")])
        for row in s["lookup"]:
            h = max(est(x, 30) for x in row)
            put(ws, r, 1, 2, row[0], Font(name=F, size=10, bold=True)); put(ws, r, 3, 3, row[1]); put(ws, r, 4, 4, row[2]); put(ws, r, 5, 5, row[3]); put(ws, r, 6, 8, row[4], None, None, h); r += 1
        r += 1
    r = section(ws, r, "A. TEMPLATE OUTPUT")
    vert, groups = extras.layout(s)
    def _vert(r):
        if vert:
            r = header(ws, r, [(1, 1, "#"), (2, 2, "Trường"), (3, 3, "Mô tả / format"), (4, 4, "Ví dụ"), (5, 8, "✍️ Điền vào")])
            for i in vert:
                fld, desc, ex = s["tpl"][i]
                h = max(est(desc, 36), est(ex, 32), est(fld, 24), 34)
                put(ws, r, 1, 1, i + 1); put(ws, r, 2, 2, fld, Font(name=F, size=10, bold=True))
                put(ws, r, 3, 3, desc); put(ws, r, 4, 4, ex, Font(name=F, size=9, italic=True, color="374151"))
                put(ws, r, 5, 8, "", None, FILL, h); r += 1
            r += 1
        return r
    def _groups(r):
        for g in groups:
            put(ws, r, 1, 8, "Bảng – mỗi dòng 1 mục (thêm dòng nếu cần)", Font(name=F, size=9, bold=True, color="1E3A8A"), None, 18, box=False); r += 1
            cols = list(range(2, 2 + len(g)))
            if len(g) > 1:
                for c in ("F", "G"):
                    ws.column_dimensions[c].width = 18
            if cols and cols[-1] > 8:
                ws.column_dimensions["I"].width = 22
            put(ws, r, 1, 1, "#", Font(name=F, size=10, bold=True), HEAD)
            for c, i in zip(cols, g):
                put(ws, r, c, c, s["tpl"][i][0], Font(name=F, size=10, bold=True), HEAD)
            last = cols[-1]
            if last < 8:
                put(ws, r, last + 1, 8, "", None, HEAD)
            r += 1
            for lab, idx, font in (("Mô tả", 1, Font(name=F, size=9, color="4B5563")), ("Ví dụ", 2, Font(name=F, size=9, italic=True, color="374151"))):
                put(ws, r, 1, 1, lab, Font(name=F, size=8, color="6B7280"))
                h = 30
                for c, i in zip(cols, g):
                    val = s["tpl"][i][idx]
                    put(ws, r, c, c, val, font); h = max(h, est(val, 24 if len(g) > 1 else 60))
                if last < 8:
                    put(ws, r, last + 1, 8, "")
                ws.row_dimensions[r].height = h; r += 1
            for k in range(1, extras.TABLE_ROWS + 1):
                put(ws, r, 1, 1, k)
                for c in cols:
                    put(ws, r, c, c, "", None, FILL)
                if last < 8:
                    put(ws, r, last + 1, 8, "")
                ws.row_dimensions[r].height = 30; r += 1
            r += 1
        return r
    if groups and groups[0][0] == 0:
        r = _groups(r); r = _vert(r)
    else:
        r = _vert(r); r = _groups(r)

    r = section(ws, r, "B. GUIDE – LÀM TỪNG BƯỚC")
    r = header(ws, r, [(1, 1, "#"), (2, 2, "Bước"), (3, 8, "Cách làm")])
    for i, (t, d) in enumerate(s["steps"], 1):
        put(ws, r, 1, 1, i); put(ws, r, 2, 2, t, Font(name=F, size=10, bold=True))
        put(ws, r, 3, 8, d, None, None, max(est(d, 170), est(t, 24))); r += 1
    put(ws, r, 1, 8, "⚠️ Lỗi hay gặp", Font(name=F, size=10, bold=True, color="B45309"), HEAD); r += 1
    for m in s["mistakes"]:
        put(ws, r, 1, 1, "•"); put(ws, r, 2, 8, m, None, None, est(m, 200)); r += 1
    r += 1

    r = section(ws, r, "C. EVAL – CHẤM ĐIỂM 1–5 (5 = Great)")
    put(ws, r, 1, 8, "2 = giữa mức 1 và 3; 4 = giữa mức 3 và 5. PASS khi điểm TB ≥ 3.5 VÀ không tiêu chí nào < 3. Bằng chứng phải nằm ngay trong output: trỏ tới ô / link / ảnh chụp, hoặc ghi rõ người + ngày.",
        Font(name=F, size=9, italic=True, color="6B7280"), None, 28); r += 1
    r = header(ws, r, [(1, 1, "#"), (2, 2, "Tiêu chí (cách kiểm)"), (3, 3, "1 – Yếu"), (4, 4, "3 – Đạt"), (5, 5, "5 – Great"),
                       (6, 6, "Tự chấm"), (7, 7, "Reviewer"), (8, 8, "Bằng chứng")])
    r0 = r
    dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True)
    ws.add_data_validation(dv)
    for i, (crit, chk, s1, s3, s5) in enumerate(s["rubric"], 1):
        txt = f"{crit}\nKiểm: {chk}"
        h = max(est(txt, 24), est(s1, 36), est(s3, 32), est(s5, 32))
        put(ws, r, 1, 1, i); put(ws, r, 2, 2, txt, Font(name=F, size=10, bold=True))
        put(ws, r, 3, 3, s1); put(ws, r, 4, 4, s3); put(ws, r, 5, 5, s5, None, GOOD)
        put(ws, r, 6, 6, None, None, FILL); put(ws, r, 7, 7, None, None, FILL); put(ws, r, 8, 8, None, None, FILL, h)
        dv.add(f"F{r}:G{r}")
        r += 1
    r1 = r - 1
    rows = {}
    for lab, fn in [("Điểm trung bình", "AVERAGE"), ("Điểm thấp nhất", "MIN")]:
        put(ws, r, 1, 5, lab, Font(name=F, size=10, bold=True), HEAD)
        for col in "FG":
            c = ws[f"{col}{r}"]
            c.value = f'=IF(COUNT({col}{r0}:{col}{r1})=0,"",{fn}({col}{r0}:{col}{r1}))'
            c.number_format = "0.0"; c.font = Font(name=F, size=10, bold=True); c.border = BOX
        rows[fn] = r; r += 1
    put(ws, r, 1, 5, "Kết quả", Font(name=F, size=10, bold=True), HEAD)
    for col in "FG":
        a, m = f"{col}{rows['AVERAGE']}", f"{col}{rows['MIN']}"
        c = ws[f"{col}{r}"]
        c.value = f'=IF(COUNT({col}{r0}:{col}{r1})=0,"Chưa chấm",IF(AND({a}>=3.5,{m}>=3),"PASS","CHƯA ĐẠT"))'
        c.font = Font(name=F, size=10, bold=True); c.border = BOX; c.alignment = WRAP
    res_row = r; r += 2

    r = section(ws, r, "D. RESOURCES – HỌC THÊM")
    r = header(ws, r, [(1, 1, "#"), (2, 2, "Tài liệu"), (3, 4, "Học được gì"), (5, 6, "Link"), (7, 8, "Loại")])
    for i, key in enumerate(s["res"], 1):
        name, typ, url, learn = R[key] if isinstance(key, str) else key
        put(ws, r, 1, 1, i); put(ws, r, 2, 2, name, Font(name=F, size=10, bold=True))
        put(ws, r, 3, 4, learn)
        put(ws, r, 5, 6, url if url else "(sách – không có link)", Font(name=F, size=9, color="1D4ED8", underline="single" if url else None))
        if url:
            ws.cell(r, 5).hyperlink = url
        put(ws, r, 7, 8, typ, None, None, max(est(name, 24), est(learn, 70), est(url, 44))); r += 1
    r += 1

    r = section(ws, r, "E. AGENT MODE – dành cho AI agent (đã thu gọn, bấm dấu + bên trái để mở)")
    ws.sheet_properties.outlinePr.summaryBelow = False
    agent_start = r
    agent = [
        f"Đọc input từ SoT: {s['inp']}. Chỉ dùng dữ liệu có nguồn; thiếu data thì ghi \"N/A – cần <data> từ <nguồn>\", không tự ước đoán số.",
        "Làm lần lượt các bước ở mục B; ghi kết quả vào cột \"Điền vào\" của mục A (mỗi trường ghi rõ nguồn).",
        f"Viết KẾT LUẬN 1–3 câu theo format: {s['concl']}",
        "Tự chấm mục C: mỗi tiêu chí cho 1 điểm + 1 dòng bằng chứng ở cột \"Bằng chứng\". Không được cho 5 nếu thiếu bằng chứng định lượng.",
        f"Nếu có tiêu chí < 3: làm lại bước liên quan, tối đa 2 vòng. Sau 2 vòng vẫn < 3 → dừng, ghi lý do và chuyển {stage['pic']}.",
        f"Human gate: {s['gate']}",
        f"Hoàn tất: ghi output vào SoT ({s['out']}) và cập nhật trạng thái trong checklist (0-Checklist / 0-AI Checklist / 0-Summary).",
    ]
    for i, a in enumerate(agent, 1):
        put(ws, r, 1, 1, i); put(ws, r, 2, 8, a, None, None, est(a, 200))
        ws.row_dimensions[r].outlineLevel = 1; ws.row_dimensions[r].hidden = True
        r += 1
    ws.freeze_panes = "A4"
    return dict(tab=s["tab"], id=s["id"], name=s["name"], q=s["q"], concl=f"A{concl_row}",
                self=f"F{rows['AVERAGE']}", rev=f"G{rows['AVERAGE']}", res=f"G{res_row}")


def readme(wb, stage, refs):
    ws = wb.active; ws.title = "README"; setw(ws); ws.sheet_view.showGridLines = False
    put(ws, 1, 1, 8, f'{stage["num"]}. {stage["name"].upper()} – Worksheet', Font(name=F, size=15, bold=True, color="FFFFFF"), DARK, 30)
    put(ws, 2, 1, 8, stage["desc"], Font(name=F, size=10, italic=True), None, 20, box=False)
    r = 4
    info = [("Output của stage", stage["output"]), ("PIC", stage["pic"]), ("Tần suất", stage["freq"]),
            ("Câu hỏi của cả stage", stage["stage_q"])]
    for a, b in info:
        put(ws, r, 1, 2, a, Font(name=F, size=10, bold=True), HEAD); put(ws, r, 3, 8, b); r += 1
    r += 1
    r = section(ws, r, "CÁCH DÙNG – Junior PO")
    for i, t in enumerate([
        "Mở tab step cần làm (xem bảng mục lục bên dưới). Đọc CÂU HỎI CẦN CHỐT trước – mọi việc trong tab chỉ để trả lời câu này.",
        "Đọc mục B (Guide) và mục D (Resources) nếu chưa quen phương pháp. Làm theo từng bước.",
        "Điền mục A (Template) vào các ô vàng. Mỗi con số phải có nguồn (link dashboard / SoT).",
        "Viết KẾT LUẬN ở đầu tab: 1–3 câu, có số liệu, trả lời thẳng câu hỏi.",
        "Tự chấm mục C, rồi gửi reviewer chấm. PASS = TB ≥ 3.5 và không tiêu chí nào < 3. Chưa PASS thì sửa theo cột 1/3/5.",
        "Khi tất cả step PASS → điền quyết định của stage ở tab 0-Summary.",
    ], 1):
        put(ws, r, 1, 1, i); put(ws, r, 2, 8, t, None, None, est(t, 200)); r += 1
    r += 1
    r = section(ws, r, "CÁCH DÙNG – AI Agent")
    for i, t in enumerate([
        "Mỗi tab có mục E. AGENT MODE: input SoT, quy trình, điều kiện dừng và human gate. Agent làm đúng theo đó.",
        "Rubric mục C là tiêu chí tự kiểm: agent phải ghi bằng chứng cho từng điểm; không có bằng chứng thì tối đa 3 điểm.",
        "Agent không được tự quyết ở human gate (quyết định Go/No-go, cam kết với stakeholder, số liệu chưa có nguồn).",
    ], 1):
        put(ws, r, 1, 1, i); put(ws, r, 2, 8, t, None, None, est(t, 200)); r += 1
    r += 1
    r = section(ws, r, "THANG ĐIỂM")
    for a, b in [("1 – Yếu", "Thiếu, sai hoặc không có bằng chứng."), ("3 – Đạt", "Đủ dùng để ra quyết định, có bằng chứng cơ bản."),
                 ("5 – Great", "Sắc, định lượng, người khác dùng lại được ngay; reviewer không cần hỏi thêm."),
                 ("PASS", "Điểm TB ≥ 3.5 và không tiêu chí nào < 3.")]:
        put(ws, r, 1, 2, a, Font(name=F, size=10, bold=True), HEAD); put(ws, r, 3, 8, b); r += 1
    r += 1
    r = section(ws, r, "MỤC LỤC")
    r = header(ws, r, [(1, 1, "#"), (2, 2, "Tab"), (3, 8, "Câu hỏi cần chốt")])
    put(ws, r, 1, 1, 0); put(ws, r, 2, 2, "0-Summary", Font(name=F, size=10, color="1D4ED8", underline="single"))
    ws.cell(r, 2).hyperlink = "#'0-Summary'!A1"; put(ws, r, 3, 8, stage["stage_q"]); r += 1
    for x in refs:
        put(ws, r, 1, 1, x["id"]); put(ws, r, 2, 2, x["tab"], Font(name=F, size=10, color="1D4ED8", underline="single"))
        ws.cell(r, 2).hyperlink = f"#'{x['tab']}'!A1"
        put(ws, r, 3, 8, x["q"]); r += 1


def summary(wb, stage, refs):
    ws = wb.create_sheet("0-Summary", 1); setw(ws); ws.sheet_view.showGridLines = False
    ws.column_dimensions["C"].width = 60; ws.column_dimensions["D"].width = 10; ws.column_dimensions["E"].width = 10
    ws.column_dimensions["F"].width = 14
    put(ws, 1, 1, 8, f'0 · SUMMARY – {stage["name"]}', Font(name=F, size=14, bold=True, color="FFFFFF"), DARK, 26)
    put(ws, 2, 1, 8, "Tự động kéo Kết luận và điểm từ từng tab. Chỉ điền các ô vàng ở mục Quyết định stage.", Font(name=F, size=9, italic=True, color="6B7280"), None, 16, box=False)
    r = section(ws, 4, "TỔNG HỢP CÁC STEP")
    r = header(ws, r, [(1, 1, "#"), (2, 2, "Step"), (3, 3, "Kết luận"), (4, 4, "Tự chấm"), (5, 5, "Reviewer"), (6, 6, "Kết quả"), (7, 8, "Câu hỏi")])
    for x in refs:
        q = f"'{x['tab']}'!"
        put(ws, r, 1, 1, x["id"]); put(ws, r, 2, 2, x["tab"], Font(name=F, size=10, color="1D4ED8", underline="single"))
        ws.cell(r, 2).hyperlink = f"#{q}A1"
        put(ws, r, 3, 3, f'=IF({q}{x["concl"]}="","(chưa có kết luận)",{q}{x["concl"]})')
        put(ws, r, 4, 4, f"={q}{x['self']}"); put(ws, r, 5, 5, f"={q}{x['rev']}"); put(ws, r, 6, 6, f"={q}{x['res']}")
        ws.cell(r, 4).number_format = "0.0"; ws.cell(r, 5).number_format = "0.0"
        put(ws, r, 7, 8, x["q"], Font(name=F, size=9, color="4B5563"), None, 42); r += 1
    first, last = r - len(refs), r - 1
    put(ws, r, 1, 5, "Số step PASS (theo reviewer)", Font(name=F, size=10, bold=True), HEAD)
    put(ws, r, 6, 6, f'=COUNTIF(F{first}:F{last},"PASS")&"/{len(refs)}"', Font(name=F, size=10, bold=True)); r += 2
    r = section(ws, r, "QUYẾT ĐỊNH STAGE")
    put(ws, r, 1, 2, "Câu hỏi của stage", Font(name=F, size=10, bold=True), HEAD); put(ws, r, 3, 8, stage["stage_q"], Font(name=F, size=10, bold=True)); r += 1
    put(ws, r, 1, 2, "Kết luận stage", Font(name=F, size=10, bold=True), HEAD); put(ws, r, 3, 8, "", None, FILL, 60); r += 1
    put(ws, r, 1, 2, "Quyết định", Font(name=F, size=10, bold=True), HEAD); put(ws, r, 3, 8, "", None, FILL, 20)
    dv = DataValidation(type="list", formula1=f'"{stage["decisions"]}"', allow_blank=True); ws.add_data_validation(dv); dv.add(f"C{r}"); r += 1
    for lab in ["Người duyệt", "Ngày", "Việc tiếp theo"]:
        put(ws, r, 1, 2, lab, Font(name=F, size=10, bold=True), HEAD); put(ws, r, 3, 8, "", None, FILL, 20); r += 1


def build(modname, out):
    m = importlib.import_module(modname)
    st = m.STAGE
    wb = Workbook()
    refs = [step_sheet(wb, st, s) for s in st["steps"]]
    readme(wb, st, refs)
    summary(wb, st, refs)
    glossary_sheet(wb)
    wb.save(out)
    print(out, len(wb.sheetnames), "sheets")



def glossary_sheet(wb):
    ws = wb.create_sheet("Glossary")
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 18; ws.column_dimensions["B"].width = 110
    put(ws, 1, 1, 2, "GLOSSARY – thuật ngữ dùng trong playbook", Font(name=F, size=14, bold=True, color="FFFFFF"), DARK, 26)
    r = 3
    put(ws, r, 1, 1, "Thuật ngữ", Font(name=F, size=10, bold=True), HEAD); put(ws, r, 2, 2, "Nghĩa", Font(name=F, size=10, bold=True), HEAD)
    for t, d in sorted(extras.GLOSSARY, key=lambda x: x[0].lower()):
        r += 1
        put(ws, r, 1, 1, t, Font(name=F, size=10, bold=True)); put(ws, r, 2, 2, d, None, None, est(d, 120))
    ws.freeze_panes = "A4"


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
