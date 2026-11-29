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

stages = [importlib.import_module(f"stage{i}").STAGE for i in range(1, 8)]
STEP, STG = {}, {}
for st in stages:
    for s in st["steps"]:
        STEP[s["id"]] = s
        STG[s["id"]] = st
FILE = {st["num"]: f'{st["num"]}-' + "-".join(st["name"].lower().replace("&", " ").split()) + ".xlsx" for st in stages}

# Mỗi dòng: (step id hoặc None, việc cần làm (None = dùng câu hỏi của step), done khi (None = format kết luận), risk_only)
TYPES = [
 dict(tab="1-Incident", name="Incident", when="Đang ảnh hưởng nhiều user, tiền, hoặc làm sập flow chính NGAY LÚC NÀY.",
      timeline="Tính bằng giờ", final="Incident đã xử lý + postmortem có action",
      rows=[
        ("6.2", "Xác nhận sự cố, xếp severity, chỉ định incident lead", "Có incident lead + severity trong 15 phút", False),
        ("7.1", "Báo ngay leadership: tình trạng, impact, phương án", "Leadership nhận tin trong 30 phút", False),
        ("7.6", "Báo CS/Ops + gửi script trả lời user; cập nhật định kỳ", "CS có script; cập nhật 30 phút/lần", False),
        ("6.2", "Giảm thiệt hại: tắt flag / rollback / hotfix", "Impact dừng tăng", False),
        ("4.2", "Xác nhận đã sửa đúng, không gây lỗi khác", "Test pass trên production", False),
        ("6.2", "Postmortem blameless trong 5 ngày làm việc", "Postmortem có root cause + action có owner & hạn", False),
        ("4.5", "Nếu liên quan tiền / dữ liệu: báo Risk/Legal, đánh giá nghĩa vụ thông báo", "Risk/Legal xác nhận", True),
      ]),
 dict(tab="2-Bug", name="Bug", when="Có thứ đang chạy sai so với spec (không ở mức sự cố).",
      timeline="Vài giờ – vài ngày", final="Bug đã sửa, đã đóng vòng với user",
      rows=[
        (None, "Log bug: bước tái hiện, severity, ảnh hưởng bao nhiêu user", "Bug có đủ thông tin trong Bug SoT", False),
        ("2.7", "Xếp vào sprint theo severity", "Có owner + sprint", False),
        ("7.2", "Làm rõ với Eng nếu cần", "Eng không bị chặn", False),
        ("4.2", "QA xác nhận đã sửa + regression phần liên quan", "Test pass", False),
        ("6.4", "Đóng vòng: báo CS / user đã góp ý", "CS và user đã được báo", False),
        ("4.5", "Nếu liên quan tiền / dữ liệu: báo Risk", "Risk xác nhận", True),
      ]),
 dict(tab="3-Small Improvement", name="Small Improvement", when="Thay đổi làm khác hành vi user, mất ≤ 1 sprint.",
      timeline="1–2 sprint", final="Cải tiến đã ra mắt và đã đo được impact",
      rows=[
        ("3.1", "Viết problem statement rút gọn (2–3 dòng) + metric baseline", None, False),
        ("2.4", "Chấm ưu tiên, so với backlog hiện có", "Có quyết định làm / sau / bỏ", False),
        ("3.4", "Design thay đổi + trạng thái lỗi + tracking", "Design đã review với Eng", False),
        ("7.3", "Brief & review với Design", None, False),
        ("2.7", "Đưa vào sprint", "Có trong sprint backlog", False),
        ("4.2", "QA & nghiệm thu", None, False),
        ("4.4", "Nếu cần chứng minh impact: thiết kế A/B", None, False),
        ("6.3", "Đọc kết quả A/B hoặc so trước/sau", None, False),
        ("4.5", "Nếu đụng tiền / dữ liệu / khuyến mãi: review Risk", None, True),
      ]),
 dict(tab="4-New Feature", name="New Feature", when="Không phải Incident, Bug, Small Improvement hay Big Bet. Thường 1–3 tháng.",
      timeline="1–3 tháng", final="Tính năng ra mắt + post-launch review có quyết định",
      rows=[(sid, None, None, False) for sid in
             ["2.4", "2.5", "2.6", "3.1", "3.2", "3.3", "3.4", "3.5", "3.6", "2.7",
              "4.1", "4.2", "4.3", "4.4", "5.1", "5.2", "5.6", "4.6", "5.3", "6.1", "5.4", "6.3", "6.6",
              "7.1", "7.2", "7.3", "7.4", "7.5", "7.6", "7.8"]] + [("4.5", None, None, True), ("7.7", None, None, True)]),
 dict(tab="5-Big Bet", name="Big Bet", when="Mở segment, mô hình kinh doanh hoặc sản phẩm mới, hoặc mất > 1 quý.",
      timeline="1–2 quý", final="Quyết định Go/No-go có bằng chứng ở mỗi stage gate",
      rows=[(s["id"], None, None, False) for st in stages for s in st["steps"] if s["id"] not in ("4.5", "7.7")]
           + [("4.5", None, None, True), ("7.7", None, None, True)]),
 dict(tab="6-Recurring Cadence", name="Recurring Cadence", when="Việc lặp lại không gắn với một tính năng cụ thể.",
      timeline="Daily / Weekly / Sprint / Monthly / Quarterly", final="Nhịp được duy trì đều",
      rows=[
        ("6.1", "[Daily] Xem dashboard, ghi bất thường + action", "Ghi chú trong Product Health", False),
        ("6.4", "[Weekly] Tổng hợp feedback, top 3 chủ đề", "Top 3 + hành động", False),
        ("6.5", "[Weekly] Chọn cải tiến cho sprint tới", "Top 3 vào Backlog", False),
        ("7.10", "[Weekly] Nói chuyện với 1–3 user", "Snapshot trong Customer Interviews", False),
        ("7.1", "[Weekly] Update sếp: TL;DR + quyết định cần xin", "Update đã gửi", False),
        ("2.7", "[Sprint] Sprint planning", "Sprint goal + cam kết", False),
        ("2.5", "[Monthly] Cập nhật roadmap", "Roadmap mới", False),
        ("6.2", "[Monthly] Review alert & postmortem action", "Action đã đóng / cập nhật", False),
        ("1.6", "[Quarterly] Assessment & Discovery (1.1–1.6)", "Product Audit + top 3 cơ hội", False),
        ("2.1", "[Quarterly] Strategy, North Star, OKR, Roadmap (2.1–2.5)", "Strategy + OKR + Roadmap đã duyệt", False),
      ]),
]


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


