"""Workbook checklist theo loại việc – điểm vào duy nhất cho PO. Chạy trong src/."""
import importlib
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule

F = "Arial"
thin = Side(style="thin", color="D1D5DB")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
DARK = PatternFill("solid", fgColor="1F2937")
SEC = PatternFill("solid", fgColor="DBEAFE")
HEAD = PatternFill("solid", fgColor="F3F4F6")
FILL = PatternFill("solid", fgColor="FFF59D")
RISK = PatternFill("solid", fgColor="FEE2E2")
WRAP = Alignment(wrap_text=True, vertical="top")

import ai
stages = [importlib.import_module(f"stage{i}").STAGE for i in range(1, 8)]
STEP, STG = {}, {}
for st in stages + [ai.STAGE]:
    for s in st["steps"]:
        STEP[s["id"]] = s
        STG[s["id"]] = st
FILE = {st["num"]: f'{st["num"]}-' + "-".join(st["name"].lower().replace("&", " ").split()) + ".xlsx" for st in stages}

# Mỗi dòng: (step id hoặc None, việc cần làm (None = câu hỏi của step), done khi (None = format kết luận), kind)
# kind: "" = bắt buộc, "risk" = bắt buộc nếu đụng tiền / dữ liệu / khuyến mãi, "opt" = tuỳ chọn
DEV = ["3.1", "3.2", "3.3", "4.5", "3.4", "4.3", "3.5", "3.6", "4.1", "4.4", "4.2", "5.1", "5.2", "5.6", "4.6", "5.3", "5.4"]
DEV_AI = ["3.1", "AI-1", "3.2", "AI-2", "3.3", "4.5", "3.4", "AI-S", "4.3", "3.5", "3.6", "4.1", "AI-3", "4.4", "4.2", "5.1", "5.2", "5.6", "AI-4", "4.6", "5.3", "5.4"]
AI_TASK = {"AI-1": "Định nghĩa output tốt, online / offline metric, guardrail, ngưỡng 'đủ tốt'",
           "AI-2": "Lập eval set (nguồn, slice, ca khó) & cách chấm",
           "AI-S": "Thiết kế hệ thống AI 5 khâu: harness, data, memory, context, ngân sách, fallback",
           "AI-3": "Cổng offline: thắng baseline, không slice nào tệ đi – phải ĐẠT trước A/B",
           "AI-4": "Rủi ro AI + shadow / canary + kill switch – có sign-off"}
