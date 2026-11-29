"""Tạo template Source of Truth Directory (.xlsx). Chạy trong thư mục src/."""
import importlib, re
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

F = "Arial"
thin = Side(style="thin", color="D1D5DB")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
DARK = PatternFill("solid", fgColor="1F2937")
SEC = PatternFill("solid", fgColor="DBEAFE")
HEAD = PatternFill("solid", fgColor="F3F4F6")
FILL = PatternFill("solid", fgColor="FFF59D")
WRAP = Alignment(wrap_text=True, vertical="top")

# (nhóm, tên, chứa gì, owner gợi ý, cập nhật)
SOT = [
    ("RAW", "Bug", "Bug & sự cố: mô tả, severity, owner, trạng thái", "QA / PO", "Liên tục"),
    ("RAW", "Feedback", "Feedback thô từ CS ticket, in-app, store review, social", "PO + CS", "Hàng tuần"),
    ("RAW", "Ideas", "Ý tưởng / cơ hội chưa đánh giá, từ mọi nguồn", "PO", "Liên tục"),
    ("RAW", "Dashboards", "Link dashboard gốc: NSM, funnel, retention, error rate", "Data + PO", "Tự động"),
    ("RAW", "Traces", "Log / trace từng request của hệ thống AI (retrieval, ranking, các bước agent, tool call)", "ML / AI Eng", "Tự động"),
    ("RAW", "Market & Competitors", "Benchmark đối thủ, giải pháp thay thế, tin thị trường", "PO", "Hàng quý / khi có tin"),
    ("TRACKER", "Strategy", "Vision, chẩn đoán, strategic bets, non-goals, North Star", "Head of Product", "Hàng quý"),
    ("TRACKER", "OKR", "Objective, KR, baseline, target, confidence hàng tuần", "Head of Product", "Hàng tuần"),
    ("TRACKER", "Product Health", "Đánh giá định kỳ: PMF, adoption, chất lượng, bất thường", "PO", "Hàng tuần / quý"),
    ("TRACKER", "Roadmap", "Now / Next / Later gắn outcome", "PO", "Hàng tháng"),
    ("TRACKER", "Backlog", "Item đã chấm điểm ưu tiên (RICE), quyết định làm / sau / bỏ", "PO", "Hàng tuần"),
    ("TRACKER", "RAID", "Risks, Assumptions, Issues, Dependencies – owner & ngày xem lại", "PO", "Hàng tuần"),
    ("TRACKER", "Tasks", "Link board quản lý task – Jira / Linear / Asana… (không chép lại)", "Eng lead + PO", "Hàng ngày"),
    ("TRACKER", "Decision Log", "Quyết định: nội dung, người quyết, lý do, phương án bị loại", "PO", "Mỗi quyết định"),
    ("TRACKER", "GTM Updates", "Positioning, launch plan, campaign, enablement", "PO + Marketing", "Theo launch"),
    ("TRACKER", "Experiments", "Danh sách A/B test: thiết kế, trạng thái, kết quả, bài học", "PO + Data", "Mỗi experiment"),
    ("TRACKER", "AI Companion", "Eval set, Eval Log, phiên bản model / prompt / tool của các feature có AI", "DS / ML lead", "Mỗi lần eval / đổi model"),
    ("TRACKER", "Releases", "Changelog: cái gì ra mắt khi nào, % rollout, log quyết định", "PO + Eng", "Mỗi release"),
    ("ENGAGEMENT", "Customer Interviews", "Ghi chép / snapshot từng buổi phỏng vấn user & prospect", "PO", "Sau mỗi buổi"),
    ("ENGAGEMENT", "Insights", "Insight đã tổng hợp, có bằng chứng & trích dẫn", "PO", "Hàng tuần"),
    ("ENGAGEMENT", "Meeting Minutes", "Biên bản họp với stakeholder, action items", "PO", "Sau mỗi buổi"),
    ("ENGAGEMENT", "Stakeholders", "Stakeholder map, nhịp & kênh giao tiếp từng người", "PO", "Hàng quý"),
    ("SPECS", "Product Area 1", "PRD, design, tracking plan của khu vực sản phẩm 1 (đổi tên theo khu vực thật)", "PO phụ trách", "Theo tính năng"),
    ("SPECS", "Product Area 2", "PRD, design, tracking plan của khu vực sản phẩm 2 (đổi tên theo khu vực thật)", "PO phụ trách", "Theo tính năng"),
    ("SPECS", "Product Area 3", "PRD, design, tracking plan của khu vực sản phẩm 3 (thêm dòng nếu cần)", "PO phụ trách", "Theo tính năng"),
]

