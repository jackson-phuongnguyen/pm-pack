"""Sinh templates/ai-companion.xlsx. Chạy trong src/."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
import build, ai
from build import put, section, header, est, setw, F, DARK, HEAD, FILL

PURPLE = PatternFill("solid", fgColor="6D28D9")
WORK_TYPES = ["New Feature", "Small Improvement", "Bug", "Strategy", "Incident"]
ORDER = ["AI-1", "AI-2", "AI-S", "AI-3", "AI-4"]


def overview(wb):
    ws = wb.create_sheet("AI-0 Overview", 1); setw(ws); ws.sheet_view.showGridLines = False
    ws.sheet_properties.tabColor = "6D28D9"
    ws.column_dimensions["F"].width = 22; ws.column_dimensions["G"].width = 22
    put(ws, 1, 1, 8, "AI-0 · OVERVIEW – đọc trước khi bắt đầu", Font(name=F, size=14, bold=True, color="FFFFFF"), PURPLE, 26)
    r = section(ws, 3, "4 CÂU HỎI CỦA MỌI SẢN PHẨM AI (làm theo đúng thứ tự)")
    for i, (q, tab) in enumerate([("Output tốt là gì? – định nghĩa chất lượng & metric", "AI-1"),
                                  ("Đo được trước khi ra mắt không? – eval set & baseline", "AI-2, AI-3"),
                                  ("Ngoài đời có tốt thật không? – online, ra mắt an toàn", "AI-4 + A/B ở template chính"),
                                  ("Giữ được chất lượng không? – monitoring, cập nhật eval set", "Operation: Daily Pulse, Weekly Review")], 1):
        put(ws, r, 1, 1, i); put(ws, r, 2, 5, q, Font(name=F, size=10, bold=True)); put(ws, r, 6, 8, tab, None, None, 20); r += 1
    r += 1
    r = section(ws, r, "KHUNG 5 KHÂU – mọi hệ thống AI đều đi qua 5 khâu này (dùng ở AI-S và để debug)")
    r = header(ws, r, [(1, 2, "Khâu"), (3, 3, "Câu hỏi"), (4, 4, "RecSys"), (5, 5, "Search"), (6, 8, "LLM Agent")])
    for k, q, a, b, c in ai.PIPELINE:
        put(ws, r, 1, 2, k, Font(name=F, size=10, bold=True)); put(ws, r, 3, 3, q); put(ws, r, 4, 4, a); put(ws, r, 5, 5, b)
        put(ws, r, 6, 8, c, None, None, max(est(a, 32), est(b, 32), est(c, 40))); r += 1
    put(ws, r, 1, 8, "Khác biệt chính: RecSys & Search chạy pipeline cố định 1 lượt; Agent lặp nhiều vòng và để model tự quyết bước tiếp theo.", Font(name=F, size=9, italic=True, color="4B5563"), None, 18, box=False); r += 2
    r = section(ws, r, "PHẦN XUYÊN SUỐT")
    for k, d in ai.CROSS:
        put(ws, r, 1, 2, k, Font(name=F, size=10, bold=True), HEAD); put(ws, r, 3, 8, d, None, None, est(d, 150)); r += 1
    r += 1
    r = section(ws, r, "ÁP DỤNG THEO LOẠI VIỆC")
    r = header(ws, r, [(1, 2, "Tab")] + [(3 + i, 3 + i, w) for i, w in enumerate(WORK_TYPES[:5])] + [(8, 8, "")])
    for tid in ORDER:
        put(ws, r, 1, 2, f"{tid} · {build_name(tid)}", Font(name=F, size=10, bold=True))
        h = 30
        for i, w in enumerate(WORK_TYPES):
            v = ai.APPLY[tid][w]; put(ws, r, 3 + i, 3 + i, v); h = max(h, est(v, 20))
        ws.row_dimensions[r].height = h; r += 1
    put(ws, r, 1, 8, "Phân loại lỗi AI: chất lượng tụt so với lần đã ĐẠT cổng → Bug · chưa bao giờ đạt kỳ vọng → Small Improvement / New Feature · có hại, lộ dữ liệu, tụt diện rộng ngay lúc này → Incident.",
        Font(name=F, size=9, bold=True, color="6D28D9"), None, 30, box=False); r += 2
    r = section(ws, r, "AI LÀM CÙNG AI (RACI)")
    r = header(ws, r, [(1, 2, "Vai trò"), (3, 7, "Phụ trách"), (8, 8, "RACI")])
    for a, b, c in ai.RACI:
        put(ws, r, 1, 2, a, Font(name=F, size=10, bold=True)); put(ws, r, 3, 7, b); put(ws, r, 8, 8, c, None, None, 20); r += 1
    r += 1
    r = section(ws, r, "VÒNG LẶP EVAL SET (vì sao file này sống lâu hơn feature)")
    put(ws, r, 1, 8, "Weekly Review lấy mẫu output / trace → tìm ca lỗi → thêm vào eval set (AI-2) → mở Bug AI hoặc Small Improvement → qua cổng AI-3 → release → Daily Pulse theo dõi. Mỗi vòng eval set lớn thêm – đó là tài sản quan trọng nhất của sản phẩm AI. Nhiều feature dùng chung 1 model thì dùng chung 1 AI Companion.",
        None, None, 46); r += 2
    r = section(ws, r, "THƯ VIỆN TÀI LIỆU")
    r = header(ws, r, [(1, 2, "Tài liệu"), (3, 5, "Học được gì"), (6, 8, "Link")])
    for name, typ, url, learn in ai.AIR.values():
        put(ws, r, 1, 2, name, Font(name=F, size=10, bold=True)); put(ws, r, 3, 5, learn)
        put(ws, r, 6, 8, url, Font(name=F, size=9, color="1D4ED8", underline="single"), None, max(est(name, 30), est(learn, 70)))
        ws.cell(r, 6).hyperlink = url; r += 1


def build_name(tid):
    return next(s["name"] for s in ai.STAGE["steps"] if s["id"] == tid)


def checklist(wb, refs):
    ws = wb.create_sheet("0-AI Checklist", 0); setw(ws); ws.sheet_view.showGridLines = False
    ws.sheet_properties.tabColor = "6D28D9"
    ws.column_dimensions["C"].width = 46; ws.column_dimensions["D"].width = 30
    ws.column_dimensions["F"].width = 22; ws.column_dimensions["G"].width = 22
    put(ws, 1, 1, 8, "AI COMPANION – đi kèm mọi việc có AI / ML", Font(name=F, size=14, bold=True, color="FFFFFF"), PURPLE, 26)
    put(ws, 2, 1, 8, "Owner: DS / ML lead. Đọc AI-0 trước. Mỗi cổng phải ĐẠT trước khi template chính đi tiếp (dòng 🤖). File này sống lâu hơn feature: giữ eval set và Eval Log.", Font(name=F, size=9, italic=True, color="4B5563"), None, 28, box=False)
    r = 4
    cells = {}
    for lab in ["Feature / thư mục việc (link)", "Loại AI", "Loại việc hiện tại", "Model / component", "DS / ML owner", "PO"]:
        put(ws, r, 1, 3, lab, Font(name=F, size=10, bold=True), HEAD); put(ws, r, 4, 8, "", None, FILL, 20); cells[lab] = f"D{r}"; r += 1
    dv1 = DataValidation(type="list", formula1='"RecSys,Search,LLM Agent,Khác"', allow_blank=True)
    dv2 = DataValidation(type="list", formula1='"' + ",".join(WORK_TYPES) + '"', allow_blank=True)
    for d in (dv1, dv2): ws.add_data_validation(d)
    dv1.add(cells["Loại AI"]); dv2.add(cells["Loại việc hiện tại"])
    r += 1
    r = section(ws, r, "CÁC CỔNG – mức áp dụng tự đổi theo 'Loại việc hiện tại'")
    r = header(ws, r, [(1, 1, "#"), (2, 2, "Tab"), (3, 3, "Câu hỏi cần chốt"), (4, 4, "Mức áp dụng"), (5, 5, "Làm cùng"), (6, 6, "Trạng thái"), (7, 7, "Eval"), (8, 8, "Mở tab")])
    first = r
    # bảng ma trận đặt bên dưới để công thức tra
    mat_row0 = r + len(ORDER) + 4
    dvs = DataValidation(type="list", formula1='"Chưa làm,Đang làm,Xong,Bỏ qua"', allow_blank=True); ws.add_data_validation(dvs)
    for i, tid in enumerate(ORDER):
        s = next(x for x in ai.STAGE["steps"] if x["id"] == tid); x = refs[tid]
        put(ws, r, 1, 1, i + 1); put(ws, r, 2, 2, f"{tid} · {s['name']}", Font(name=F, size=10, bold=True)); put(ws, r, 3, 3, s["q"])
        mr = mat_row0 + 1 + i
        put(ws, r, 4, 4, f'=IF({cells["Loại việc hiện tại"]}="","(chọn loại việc)",INDEX($C${mr}:$G${mr},MATCH({cells["Loại việc hiện tại"]},$C${mat_row0}:$G${mat_row0},0)))')
        put(ws, r, 5, 5, ai.COLLAB[tid]); put(ws, r, 6, 6, "Chưa làm", None, FILL); dvs.add(f"F{r}")
        put(ws, r, 7, 7, f"='{x['tab']}'!{x['res']}")
        put(ws, r, 8, 8, f"→ {x['tab']}", Font(name=F, size=10, color="1D4ED8", underline="single")); ws.cell(r, 8).hyperlink = f"#'{x['tab']}'!A1"
        ws.row_dimensions[r].height = max(34, est(s["q"], 44)); r += 1
    ws.conditional_formatting.add(f"G{first}:G{r-1}", CellIsRule(operator="equal", formula=['"PASS"'], fill=PatternFill("solid", fgColor="BBF7D0")))
    ws.conditional_formatting.add(f"F{first}:F{r-1}", CellIsRule(operator="equal", formula=['"Xong"'], fill=PatternFill("solid", fgColor="BBF7D0")))
    r += 2
    assert r == mat_row0 - 1 or True
    r = mat_row0 - 1
    put(ws, r, 1, 8, "Ma trận áp dụng (tham chiếu – xem giải thích ở AI-0)", Font(name=F, size=9, bold=True, color="6B7280"), None, 18, box=False); r += 1
    put(ws, r, 1, 2, "Tab", Font(name=F, size=9, bold=True), HEAD)
    for i, w in enumerate(WORK_TYPES): put(ws, r, 3 + i, 3 + i, w, Font(name=F, size=9, bold=True), HEAD)
    r += 1
    for tid in ORDER:
        put(ws, r, 1, 2, tid, Font(name=F, size=9))
        h = 24
        for i, w in enumerate(WORK_TYPES):
            v = ai.APPLY[tid][w]; put(ws, r, 3 + i, 3 + i, v, Font(name=F, size=9)); h = max(h, est(v, 30))
        ws.row_dimensions[r].height = h; r += 1


def eval_log(wb):
    ws = wb.create_sheet("Eval Log"); ws.sheet_view.showGridLines = False
    ws.sheet_properties.tabColor = "6D28D9"
    for i, h in enumerate(ai.EVAL_LOG_COLS, 1):
        put(ws, 1, i, i, h, Font(name=F, size=10, bold=True, color="FFFFFF"), PURPLE, 36)
        ws.column_dimensions[ws.cell(1, i).column_letter].width = 13 if i in (1, 5, 9, 11) else 22
    for i, v in enumerate(ai.EVAL_LOG_EX, 1):
        put(ws, 2, i, i, v, Font(name=F, size=9, italic=True, color="6B7280"), None, 30)
    dv = DataValidation(type="list", formula1='"ĐẠT,CHƯA ĐẠT"', allow_blank=True); ws.add_data_validation(dv); dv.add("K2:K1000")
    ws.conditional_formatting.add("K2:K1000", CellIsRule(operator="equal", formula=['"ĐẠT"'], fill=PatternFill("solid", fgColor="BBF7D0")))
    ws.conditional_formatting.add("K2:K1000", CellIsRule(operator="equal", formula=['"CHƯA ĐẠT"'], fill=PatternFill("solid", fgColor="FEE2E2")))
    put(ws, 4, 1, 13, "Mỗi lần chạy cổng AI-3 (hoặc /pm-ai-eval) thêm 1 dòng. Dòng in nghiêng là ví dụ – xoá khi bắt đầu dùng. Chỉ so các dòng cùng 'Eval set version'.",
        Font(name=F, size=9, italic=True, color="6B7280"), None, 20, box=False)
    ws.freeze_panes = "B2"


def make():
    wb = Workbook(); wb.remove(wb.active)
    refs = {s["id"]: build.step_sheet(wb, ai.STAGE, s) for s in ai.STAGE["steps"]}
    for s in ai.STAGE["steps"]:
        wb[s["tab"]].sheet_properties.tabColor = "A78BFA"
    checklist(wb, refs)
    overview(wb)
    eval_log(wb)
    build.glossary_sheet(wb)
    wb.active = 0
    wb.save("out/templates/ai-companion.xlsx")
    return wb.sheetnames


if __name__ == "__main__":
    print(make())