TYPES = [
 dict(tab="Bug", name="Bug", layer="Development", when="Có thứ đang chạy sai so với spec (không ở mức sự cố).",
      timeline="Vài giờ – vài ngày", final="Bản sửa đã release, QA xác nhận",
      rows=[
        ("3.1", "Viết bug report: bước tái hiện, kỳ vọng vs thực tế, severity, số user bị ảnh hưởng. Bug AI: chất lượng tụt so với lần đã ĐẠT cổng", "Eng tái hiện được, severity đã chốt", ""),
        ("AI-2", "Bug AI: thêm ca lỗi vào eval set (tăng version)", None, "ai"),
        ("AI-S", "Bug AI: chẩn đoán lỗi nằm ở khâu nào (Understand / Retrieve / Infer / Act / Learn)", None, "ai"),
        ("AI-3", "Bug AI: chạy lại cổng offline – ca lỗi pass, không regression ca cũ", None, "ai"),
        ("4.2", "QA xác nhận đã sửa + regression phần liên quan", "Test pass, không phát sinh lỗi mới", ""),
        ("4.5", "Bug liên quan tiền / dữ liệu: báo Risk", "Risk xác nhận", "risk"),
      ]),
 dict(tab="Small Improvement", name="Small Improvement", layer="Development", when="Thay đổi làm khác hành vi user, mất ≤ 1 sprint.",
      timeline="1–2 sprint", final="Cải tiến đã release, có cách đo impact",
      rows=[
        ("3.1", "Problem statement rút gọn (2–3 dòng) + metric baseline", None, ""),
        ("AI-1", "Xác nhận định nghĩa 'tốt', metric & ngưỡng không đổi (đổi thì làm lại AI-1)", None, "ai-opt"),
        ("3.4", "Design thay đổi: flow, trạng thái lỗi, tracking", "Design đã review với Eng", ""),
        ("AI-S", "Cập nhật khâu bị đổi trong thiết kế hệ thống AI", None, "ai-opt"),
        ("4.5", "Đụng tiền / dữ liệu / khuyến mãi: báo Risk ngay khi có design", None, "risk"),
        ("3.6", "PRD rút gọn: AC + metric + non-goals", "AC kiểm được, Eng đồng ý", ""),
        ("AI-2", "Bổ sung ca vào eval set cho phần thay đổi", None, "ai"),
        ("AI-3", "Cổng offline: không regression so với bản đang chạy – phải ĐẠT trước A/B / release", None, "ai"),
        ("4.4", "Nếu cần chứng minh impact: thiết kế A/B", None, "opt"),
        ("4.2", "QA & nghiệm thu", None, ""),
        ("AI-4", "Nếu đụng memory, context lấy từ nguồn ngoài, hoặc tool có quyền ghi: rủi ro AI + kill switch", None, "ai-opt"),
        ("5.3", "Nếu ảnh hưởng nhiều user: rollout theo %", None, "opt"),
      ]),
 dict(tab="New Feature", name="New Feature", layer="Development", when="Không phải Bug hay Small Improvement; hoặc 1 initiative đã được Strategy duyệt. Thường 1–3 tháng.",
      timeline="1–3 tháng", final="Tính năng đã launch theo kế hoạch rollout",
      rows=[(sid, AI_TASK.get(sid), None, "ai" if sid.startswith("AI-") else ("risk" if sid == "4.5" else ("opt" if sid in ("4.3", "4.4", "5.4") else ""))) for sid in DEV_AI]),
 dict(tab="Strategy", name="Strategy", layer="Strategy", when="Đầu quý, hoặc khi thay đổi chiến lược / mở segment, mô hình kinh doanh, sản phẩm mới.",
      timeline="2–4 tuần", final="Strategy, OKR, roadmap được duyệt; mỗi initiative được giao cho 1 template New Feature",
      rows=[(sid, None, None, "") for sid in ["1.1", "1.2", "1.3", "1.4", "1.5", "1.6"]]
           + [("AI-1", "Sơ bộ: output tốt là gì & metric giả định cho cơ hội dùng AI", None, "ai-opt"),
              ("AI-2", "Có dữ liệu để làm eval set không? Thiếu gì?", None, "ai-opt"),
              ("AI-S", "Ước chi phí / độ khó hệ thống AI", None, "ai-opt")]
           + [(sid, None, None, "") for sid in ["2.1", "2.2", "2.3", "2.4", "2.5", "2.6"]]),
]

# Câu hỏi chọn: (câu hỏi, kết quả, tab template hoặc None nếu không phải template)
Q = [("Đang ảnh hưởng nhiều user, tiền, hoặc làm sập flow chính ngay lúc này?", "Incident", "Operation", None),
     ("Là việc lặp lại / theo dõi / báo cáo (daily, weekly, sprint, quarterly review)?", "Operating Cadence", "Operation", None),
     ("Thay đổi chiến lược, mở segment / mô hình / sản phẩm mới, hoặc lập kế hoạch quý?", "Strategy", "Strategy", "Strategy"),
     ("Có thứ gì đang chạy sai so với spec?", "Bug", "Development", "Bug"),
     ("Thay đổi làm khác hành vi user và mất ≤ 1 sprint?", "Small Improvement", "Development", "Small Improvement"),
     ("Còn lại (kể cả initiative từ Strategy)", "New Feature", "Development", "New Feature")]


def put(ws, r, c, v, font=None, fill=None, c2=None):
    if c2:
        ws.merge_cells(start_row=r, start_column=c, end_row=r, end_column=c2)
    cell = ws.cell(r, c, v)
    for cc in range(c, (c2 or c) + 1):
        x = ws.cell(r, cc)
        x.font = font or Font(name=F, size=10)
        x.alignment = WRAP
        x.border = BOX
        if fill:
            x.fill = fill
    return cell


COLS = [("#", 5), ("Stage", 16), ("Step", 22), ("Việc cần làm / câu hỏi cần chốt", 44), ("Done khi", 40),
        ("Owner", 14), ("Hạn", 11), ("Trạng thái", 12), ("Link output", 28), ("Hướng dẫn chi tiết", 30)]