stages = [importlib.import_module(f"stage{i}").STAGE for i in range(1, 8)]


def uses(name, field):
    key = "Specs" if name in {"Product Area 1", "Product Area 2", "Product Area 3"} else name
    out = []
    for st in stages:
        for s in st["steps"]:
            if re.search(r"(^|[ ,(])" + re.escape(key) + r"($|[ ,)])", s[field]):
                out.append(("Engage " + s["name"]) if st["num"] == 7 else s["name"])
    return ", ".join(out) if out else "–"


def put(ws, r, c, v, font=None, fill=None):
    cell = ws.cell(r, c, v)
    cell.font = font or Font(name=F, size=10)
    cell.alignment = WRAP
    cell.border = BOX
    if fill:
        cell.fill = fill
    return cell


wb = Workbook()
ws = wb.active
ws.title = "SoT Directory"
ws.sheet_view.showGridLines = False
widths = [6, 22, 44, 30, 40, 40, 18, 16, 44]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[chr(64 + i)].width = w
ws.merge_cells("A1:I1")
put(ws, 1, 1, "SOURCE OF TRUTH DIRECTORY", Font(name=F, size=14, bold=True, color="FFFFFF"), DARK)
ws.row_dimensions[1].height = 26
ws.merge_cells("A2:I2")
c = ws.cell(2, 1, "Mỗi loại thông tin chỉ có 1 nơi lưu. Điền link vào cột vàng (Link) và tên Owner thật. Cột 'Đọc ở step' / 'Ghi ở step' cho biết step nào trong playbook dùng SoT này.")
c.font = Font(name=F, size=9, italic=True, color="4B5563"); c.alignment = WRAP
ws.row_dimensions[2].height = 28
heads = ["#", "Source of Truth", "Chứa gì", "Ghi ở step (output)", "Đọc ở step (input)", "Quy tắc", "Owner", "Cập nhật", "🔗 Link (điền)"]
r = 4
rules = {
    "RAW": "Lưu nguyên bản, không xử lý. Mỗi dòng có nguồn & ngày.",
    "TRACKER": "Bản chính thức, đã xử lý. Mọi báo cáo phải trỏ về đây.",
    "ENGAGEMENT": "Ghi trong 24h sau mỗi buổi; insight phải trỏ về ghi chép gốc.",
    "SPECS": "1 thư mục / khu vực sản phẩm; mỗi tính năng 1 PRD theo template 3.6.",
}
group = None
n = 0
for g, name, what, owner, freq in SOT:
    if g != group:
        group = g
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=9)
        put(ws, r, 1, f"{g}  ·  {rules[g]}", Font(name=F, size=11, bold=True, color="1E3A8A"), SEC)
        ws.row_dimensions[r].height = 22
        r += 1
        for i, h in enumerate(heads, 1):
            put(ws, r, i, h, Font(name=F, size=10, bold=True), HEAD)
        r += 1
    n += 1
    vals = [n, name, what, uses(name, "out"), uses(name, "inp"), rules[g].split(".")[0], owner, freq, ""]
    for i, v in enumerate(vals, 1):
        put(ws, r, i, v, Font(name=F, size=10, bold=(i == 2)), FILL if i in (7, 9) else None)
    longest = max(len(str(vals[3])), len(str(vals[4])))
    ws.row_dimensions[r].height = max(30, 14 * (longest // 36 + 1) + 4)
    r += 1
r += 1
ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=9)
put(ws, r, 1, "Ví dụ điền Link: https://<công cụ của team>/<sheet | folder | board>  –  có thể là sheet, folder, board, dashboard. Ô vàng = ô cần điền (Link, Owner).",
    Font(name=F, size=9, italic=True, color="6B7280"))
ws.freeze_panes = "C4"
ws.sheet_properties.pageSetUpPr.fitToPage = True
ws.page_setup.fitToWidth = 1
ws.page_setup.fitToHeight = 0
ws.page_setup.orientation = "landscape"
wb.save("out/0-Source of Truth Directory.xlsx")
print("ok", n)
