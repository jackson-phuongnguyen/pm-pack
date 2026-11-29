"""Operating Cadence – các vòng lặp tự động (system / agent) để người & agent luôn informed. Chạy trong src/."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from checklist import put, FILL, HEAD, DARK, SEC, F
import re
import sot

# (loop, tần suất, trigger, đọc từ SoT, system / agent làm, output (ghi vào), ai được informed, human gate, escalate khi, step tham chiếu)
LOOPS = [
 ("Incident", "Realtime", "Alert bắn", "Dashboards, Bug",
  "Mở incident, gom data, đề xuất severity, soạn thông báo cho CS & leadership, nhắc cập nhật mỗi 30 phút, soạn postmortem nháp",
  "Bug, RAID", "On-call, PO, CS & Ops; Leadership nếu Sev1/2", "Incident lead quyết tắt tính năng / thông báo user", "Sev1/2: báo leadership ngay", "Alerting & Incident"),
 ("Daily Pulse", "Daily", "Lịch 9:00", "Dashboards, Experiments",
  "So NSM, input metric, guardrail với ngưỡng; báo experiment nào đã đủ sample; tóm tắt 5 dòng",
  "Product Health", "PO, team", "Không", "Metric vượt ngưỡng hoặc guardrail xấu đi", "Metrics Dashboard"),
 ("Weekly Review", "Weekly", "Lịch thứ 2", "Feedback, Bug, OKR, RAID, Backlog, Tasks, Customer Interviews",
  "Gom feedback & top 3 chủ đề; cập nhật KR on-track/at-risk; nhắc rủi ro tới hạn; kiểm item sprint tới đủ AC/design; đề xuất top 3 cải tiến; mời 1–3 user phỏng vấn",
  "Insights, Backlog, OKR, RAID", "PO, Eng lead, Design, CS lead", "PO chọn cải tiến & chốt sprint với team", "KR at-risk 2 tuần; chủ đề feedback tăng > 30% hoặc liên quan tiền / dữ liệu", "User Feedback & Support"),
 ("Release Follow-up", "Theo sự kiện", "Mỗi release: T0, T+2 tuần, T+6 tuần", "Releases, Experiments, Dashboards, Specs (PRD), OKR",
  "T0: soạn release note & FAQ cho CS / Ops / Marketing. T+2w: readout experiment theo thiết kế. T+6w: post-launch review so với mục tiêu PRD",
  "GTM Updates, Experiments, Product Health, Decision Log", "CS & Ops, Marketing, Data, Head of Product", "Data xác nhận readout; PO quyết ship / tối ưu / sunset", "Guardrail xấu đi; đạt < 70% target", "Post-launch Review"),
 ("Business Review", "Monthly + Quarterly", "Cuối tháng; đầu quý", "OKR, Roadmap, Product Health, RAID, Decision Log, Market & Competitors",
  "Monthly: soạn update leadership (TL;DR, KR, rủi ro, quyết định cần xin) + đề xuất chỉnh roadmap. Quarterly: mở template Strategy, điền sẵn data audit",
  "Roadmap, Strategy, Meeting Minutes", "Leadership, Head of Product, Partner / BU", "PO duyệt & gửi; Head of Product duyệt roadmap / strategy", "Rủi ro mới mức cao; roadmap trễ > 2 tuần", "Engage Leadership"),
]

# (stakeholder, nhận gì, từ loop nào, tần suất, kênh)
INFORMED = [
 ("Leadership", "Incident Sev1/2; update tháng: KR, rủi ro, quyết định cần xin", "Incident, Business Review", "Realtime; monthly", ""),
 ("Engineering", "Incident; item ready cho sprint tới", "Incident, Weekly Review", "Realtime; weekly", ""),
 ("Design", "Top chủ đề feedback, lịch phỏng vấn user", "Weekly Review", "Weekly", ""),
 ("Data & DS", "Experiment đủ sample, readout cần xác nhận", "Daily Pulse, Release Follow-up", "Theo sự kiện", ""),
 ("Marketing", "Release note, kết quả launch", "Release Follow-up", "Mỗi release", ""),
 ("CS & Ops", "Release note & FAQ, script khi incident, phản hồi feedback", "Release Follow-up, Incident, Weekly Review", "Mỗi release; realtime; weekly", ""),
 ("Risk / Legal / Compliance", "Incident liên quan tiền / dữ liệu", "Incident", "Theo sự kiện", ""),
 ("Partner / BU", "Tiến độ phụ thuộc, kết quả", "Business Review", "Monthly", ""),
]


def loops_using(name, idx):
    key = "Specs" if name.startswith("Product Area") else name
    return ", ".join(L[0] for L in LOOPS if re.search(r"(^|[ ,(])" + re.escape(key) + r"($|[ ,)])", L[idx])) or "–"


def source_config(wb):
    w = wb.create_sheet("Source Config"); w.sheet_view.showGridLines = False
    cols = [("#", 5), ("Nhóm", 12), ("Source", 20), ("Chứa gì", 34), ("Tool (điền)", 16), ("🔗 Link (điền)", 28),
            ("Cách kết nối", 15), ("Quyền agent", 13), ("Dữ liệu nhạy cảm?", 11), ("Refresh", 14), ("Owner", 14),
            ("Loop đọc", 26), ("Loop ghi", 24), ("Step đọc", 30), ("Step ghi", 26)]
    for i, (_, wd) in enumerate(cols, 1):
        w.column_dimensions[w.cell(1, i).column_letter].width = wd
    n = len(cols)
    put(w, 1, 1, "SOURCE CONFIG – mỗi loại thông tin 1 nơi lưu, và cách system / agent kết nối", Font(name=F, size=14, bold=True, color="FFFFFF"), DARK, n)
    w.row_dimensions[1].height = 26
    put(w, 2, 1, "Điền ô vàng khi setup. Cách kết nối: API / Connector (MCP) / Export định kỳ / Thủ công. Quyền agent: Read / Read-write / Không. Dữ liệu nhạy cảm = Có → agent chỉ đọc bản đã ẩn danh, không ghi.",
        Font(name=F, size=9, italic=True, color="4B5563"), None, n)
    w.row_dimensions[2].height = 30
    r = 4
    for i, (h, _) in enumerate(cols, 1):
        put(w, r, i, h, Font(name=F, size=10, bold=True), HEAD)
    w.freeze_panes = "D5"
    dv1 = DataValidation(type="list", formula1='"API,Connector (MCP),Export định kỳ,Thủ công"', allow_blank=True)
    dv2 = DataValidation(type="list", formula1='"Read,Read-write,Không"', allow_blank=True)
    dv3 = DataValidation(type="list", formula1='"Có,Không"', allow_blank=True)
    for d in (dv1, dv2, dv3):
        w.add_data_validation(d)
    for k, (g, name, what, owner, freq) in enumerate(sot.SOT, 1):
        r += 1
        vals = [k, g, name, what, "", "", "", "", "", freq, owner,
                loops_using(name, 3), loops_using(name, 5), sot.uses(name, "inp"), sot.uses(name, "out")]
        for i, v in enumerate(vals, 1):
            put(w, r, i, v, Font(name=F, size=10, bold=(i == 3)), FILL if i in (5, 6, 7, 8, 9, 11) else None)
        dv1.add(f"G{r}"); dv2.add(f"H{r}"); dv3.add(f"I{r}")
        w.row_dimensions[r].height = max(30, 14 * (max(len(vals[13]), len(vals[11])) // 28 + 1) + 4)
    w.sheet_properties.pageSetUpPr.fitToPage = True
    w.page_setup.fitToWidth = 1; w.page_setup.fitToHeight = 0; w.page_setup.orientation = "landscape"


def build():
    wb = Workbook()
    ws = wb.active; ws.title = "Loops"; ws.sheet_view.showGridLines = False
    cols = [("#", 5), ("Loop", 18), ("Tần suất", 14), ("Trigger", 18), ("Đọc từ SoT", 24), ("System / agent làm", 40),
            ("Output (ghi vào)", 22), ("Ai được informed", 24), ("Human gate", 26), ("Escalate khi", 24), ("Step tham chiếu", 20),
            ("Owner", 12), ("Kênh / tool", 16), ("Trạng thái", 12)]
    for i, (_, w) in enumerate(cols, 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = w
    n = len(cols)
    put(ws, 1, 1, "OPERATING CADENCE – vòng lặp tự động để người & agent luôn informed", Font(name=F, size=14, bold=True, color="FFFFFF"), DARK, n)
    ws.row_dimensions[1].height = 26
    put(ws, 2, 1, "Không phải quy trình phát triển sản phẩm: đây là hệ thống chạy nền. System / agent làm phần soạn & gom; người chỉ can thiệp ở Human gate hoặc khi Escalate. Ô vàng = điền khi setup (owner, kênh, trạng thái).",
        Font(name=F, size=9, italic=True, color="4B5563"), None, n)
    ws.row_dimensions[2].height = 30
    r = 4
    for i, (h, _) in enumerate(cols, 1):
        put(ws, r, i, h, Font(name=F, size=10, bold=True), HEAD)
    ws.freeze_panes = "C5"
    dv = DataValidation(type="list", formula1='"Chưa setup,Thủ công,Bán tự động,Tự động"', allow_blank=True); ws.add_data_validation(dv)
    for k, L in enumerate(LOOPS, 1):
        r += 1
        vals = [k, *L, "", "", "Chưa setup"]
        for i, v in enumerate(vals, 1):
            put(ws, r, i, v, Font(name=F, size=10, bold=(i == 2)), FILL if i >= 12 else None)
        dv.add(f"N{r}")
        ws.row_dimensions[r].height = max(44, 14 * (len(L[4]) // 38 + 1) + 6)

    w2 = wb.create_sheet("Informed matrix"); w2.sheet_view.showGridLines = False
    cols2 = [("Stakeholder", 22), ("Nhận gì", 44), ("Từ loop", 40), ("Tần suất", 24), ("Kênh (điền)", 24)]
    for i, (_, w) in enumerate(cols2, 1):
        w2.column_dimensions[w2.cell(1, i).column_letter].width = w
    put(w2, 1, 1, "INFORMED MATRIX – ai nhận gì, từ loop nào", Font(name=F, size=14, bold=True, color="FFFFFF"), DARK, 5)
    w2.row_dimensions[1].height = 26
    r = 3
    for i, (h, _) in enumerate(cols2, 1):
        put(w2, r, i, h, Font(name=F, size=10, bold=True), HEAD)
    for row in INFORMED:
        r += 1
        for i, v in enumerate(row, 1):
            put(w2, r, i, v, Font(name=F, size=10, bold=(i == 1)), FILL if i == 5 else None)
        w2.row_dimensions[r].height = 32
    for w in (ws, w2):
        w.sheet_properties.pageSetUpPr.fitToPage = True
        w.page_setup.fitToWidth = 1; w.page_setup.fitToHeight = 0; w.page_setup.orientation = "landscape"
    source_config(wb)
    wb.save("out/0-Operating Cadence.xlsx")


if __name__ == "__main__":
    build()
    print("ok", len(LOOPS))