def sheet(wb, t):
    ws = wb.create_sheet(t["tab"])
    ws.sheet_view.showGridLines = False
    for i, (_, w) in enumerate(COLS, 1):
        ws.column_dimensions[chr(64 + i)].width = w
    put(ws, 1, 1, f'CHECKLIST · {t["name"].upper()}', Font(name=F, size=14, bold=True, color="FFFFFF"), DARK, 10)
    ws.row_dimensions[1].height = 26
    info = [("Dùng khi", t["when"]), ("Timeline", t["timeline"]), ("Xong khi", t["final"]),
            ("Tên việc", ""), ("PO", ""), ("Ngày bắt đầu", ""),
            ("Đụng tiền / dữ liệu cá nhân / khuyến mãi?", "")]
    r = 3
    for a, b in info:
        put(ws, r, 1, a, Font(name=F, size=10, bold=True), HEAD, 3)
        put(ws, r, 4, b, None, FILL if b == "" else None, 10)
        r += 1
    risk_cell = f"D{r-1}"
    dv = DataValidation(type="list", formula1='"Có,Không"', allow_blank=True); ws.add_data_validation(dv); dv.add(risk_cell)
    put(ws, r, 1, "Tiến độ", Font(name=F, size=10, bold=True), HEAD, 3)
    prog = ws.cell(r, 4); prog_row = r
    r += 2
    for i, (h, _) in enumerate(COLS, 1):
        put(ws, r, i, h, Font(name=F, size=10, bold=True), HEAD)
    ws.freeze_panes = ws.cell(r + 1, 1)
    first = r + 1
    dvs = DataValidation(type="list", formula1='"Chưa làm,Đang làm,Xong,Bỏ qua"', allow_blank=True)
    ws.add_data_validation(dvs)
    n = 0
    for sid, task, done, risk in t["rows"]:
        r += 1; n += 1
        if sid:
            s, st = STEP[sid], STG[sid]
            stage = f'{st["num"]}. {st["name"]}'
            step = s["name"]
            task = task or s["q"]
            done = done or ("Kết luận: " + s["concl"])
            guide = f'{FILE[st["num"]]} → tab {s["tab"]}'
        else:
            stage, step, guide = "–", "Log bug", "Bug SoT"
        if risk:
            task = "⚠️ " + task + f" (bắt buộc nếu {risk_cell} = Có)"
        fill = RISK if risk else None
        vals = [n, stage, step, task, done, "", "", "Chưa làm", "", guide]
        for i, v in enumerate(vals, 1):
            put(ws, r, i, v, Font(name=F, size=10, bold=(i == 3)), FILL if i in (6, 7, 8, 9) else fill)
        dvs.add(f"H{r}")
        ws.row_dimensions[r].height = max(30, 14 * (max(len(str(task)) // 42, len(str(done)) // 38) + 1) + 4)
    last = r
    prog.value = (f'=IFERROR(COUNTIF(H{first}:H{last},"Xong")/(ROWS(H{first}:H{last})-COUNTIF(H{first}:H{last},"Bỏ qua")),0)')
    prog.number_format = "0%"; prog.font = Font(name=F, size=11, bold=True)
    ws.cell(prog_row, 5, f'=COUNTIF(H{first}:H{last},"Xong")&" / "&(ROWS(H{first}:H{last})-COUNTIF(H{first}:H{last},"Bỏ qua"))&" việc xong"').font = Font(name=F, size=10)
    ws.conditional_formatting.add(f"H{first}:H{last}", CellIsRule(operator="equal", formula=['"Xong"'], fill=PatternFill("solid", fgColor="BBF7D0")))
    ws.conditional_formatting.add(f"H{first}:H{last}", CellIsRule(operator="equal", formula=['"Đang làm"'], fill=PatternFill("solid", fgColor="BFDBFE")))
    r += 2
    put(ws, r, 1, "Ô vàng = cần điền. Dòng đỏ ⚠️ = bắt buộc khi việc đụng tiền / dữ liệu cá nhân / khuyến mãi. 'Bỏ qua' không tính vào tiến độ – ghi lý do ở Link output. Chi tiết Template / Guide / Eval nằm ở cột Hướng dẫn chi tiết.",
        Font(name=F, size=9, italic=True, color="6B7280"), None, 10)
    ws.row_dimensions[r].height = 30
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.page_setup.orientation = "landscape"
    return n


