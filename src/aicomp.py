"""Sinh templates/ai-companion.xlsx. Chạy trong src/."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
import build, ai
from build import put, section, header, est, setw, F, DARK, HEAD, FILL

PURPLE = PatternFill("solid", fgColor="6D28D9")
WORK_TYPES = ["New Feature", "Small Improvement", "Bug", "Strategy", "Incident"]
ORDER = ["AI-1", "AI-2", "AI-S", "AI-3", "AI-4"]


def overview(wb):
    ws = wb.create_sheet("AI-0 Overview", 1); setw(ws); ws.sheet_view.showGridLines = False
    ws.sheet_properties.tabColor = "6D28D9"
    ws.column_dimensions["A"].width = 12; ws.column_dimensions["F"].width = 22; ws.column_dimensions["G"].width = 22
    put(ws, 1, 1, 8, "AI-0 · OVERVIEW – đọc trước khi bắt đầu", Font(name=F, size=14, bold=True, color="FFFFFF"), PURPLE, 26)
    r = section(ws, 3, "4 CÂU HỎI CỦA MỌI SẢN PHẨM AI (làm theo đúng thứ tự)")
    for i, (q, tab) in enumerate([("Output tốt là gì? – định nghĩa chất lượng & metric", "AI-1"),
                                  ("Đo được trước khi ra mắt không? – eval set & baseline", "AI-2, AI-3"),
                                  ("Ngoài đời có tốt thật không? – online, ra mắt an toàn", "AI-4 + A/B ở template chính"),
                                  ("Giữ được chất lượng không? – monitoring, cập nhật eval set", "Operation: Daily Pulse, Weekly Review")], 1):
        put(ws, r, 1, 1, i); put(ws, r, 2, 5, q, Font(name=F, size=10, bold=True)); put(ws, r, 6, 8, tab, None, None, 20); r += 1
    r += 1
    r = section(ws, r, "4 LOẠI AI (MECE – chọn theo output CUỐI user nhận)")
    r = header(ws, r, [(1, 2, "Loại"), (3, 3, "Output"), (4, 5, "Ví dụ"), (6, 8, "Offline metric tiêu biểu")])
    for a, b, c, d in ai.CLASSIFY:
        put(ws, r, 1, 2, a, Font(name=F, size=10, bold=True)); put(ws, r, 3, 3, b); put(ws, r, 4, 5, c); put(ws, r, 6, 8, d, None, None, max(est(b, 36), est(c, 60), 30)); r += 1
    put(ws, r, 1, 8, ai.CLASSIFY_RULE, Font(name=F, size=9, bold=True, color="6D28D9"), None, 30, box=False); r += 1
    put(ws, r, 1, 8, "Mức tự chủ (trục phụ): " + " → ".join(ai.AUTONOMY) + ". Tự chủ càng cao, AI-4 càng phải chặt.", Font(name=F, size=9, italic=True, color="4B5563"), None, 18, box=False); r += 2
    r = section(ws, r, "KHUNG 5 KHÂU – mọi hệ thống AI đều đi qua 5 khâu này (dùng ở AI-S và để debug)")
    r = header(ws, r, [(1, 1, "Khâu"), (2, 2, "Câu hỏi"), (3, 3, "Ranking"), (4, 4, "Prediction"), (5, 5, "Generation"), (6, 8, "Agent")])
    for k, q, a, b, c, d in ai.PIPELINE:
        put(ws, r, 1, 1, k, Font(name=F, size=9, bold=True)); put(ws, r, 2, 2, q); put(ws, r, 3, 3, a); put(ws, r, 4, 4, b); put(ws, r, 5, 5, c)
        put(ws, r, 6, 8, d, None, None, max(est(a, 30), est(b, 30), est(c, 30), est(d, 40))); r += 1
    put(ws, r, 1, 8, "Ranking, Prediction (và phần lớn Generation) chạy pipeline cố định 1 lượt; Agent lặp nhiều vòng và để model tự quyết bước tiếp theo.", Font(name=F, size=9, italic=True, color="4B5563"), None, 18, box=False); r += 2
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
    ws = wb.create_sheet("0-AI Checklist", 0); ws.sheet_view.showGridLines = False
    ws.sheet_properties.tabColor = "6D28D9"
    for c, w in zip("ABCDEFGHIJ", [5, 9, 54, 16, 30, 12, 12, 12, 24, 24]):
        ws.column_dimensions[c].width = w
    put(ws, 1, 1, 10, "AI COMPANION – chọn 3 ô vàng bên dưới là ra checklist", Font(name=F, size=14, bold=True, color="FFFFFF"), PURPLE, 26)
    put(ws, 2, 1, 10, "Owner: DS / ML lead. Chưa biết chọn loại AI? Xem tab AI-0 (4 loại, chọn theo output cuối user nhận). Mỗi cổng phải ĐẠT trước khi template chính đi tiếp (dòng 🤖).",
        Font(name=F, size=9, italic=True, color="4B5563"), None, 28, box=False)
    r = 4
    cells = {}
    for lab, opts in [("① Loại AI (chính)", ai.AI_TYPES), ("② Loại việc hiện tại", WORK_TYPES), ("③ Mức tự chủ", ai.AUTONOMY)]:
        put(ws, r, 1, 3, lab, Font(name=F, size=11, bold=True), HEAD); put(ws, r, 4, 6, "", Font(name=F, size=11, bold=True), FILL, 22)
        dv = DataValidation(type="list", formula1='"' + ",".join(opts) + '"', allow_blank=True); ws.add_data_validation(dv); dv.add(f"D{r}")
        cells[lab[0]] = f"$D${r}"; r += 1
    for lab in ["Feature / thư mục việc (link)", "Model / component", "DS / ML owner · PO"]:
        put(ws, r, 1, 3, lab, Font(name=F, size=10, bold=True), HEAD); put(ws, r, 4, 10, "", None, FILL, 20); r += 1
    T, W, A = cells["①"], cells["②"], cells["③"]
    prog_row = r; r += 2
    r = section(ws, r, "CHECKLIST – dòng xám = không áp dụng cho lựa chọn của bạn (lọc cột 'Cần làm?' = Cần làm để ẩn)")
    heads = ["#", "Cổng", "Việc", "Loại AI", "Loại việc", "Cần làm?", "Trạng thái", "Eval cổng", "Ghi chú / link output", "Mở hướng dẫn"]
    for i, h in enumerate(heads, 1):
        put(ws, r, i, i, h, Font(name=F, size=10, bold=True), HEAD)
    hdr = r; first = r + 1
    dvs = DataValidation(type="list", formula1='"Chưa làm,Đang làm,Xong,Bỏ qua"', allow_blank=True); ws.add_data_validation(dvs)
    for n, (gate, task, types, wts) in enumerate(ai.ITEMS, 1):
        r += 1
        x = refs[gate]
        tcode = types
        cond_type = (f'OR("{tcode}"="Tất cả",ISNUMBER(SEARCH({T},"{tcode}")))' if tcode != "TỰ ĐỘNG"
                     else f'AND({A}<>"",{A}<>"{ai.AUTONOMY[0]}")')
        cond_wt = f'ISNUMBER(SEARCH({W},"{"|".join(wts)}"))'
        need = f'=IF(OR({T}="",{W}=""),"(chọn ① ②)",IF(AND({cond_type},{cond_wt}),"Cần làm","—"))'
        vals = [n, gate, task, "Tất cả" if tcode == "Tất cả" else ("Mức tự chủ cao" if tcode == "TỰ ĐỘNG" else tcode), ", ".join(wts), need, "Chưa làm", f"='{x['tab']}'!{x['res']}", "", f"→ {x['tab']}"]
        for i, v in enumerate(vals, 1):
            put(ws, r, i, i, v, Font(name=F, size=10, bold=(i == 2), color=("1D4ED8" if i == 10 else None), underline=("single" if i == 10 else None)),
                FILL if i in (7, 9) else None)
        ws.cell(r, 10).hyperlink = f"#'{x['tab']}'!A1"
        dvs.add(f"G{r}")
        ws.row_dimensions[r].height = max(22, est(task, 54), est(", ".join(wts), 30))
    last = r
    rng = f"A{first}:J{last}"
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'$F{first}="—"'], fill=PatternFill("solid", fgColor="E5E7EB"), font=Font(color="9CA3AF")))
    ws.conditional_formatting.add(f"F{first}:F{last}", CellIsRule(operator="equal", formula=['"Cần làm"'], fill=PatternFill("solid", fgColor="EDE9FE")))
    ws.conditional_formatting.add(f"G{first}:G{last}", CellIsRule(operator="equal", formula=['"Xong"'], fill=PatternFill("solid", fgColor="BBF7D0")))
    ws.conditional_formatting.add(f"H{first}:H{last}", CellIsRule(operator="equal", formula=['"PASS"'], fill=PatternFill("solid", fgColor="BBF7D0")))
    ws.auto_filter.ref = f"A{hdr}:J{last}"
    Fr, Gr = f"F{first}:F{last}", f"G{first}:G{last}"
    put(ws, prog_row, 1, 3, "Tiến độ (chỉ tính dòng 'Cần làm')", Font(name=F, size=10, bold=True), HEAD)
    put(ws, prog_row, 4, 4, f'=IFERROR(COUNTIFS({Fr},"Cần làm",{Gr},"Xong")/(COUNTIF({Fr},"Cần làm")-COUNTIFS({Fr},"Cần làm",{Gr},"Bỏ qua")),0)', Font(name=F, size=11, bold=True))
    ws.cell(prog_row, 4).number_format = "0%"
    put(ws, prog_row, 5, 10, f'=COUNTIFS({Fr},"Cần làm",{Gr},"Xong")&" / "&(COUNTIF({Fr},"Cần làm")-COUNTIFS({Fr},"Cần làm",{Gr},"Bỏ qua"))&" việc · cổng PASS: "&COUNTIF(H{first}:H{last},"PASS")&" (chi tiết từng cổng ở tab AI-1 … AI-4)"', Font(name=F, size=10))
    r += 2
    r = section(ws, r, "MỨC ÁP DỤNG CỦA TỪNG CỔNG THEO LOẠI VIỆC (tham chiếu)")
    put(ws, r, 1, 2, "Cổng", Font(name=F, size=9, bold=True), HEAD); put(ws, r, 3, 3, "Đang chọn", Font(name=F, size=9, bold=True), HEAD)
    for i, w in enumerate(WORK_TYPES): put(ws, r, 4 + i, 4 + i, w, Font(name=F, size=9, bold=True), HEAD)
    mh = r; r += 1
    for tid in ORDER:
        put(ws, r, 1, 2, f"{tid} · {build_name(tid)}", Font(name=F, size=9, bold=True))
        put(ws, r, 3, 3, f'=IF({W}="","",INDEX($D{r}:$H{r},MATCH({W},$D${mh}:$H${mh},0)))', Font(name=F, size=9, bold=True, color="6D28D9"))
        h = 24
        for i, w in enumerate(WORK_TYPES):
            v = ai.APPLY[tid][w]; put(ws, r, 4 + i, 4 + i, v, Font(name=F, size=9)); h = max(h, est(v, 16))
        ws.row_dimensions[r].height = h; r += 1
    ws.freeze_panes = f"A{hdr + 1}"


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
