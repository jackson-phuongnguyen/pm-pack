"""Operating Cadence – các vòng lặp tự động (system / agent) để người & agent luôn informed. Chạy trong src/."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from checklist import put, FILL, HEAD, DARK, SEC, F
import re
import sot

from loops import LOOPS, prompt, LOG_FILE, COMMON_HEAD, COMMON_TAIL
WRITES = {"Incident": "Bug, RAID", "Daily Pulse": "Product Health", "Weekly Review": "Insights, Backlog, OKR, RAID",
          "Release Follow-up": "GTM Updates, Experiments, Product Health, Decision Log", "Business Review": "Roadmap, Strategy, Meeting Minutes"}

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
    out = []
    for L in LOOPS:
        text = ", ".join(L["input"]) if idx == 3 else WRITES[L["key"]]
        if re.search(r"(^|[ ,(])" + re.escape(key) + r"($|[ ,)])", text):
            out.append(L["key"])
    return ", ".join(out) or "–"


def source_config(wb):
    w = wb.create_sheet("Source Config", 2); w.sheet_view.showGridLines = False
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


def loop_sheet(wb, i, L):
    w = wb.create_sheet(f"L{i}-{L['key']}")
    w.sheet_view.showGridLines = False
    w.column_dimensions["A"].width = 26; w.column_dimensions["B"].width = 60; w.column_dimensions["C"].width = 40
    put(w, 1, 1, f"LOOP {i} · {L['key'].upper()}", Font(name=F, size=14, bold=True, color="FFFFFF"), DARK, 3)
    w.row_dimensions[1].height = 26
    r = 3
    rows = [("Nhịp", L["cadence"]), ("Trigger", L["trigger"]), ("Input (Source Config)", "\n".join(L["input"])),
            ("Output file / tab", f"{LOG_FILE} → tab \"{L['tab']}\" (mỗi lần chạy 1 dòng, có Ngày cập nhật)"),
            ("Ghi thêm vào SoT", WRITES[L["key"]]),
            ("Informed people", L["people"]), ("Informed channel", L["channel"]),
            ("Owner", L["owner"]), ("Human gate", L["gate"]), ("Escalate khi", L["escalate"]),
            ("SLA owner phản hồi", L["sla"]), ("Thời gian owner", L["owner_time"])]
    for a, b in rows:
        put(w, r, 1, a, Font(name=F, size=10, bold=True), HEAD); put(w, r, 2, b, None, None, 3)
        w.row_dimensions[r].height = max(20, 15 * (b.count("\n") + 1 + len(b) // 95))
        r += 1
    put(w, r, 1, "Kênh thực tế (điền)", Font(name=F, size=10, bold=True), HEAD); put(w, r, 2, "", None, FILL, 3); r += 1
    put(w, r, 1, "Owner thực tế (điền)", Font(name=F, size=10, bold=True), HEAD); put(w, r, 2, "", None, FILL, 3); r += 2
    put(w, r, 1, "OUTPUT TEMPLATE", Font(name=F, size=11, bold=True, color="1E3A8A"), SEC, 3); r += 1
    put(w, r, 1, "Cột", Font(name=F, size=10, bold=True), HEAD); put(w, r, 2, "Ví dụ", Font(name=F, size=10, bold=True), HEAD, 3); r += 1
    for f, ex in [("Ngày cập nhật", "2026-11-30"), ("Chạy bởi", "Agent")] + L["fields"] + [("Escalate?", "Không"), ("Đã informed (ai / kênh)", L["people"]), ("Owner xử lý / quyết định", "(owner điền)"), ("Link chi tiết", "https://…")]:
        put(w, r, 1, f, Font(name=F, size=10, bold=True)); put(w, r, 2, ex, Font(name=F, size=10, italic=True, color="374151"), None, 3); r += 1
    r += 1
    put(w, r, 1, "PROMPT (copy dùng ngay cho agent / scheduled task)", Font(name=F, size=11, bold=True, color="1E3A8A"), SEC, 3); r += 1
    put(w, r, 1, "Chọn cả khối dưới (cột A) rồi copy – mỗi dòng prompt nằm 1 ô.", Font(name=F, size=9, italic=True, color="6B7280"), None, 3, ); r += 1
    grey = PatternFill("solid", fgColor="F9FAFB")
    for line in prompt(L).split("\n"):
        put(w, r, 1, line, Font(name="Courier New", size=9), grey, 3)
        w.row_dimensions[r].height = 13 * (1 + len(line) // 125) + 2
        r += 1
    w.sheet_properties.pageSetUpPr.fitToPage = True
    w.page_setup.fitToWidth = 1; w.page_setup.fitToHeight = 0


def build():
    wb = Workbook()
    ws = wb.active; ws.title = "Loops"; ws.sheet_view.showGridLines = False
    cols = [("#", 5), ("Loop", 18), ("Nhịp", 16), ("Trigger", 24), ("Input", 34), ("Output file / tab", 30),
            ("Informed people", 30), ("Informed channel", 30), ("Owner", 18), ("Human gate", 30), ("Chi tiết", 18), ("Trạng thái", 13)]
    for i, (_, w) in enumerate(cols, 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = w
    n = len(cols)
    put(ws, 1, 1, "OPERATING CADENCE – 5 loop chạy nền để người & agent luôn informed", Font(name=F, size=14, bold=True, color="FFFFFF"), DARK, n)
    ws.row_dimensions[1].height = 26
    put(ws, 2, 1, f"Agent chuẩn bị (gom, so ngưỡng, soạn); owner quyết ở human gate. Mỗi loop ghi 1 dòng/lần chạy vào {LOG_FILE}. Prompt & output template chi tiết ở tab L1–L5.",
        Font(name=F, size=9, italic=True, color="4B5563"), None, n)
    ws.row_dimensions[2].height = 28
    r = 4
    for i, (h, _) in enumerate(cols, 1):
        put(ws, r, i, h, Font(name=F, size=10, bold=True), HEAD)
    ws.freeze_panes = "C5"
    dv = DataValidation(type="list", formula1='"Chưa setup,Thủ công,Bán tự động,Tự động"', allow_blank=True); ws.add_data_validation(dv)
    for k, L in enumerate(LOOPS, 1):
        r += 1
        vals = [k, L["key"], L["cadence"], L["trigger"], ", ".join(L["input"]), f"{LOG_FILE} → {L['tab']}",
                L["people"], L["channel"], L["owner"], L["gate"], f"→ L{k}-{L['key']}", "Chưa setup"]
        for i, v in enumerate(vals, 1):
            c = put(ws, r, i, v, Font(name=F, size=10, bold=(i == 2), color="1D4ED8" if i == 11 else None, underline="single" if i == 11 else None), FILL if i == 12 else None)
        ws.cell(r, 11).hyperlink = f"#'L{k}-{L['key']}'!A1"
        dv.add(f"L{r}")
        ws.row_dimensions[r].height = 58
    for k, L in enumerate(LOOPS, 1):
        loop_sheet(wb, k, L)
    w2 = wb.create_sheet("Informed matrix", 1); w2.sheet_view.showGridLines = False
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




def build_log():
    wb = Workbook()
    ws = wb.active; ws.title = "README"; ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 24; ws.column_dimensions["B"].width = 90
    put(ws, 1, 1, "OPERATION LOG – output của 5 loop", Font(name=F, size=14, bold=True, color="FFFFFF"), DARK, 2)
    ws.row_dimensions[1].height = 26
    put(ws, 3, 1, "Cách dùng", Font(name=F, size=10, bold=True), HEAD)
    put(ws, 3, 2, "Mỗi lần loop chạy, agent thêm 1 dòng MỚI NHẤT Ở TRÊN CÙNG (ngay dưới tiêu đề) của tab tương ứng, cột đầu là Ngày cập nhật. Owner điền cột 'Owner xử lý / quyết định'. Dòng in nghiêng là ví dụ – xoá khi bắt đầu dùng.")
    ws.row_dimensions[3].height = 44
    r = 5
    for L in LOOPS:
        put(ws, r, 1, L["tab"], Font(name=F, size=10, bold=True, color="1D4ED8", underline="single")); ws.cell(r, 1).hyperlink = f"#'{L['tab']}'!A1"
        put(ws, r, 2, f"{L['cadence']} · {L['trigger']} · Owner: {L['owner']}"); r += 1
    for L in LOOPS:
        w = wb.create_sheet(L["tab"]); w.sheet_view.showGridLines = False
        heads = COMMON_HEAD + [f for f, _ in L["fields"]] + COMMON_TAIL
        ex = ["2026-11-30", "Agent"] + [e for _, e in L["fields"]] + ["Không", L["people"], "", "https://…"]
        for i, h in enumerate(heads, 1):
            put(w, 1, i, h, Font(name=F, size=10, bold=True, color="FFFFFF"), DARK)
            w.column_dimensions[w.cell(1, i).column_letter].width = 14 if i <= 2 else (24 if i > len(heads) - 4 else 28)
        w.row_dimensions[1].height = 34
        for i, v in enumerate(ex, 1):
            put(w, 2, i, v, Font(name=F, size=9, italic=True, color="6B7280"), FILL if heads[i - 1] == "Owner xử lý / quyết định" else None)
        w.row_dimensions[2].height = 42
        dv = DataValidation(type="list", formula1='"Có,Không"', allow_blank=True); w.add_data_validation(dv)
        col = w.cell(1, len(heads) - 3).column_letter
        dv.add(f"{col}2:{col}1000")
        w.freeze_panes = "C2"
    wb.save("out/operation-log.xlsx")


if __name__ == "__main__":
    build()
    build_log()
    print("ok", len(LOOPS))