Q = [("Đang ảnh hưởng nhiều user, tiền, hoặc làm sập flow chính ngay lúc này?", 0),
     ("Có thứ gì đang chạy sai so với spec?", 1),
     ("Thay đổi làm khác hành vi user và mất ≤ 1 sprint?", 2),
     ("Mở segment, mô hình kinh doanh hoặc sản phẩm mới, hoặc mất > 1 quý?", 4),
     ("Còn lại", 3),
     ("Việc lặp lại không gắn với tính năng (daily / weekly / quarterly)", 5)]


if __name__ == "__main__":
    wb = Workbook()
    ws = wb.active; ws.title = "0-Chon loai viec"; ws.sheet_view.showGridLines = False
    for c, w in zip("ABCD", [6, 70, 22, 28]):
        ws.column_dimensions[c].width = w
    put(ws, 1, 1, "CHỌN LOẠI VIỆC – trả lời lần lượt, dừng ở câu 'Có' đầu tiên", Font(name=F, size=14, bold=True, color="FFFFFF"), DARK, 4)
    ws.row_dimensions[1].height = 26
    r = 3
    for i, h in enumerate(["#", "Câu hỏi", "Có → Loại việc", "Mở checklist"], 1):
        put(ws, r, i, h, Font(name=F, size=10, bold=True), HEAD)
    for i, (q, k) in enumerate(Q, 1):
        r += 1
        t = TYPES[k]
        put(ws, r, 1, i); put(ws, r, 2, q); put(ws, r, 3, t["name"], Font(name=F, size=10, bold=True))
        c = put(ws, r, 4, f'→ {t["tab"]}', Font(name=F, size=10, color="1D4ED8", underline="single"))
        c.hyperlink = f"#'{t['tab']}'!A1"
        ws.row_dimensions[r].height = 22
    r += 2
    put(ws, r, 1, "Overlay: việc thuộc loại nào cũng vậy – đụng tiền, dữ liệu cá nhân hoặc khuyến mãi thì bắt buộc làm các dòng ⚠️ Risk & Compliance trong checklist.",
        Font(name=F, size=10, bold=True, color="B91C1C"), RISK, 4)
    ws.row_dimensions[r].height = 30
    r += 2
    put(ws, r, 1, "Cách dùng: copy sheet checklist tương ứng cho mỗi việc, điền Tên việc / PO / ngày, rồi cập nhật Trạng thái từng dòng. Muốn biết làm thế nào và chấm điểm ra sao thì mở file + tab ở cột 'Hướng dẫn chi tiết'.",
        Font(name=F, size=9, italic=True, color="6B7280"), None, 4)
    ws.row_dimensions[r].height = 30
    for t in TYPES:
        print(t["tab"], sheet(wb, t))
    wb.save("out/0-Checklist theo loai viec.xlsx")

