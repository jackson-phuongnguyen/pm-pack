"""Template all-in-one theo loại việc: sheet Checklist + đủ tab step (Template/Guide/Eval/Resources/Agent). Chạy trong src/."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
import build, extras
from checklist import TYPES, STEP, STG, put, COLS, FILL, RISK, HEAD, DARK, F

COLS2 = [("#", 5), ("Stage", 16), ("Step", 22), ("Việc cần làm", 46), ("Làm cùng", 18), ("Timebox", 14), ("Owner", 14), ("Hạn", 11), ("Trạng thái", 12), ("Link output", 26), ("Mở step", 26), ("Eval (reviewer)", 13)]
os.makedirs("out/templates", exist_ok=True)


def make(t):
    wb = Workbook()
    wb.remove(wb.active)
    refs = {}
    for sid, *_ in t["rows"]:
        if sid and not sid.startswith("AI-") and sid not in refs:
            refs[sid] = build.step_sheet(wb, STG[sid], STEP[sid])
    ws = wb.create_sheet("0-Checklist", 0)
    wb.active = 0
    ws.sheet_view.showGridLines = False
    for i, (_, w) in enumerate(COLS2, 1):
        ws.column_dimensions[chr(64 + i)].width = w
    put(ws, 1, 1, f'{t["layer"].upper()} · {t["name"].upper()} – TEMPLATE ALL-IN-ONE', Font(name=F, size=14, bold=True, color="FFFFFF"), DARK, 12)
    ws.row_dimensions[1].height = 26
    put(ws, 2, 1, "Copy cả file cho mỗi việc. Làm theo checklist từ trên xuống; bấm 'Mở step' để vào tab có Template, Guide, Eval, Resources và Agent mode của bước đó.",
        Font(name=F, size=9, italic=True, color="4B5563"), None, 12)
    ws.row_dimensions[2].height = 28
    info = [("Dùng khi", t["when"]), ("Timeline", t["timeline"]), ("Xong khi", t["final"]),
            ("Tên việc", ""), ("PO", ""), ("Ngày bắt đầu", ""), ("Đụng tiền / dữ liệu cá nhân / khuyến mãi?", ""),
            ("Có dùng AI / ML không? (Ranking, Prediction, Generation, Agent)", ""), ("Link AI Companion (nếu có AI)", "")]
    r = 4
    for a, b in info:
        put(ws, r, 1, a, Font(name=F, size=10, bold=True), HEAD, 3)
        put(ws, r, 4, b, None, FILL if b == "" else None, 12)
        r += 1
    risk_cell, ai_cell = f"D{r-3}", f"D{r-2}"
    dv = DataValidation(type="list", formula1='"Có,Không"', allow_blank=True); ws.add_data_validation(dv); dv.add(risk_cell); dv.add(ai_cell)
    AIF = PatternFill("solid", fgColor="EDE9FE")
    put(ws, r, 1, "Tiến độ", Font(name=F, size=10, bold=True), HEAD, 3)
    prog_row = r
    r += 2
    for i, (h, _) in enumerate(COLS2, 1):
        put(ws, r, i, h, Font(name=F, size=10, bold=True), HEAD)
    ws.freeze_panes = ws.cell(r + 1, 1)
    first = r + 1
    dvs = DataValidation(type="list", formula1='"Chưa làm,Đang làm,Xong,Bỏ qua"', allow_blank=True); ws.add_data_validation(dvs)
    for n, (sid, task, done, kind) in enumerate(t["rows"], 1):
        risk = kind == "risk"
        r += 1
        isai = kind.startswith("ai")
        if sid:
            s, st = STEP[sid], STG[sid]
            stage, step = ("AI Companion" if isai else f'{st["num"]}. {st["name"]}'), (f'{sid} · ' if isai else '') + s["name"]
            task = task or s["q"]
            done = extras.COLLAB.get(sid, "–")
        else:
            stage, step, done = "–", "Log bug", "–"
        if risk:
            task = "⚠️ " + task + f" (bắt buộc nếu {risk_cell} = Có)"
        if kind == "opt":
            task = "(Tuỳ chọn) " + task
        if kind == "ai":
            task = "🤖 " + task + f" (bắt buộc nếu {ai_cell} = Có)"
        if kind == "ai-opt":
            task = "🤖 " + task + f" (nếu {ai_cell} = Có; tuỳ chọn)"
        vals = [n, stage, step, task, done, STEP[sid]["timebox"] if sid else "–", "", "", "Chưa làm", ""]
        for i, v in enumerate(vals, 1):
            put(ws, r, i, v, Font(name=F, size=10, bold=(i == 3)), FILL if i in (7, 8, 9, 10) else (RISK if risk else (AIF if isai else None)))
        put(ws, r, 13, kind)
        dvs.add(f"I{r}")
        if isai:
            c = put(ws, r, 11, f"→ AI Companion · {STEP[sid]['tab']}", Font(name=F, size=10, color="6D28D9", underline="single"))
            c.hyperlink = f"ai-companion.xlsx#'{STEP[sid]['tab']}'!A1"
            put(ws, r, 12, "(xem AI Companion)")
        elif sid:
            x = refs[sid]
            c = put(ws, r, 11, f'→ {x["tab"]}', Font(name=F, size=10, color="1D4ED8", underline="single"))
            c.hyperlink = f"#'{x['tab']}'!A1"
            put(ws, r, 12, f"='{x['tab']}'!{x['res']}")
        else:
            put(ws, r, 11, "(ghi vào Bug SoT)"); put(ws, r, 12, "–")
        ws.row_dimensions[r].height = max(30, 14 * (len(str(task)) // 44 + 1) + 4)
    last = r
    I, M = f"I{first}:I{last}", f"M{first}:M{last}"
    total = (f'(ROWS({I})-COUNTIF({I},"Bỏ qua")-IF({ai_cell}="Không",COUNTIFS({M},"ai*",{I},"<>Bỏ qua"),0)'
             f'-IF({risk_cell}="Không",COUNTIFS({M},"risk",{I},"<>Bỏ qua"),0))')
    p = ws.cell(prog_row, 4, f'=IFERROR(COUNTIF({I},"Xong")/{total},0)')
    p.number_format = "0%"; p.font = Font(name=F, size=11, bold=True)
    ws.cell(prog_row, 5, f'=COUNTIF({I},"Xong")&" / "&{total}&" việc xong · "&COUNTIF(L{first}:L{last},"PASS")&" step PASS eval"').font = Font(name=F, size=10)
    from openpyxl.formatting.rule import FormulaRule
    grey = PatternFill("solid", fgColor="E5E7EB")
    ws.conditional_formatting.add(f"A{first}:L{last}", FormulaRule(formula=[f'OR(AND(LEFT($M{first},2)="ai",{ai_cell[0]}${ai_cell[1:]}="Không"),AND($M{first}="risk",{risk_cell[0]}${risk_cell[1:]}="Không"))'], fill=grey, font=Font(color="9CA3AF")))
    ws.column_dimensions["M"].hidden = True
    ws.conditional_formatting.add(f"I{first}:I{last}", CellIsRule(operator="equal", formula=['"Xong"'], fill=PatternFill("solid", fgColor="BBF7D0")))
    ws.conditional_formatting.add(f"I{first}:I{last}", CellIsRule(operator="equal", formula=['"Đang làm"'], fill=PatternFill("solid", fgColor="BFDBFE")))
    ws.conditional_formatting.add(f"L{first}:L{last}", CellIsRule(operator="equal", formula=['"PASS"'], fill=PatternFill("solid", fgColor="BBF7D0")))
    r += 2
    put(ws, r, 1, "Không có bước Monitor / Engage trong template: theo dõi metric, feedback, đọc experiment, post-launch review và báo stakeholder chạy tự động theo Operating Cadence (operation/operating-cadence.xlsx).",
        Font(name=F, size=9, bold=True, color="1E3A8A"), None, 12)
    ws.row_dimensions[r].height = 30
    r += 1
    put(ws, r, 1, "Ô vàng = cần điền. Dòng đỏ ⚠️ = bắt buộc khi đụng tiền / dữ liệu cá nhân / khuyến mãi. Dòng tím 🤖 = cổng AI, làm trong file AI Companion (templates/ai-companion.xlsx) – chọn Không ở câu hỏi AI thì các dòng này tự xám và không tính tiến độ. '(Tuỳ chọn)' không cần thì chọn 'Bỏ qua'. 'Bỏ qua' không tính vào tiến độ – ghi lý do ở Link output. Cột Eval tự lấy kết quả chấm của reviewer trong tab step.",
        Font(name=F, size=9, italic=True, color="6B7280"), None, 12)
    ws.row_dimensions[r].height = 30
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.page_setup.orientation = "landscape"
    build.glossary_sheet(wb)
    fn = f"out/templates/{t['tab']}.xlsx"
    wb.save(fn)
    return fn, len(refs)


SLUG = {"Strategy": "templates/strategy", "Bug": "templates/bug", "Small Improvement": "templates/small-improvement", "New Feature": "templates/new-feature"}
if __name__ == "__main__":
    for t in TYPES:
        print(make(t))
