"""Bổ sung cho người mới: bảng ngang, người làm cùng, kết luận mẫu, glossary."""
import ai as _ai

# Step có trường lặp nhiều dòng → hiển thị thành bảng ngang. Mỗi nhóm = danh sách index trường (theo thứ tự trong tpl).
TABLES = {
    "1.2": [[0, 1, 2, 3, 4, 5, 6]], "1.3": [[0, 1, 2, 3, 4, 5, 6]], "1.5": [[0, 2]], "1.6": [[0, 1, 2, 3, 4, 5, 6]],
    "2.3": [[0, 1, 2, 3, 4, 5, 6]], "2.4": [[0, 1, 2, 3, 4, 5, 6, 7]], "2.6": [[3, 4]], "2.7": [[1]],
    "3.3": [[0, 1, 2, 3, 4]], "4.1": [[2, 3]], "4.2": [[1]], "4.3": [[2, 3], [4, 5]],
    "5.3": [[5]], "5.5": [[2, 3, 4]], "6.2": [[0], [4]], "6.4": [[1, 2, 3, 4, 5]], "6.5": [[0, 1, 2, 3, 4, 5]],
}
TABLE_ROWS = 5

COLLAB = {
    "1.1": "Data", "1.2": "Data, Marketing", "1.3": "Data", "1.4": "QA, CS, Eng", "1.5": "Design", "1.6": "Data, lead",
    "2.1": "Head of Product, Growth", "2.2": "Data", "2.3": "Head of Product", "2.4": "Eng lead, Design", "2.5": "Eng lead",
    "2.6": "Eng lead", "2.7": "Cả team",
    "3.1": "Data, CS", "3.2": "Design", "3.3": "Design, Eng", "3.4": "Design, Eng", "3.5": "Eng", "3.6": "Eng, Design, QA",
    "4.1": "QA, Eng", "4.2": "QA", "4.3": "Design", "4.4": "Data", "4.5": "Risk, Legal, Security", "4.6": "Eng, QA, Risk",
    "5.1": "Marketing", "5.2": "Marketing, CS", "5.3": "Eng", "5.4": "Data, Design", "5.5": "Marketing, Data", "5.6": "CS, Ops",
    "6.1": "Data", "6.2": "Eng on-call", "6.3": "Data", "6.4": "CS", "6.5": "Eng lead", "6.6": "Data, Head of Product",
}

CONCL_EX = {
 "1.1": "PMF có tín hiệu ở người đi làm: retention M3 = 31% (curve đi ngang từ M3), Sean Ellis = 41% (n=412). Segment yếu nhất: sinh viên (Sean Ellis 18%).",
 "1.2": "Kênh hiệu quả nhất: Referral (chi phí ~0, retention M1 52%). Ads kém: retention M1 21%, CAC 45k. Nên tăng referral, giảm ads đại trà 30%.",
 "1.3": "4 feature lõi có adoption > 30% MAU; 3 feature dưới 5% → gộp 'Flashcard tự tạo' vào bài học, gỡ 'Thi đấu tuần'. Ưu tiên: đưa Luyện phát âm AI ra cuối bài (retention 61% nhưng chỉ 6% user tìm thấy).",
 "1.4": "Top 3 vấn đề: mất tiến độ (1.2k user/tháng), lỗi gia hạn Premium (400), tải bài chậm (p95 3.1s). Crash-free 99.6%, CSAT 4.1. Ưu tiên sửa mất tiến độ.",
 "1.5": "So với App A, mình hơn ở lộ trình cá nhân hoá, kém ở onboarding (7 bước vs 3). Khoảng trống chưa ai làm tốt: học theo nhóm bạn bè.",
 "1.6": "Top 3 cơ hội: user bỏ học sau tuần 2 (630k user/quý, ước +3% retention M3), onboarding dài (+2% activation), học theo nhóm (chưa đo được). Đề xuất đưa cơ hội 1 vào Strategy vì impact lớn nhất và đã có data.",
 "2.1": "Vision: ai cũng duy trì được thói quen học mỗi ngày. Quý này đặt cược vào lộ trình học tự động và referral bạn học vì 70% user mới rời sau tuần 2. Không làm: gói doanh nghiệp, thêm ngôn ngữ mới.",
 "2.2": "North Star: số bài học hoàn thành / tuần (hiện 1.48M). Input: user active, số ngày học / tuần, bài / ngày. Quý này team tập trung kéo số ngày học / tuần.",
 "2.3": "2 Objective, 5 KR; KR quan trọng nhất: retention tuần 3 từ 38% → 45%.",
 "2.4": "Top 3 item quý này: lộ trình tự động, nút đổi giờ nhắc, rút gọn onboarding (RICE cao nhất, phục vụ KR1). Để sau: học theo nhóm vì confidence 50% và effort 4 person-month.",
 "2.5": "Now: lộ trình tự động, rút gọn onboarding · Next: nhắc học đa kênh · Later: học theo nhóm. Mốc: ra mắt lộ trình 15/01. Rủi ro lịch: API Notification.",
 "2.6": "Capacity BE 9.8 tuần-người/tháng, nhu cầu 12 → thiếu 1 BE trong tháng 1. Phụ thuộc rủi ro nhất: team Notification – API lịch nhắc – hạn 20/12.",
 "2.7": "Sprint goal: user bật được lộ trình học tự động. Cam kết 6 item (34 pts / 85% capacity). Rủi ro: chờ API Notification.",
 "3.1": "User mới đi làm bỏ học sau tuần 2 vì không biết học gì tiếp và quên học; ảnh hưởng ~210k user/tháng, đo bằng retention tuần 3 = 38%.",
 "3.2": "Từ 8 interview: không biết học bài nào tiếp (6/8), push nhắc học bị chìm (6/8), chỉ rảnh buổi tối (5/8). Job chính: 'Khi có 10 phút rảnh, tôi muốn biết ngay nên học gì, để không mất thời gian chọn'.",
 "3.3": "Chọn phương án B (lộ trình tự động + nhắc theo lịch) vì impact ước +7 điểm retention, effort M, rủi ro chính là quyền thông báo. Loại A (email) vì open rate 9%, C (học nhóm) vì effort L.",
 "3.4": "Flow chính 4 bước, từ màn kết thúc bài thứ 3 tới lần nhắc đầu tiên. Edge case quan trọng: user tắt quyền thông báo, đổi múi giờ. Design đã review với Eng và Legal.",
 "3.5": "Khả thi có điều kiện: cần API Notification trước 20/12. Effort 11 tuần-người. Rủi ro kỹ thuật chính: gửi nhắc trùng khi retry → dùng idempotency key.",
 "3.6": "PRD 'Lộ trình học tự động' đã sign-off bởi Eng lead, Design, QA, Legal; scope 7 user story; thành công khi retention tuần 3 từ 38% → 45%.",
 "4.1": "Test plan phủ 7 story / 46 test case, gồm E2E, regression lưu tiến độ, UAT. Ưu tiên test lưu tiến độ và quyền thông báo. Xong trước 10/01.",
 "4.2": "44/46 test case pass; P0 100%; bug mở: Sev1 0, Sev2 0, Sev3 2 (PO đã chấp thuận). UAT pass bởi PO + Content → Đạt.",
 "4.3": "4/5 user tự bật được lộ trình; vấn đề nghiêm trọng: không thấy nút đổi giờ (3/5 user). Cần sửa trước release: đưa nút đổi giờ ra màn lộ trình.",
 "4.4": "Test 'gợi ý sau bài 3' vs không gợi ý trên user mới 14 ngày; metric chính % bật lộ trình, MDE 15% tương đối, cần 17k user/nhóm, chạy 14 ngày. Thắng khi tăng có ý nghĩa và tỉ lệ tắt thông báo không tăng.",
 "4.5": "Đã review với Legal và Security: 3 rủi ro, 2 đã xử lý (màn xin quyền rõ ràng, tối đa 1 thông báo/ngày), 1 chấp nhận có điều kiện. Sign-off: có (Legal, 12/12).",
 "4.6": "Checklist 7/7 pass. Rollout 1% → 10% → 50% → 100%, mỗi bước ≥ 2 ngày. Rollback: tắt flag (on-call BE). Quyết định: Go.",
 "5.1": "Với người đi làm học để thi chứng chỉ, lộ trình tự động giúp duy trì việc học tốt hơn tự đặt báo thức nhờ app chọn sẵn bài và nhắc đúng giờ rảnh. Message chính: 'Mỗi ngày 10 phút, app lo phần còn lại'.",
 "5.2": "Launch 15/01 qua in-app + push + email, mục tiêu 100k user bật lộ trình trong 30 ngày. Owner từng hạng mục đã xác nhận trong RACI.",
 "5.3": "Rollout 1% → 10% → 50% → 100%, mỗi bước tối thiểu 2 ngày. Dừng nếu lỗi lưu tiến độ > 0.5% hoặc tỉ lệ tắt thông báo tăng > 20%. Hiện ở bước 10%.",
 "5.4": "Aha = hoàn thành 3 bài theo lộ trình trong tuần đầu. Activation hiện 11%; drop lớn nhất ở bước chọn giờ (−32%). Thử đề xuất sẵn giờ học để đưa activation lên 15%.",
 "5.5": "Loop chính: user học → mời bạn → bạn học & mời tiếp (hệ số 0.15). Campaign tặng Premium mang 40k user, retention M1 24%. Tiếp tục loop mời bạn, dừng tặng Premium.",
 "5.6": "Đã training 25 người (CS chat, CS email, Content); FAQ 12 câu; kênh escalate #plan-escalation, SLA 2h. Sẵn sàng: có.",
 "6.1": "NSM 1.52M bài (+3% WoW). Input metric bất thường: tỉ lệ hoàn thành bài −4% ở cấp độ B1. Guardrail: ổn.",
 "6.2": "4 alert đang hoạt động, phủ lưu tiến độ, gia hạn Premium, latency, crash. Sự cố kỳ này: 1, MTTR 14 phút. Postmortem: đã có, 3 action.",
 "6.3": "EXP-07 'gợi ý sau bài 3': % bật lộ trình +17% (p = 0.01), guardrail không đổi. Quyết định: ship 100%.",
 "6.4": "Top 3 chủ đề: không đổi được giờ nhắc (230, +40%), bài quá dễ (150, ổn định), lỗi gia hạn (90, −10%). Hành động: nút đổi giờ vào sprint 14, cập nhật FAQ CS.",
 "6.5": "Top 3 cải tiến: nút đổi giờ ra màn lộ trình (kỳ vọng −70% ticket), đề xuất sẵn giờ học (+4% activation), rút gọn onboarding (+2% retention). Đưa nút đổi giờ vào sprint tới.",
 "6.6": "Lộ trình tự động đạt 43% so với target 45% retention tuần 3. Làm tốt: rollout an toàn, 0 sự cố Sev1. Chưa tốt: activation thấp do quyền thông báo. Quyết định: tối ưu thêm 1 quý.",
 "7.1": "Nhịp: weekly tin nhắn + monthly 1 trang. Kỳ này cần leadership quyết: ngân sách push T1 (trước 05/12). Rủi ro cần biết: API Notification trễ 1 tuần.",
 "7.2": "Nhịp: planning 2 tuần, standup hằng ngày, demo cuối sprint. Điểm nghẽn: chờ API Notification. Trade-off đã chốt: bỏ tuỳ chỉnh nhiều khung giờ ở v1.",
 "7.3": "Brief đã gửi cho lộ trình học tự động; đang review vòng 2; vấn đề mở: hiển thị thế nào khi user tắt thông báo.",
 "7.4": "Request đang mở: 2 (retention theo kênh, readout EXP-07); dashboard đã có: NSM, funnel lộ trình; experiment cần readout: EXP-07.",
 "7.5": "Launch sắp tới: lộ trình học tự động 15/01; brief đã gửi 18/12; asset chốt 08/01; campaign đang chạy: referral bạn học.",
 "7.6": "Training gần nhất 10/01 cho 25 CS; chủ đề ticket top tuần: đổi giờ nhắc; escalation đang mở: 0.",
 "7.7": "Đang chờ duyệt: nhắc qua SMS (gửi 02/12, cần trước 16/12). Điều kiện đã cam kết: tối đa 1 thông báo/ngày.",
 "7.8": "Partner: Trường X (chương trình học thêm); cam kết: tài khoản cho 2.000 học sinh trước 01/02; trạng thái: đúng tiến độ.",
 "7.9": "Đã nói chuyện với 12 người đang tự học bằng YouTube; lý do chưa dùng: không tin app giữ được động lực (7/12); tín hiệu: 7/12 để lại số điện thoại nhận bản thử.",
 "7.10": "Tuần này nói chuyện với 3 user; insight mới: user muốn học bù khi lỡ ngày; đã đóng vòng với 5 user góp ý nút đổi giờ.",
}

# Thuật ngữ: (term, giải thích ngắn). Tự gắn vào step nào có nhắc tới.
GLOSSARY = [
 ("PMF", "Product-Market Fit – sản phẩm thật sự đáp ứng nhu cầu của một nhóm user đủ lớn; dấu hiệu rõ nhất là retention đi ngang."),
 ("Retention", "Tỉ lệ user còn dùng sau một khoảng thời gian (vd M1 = sau 1 tháng)."),
 ("Cohort", "Nhóm user bắt đầu cùng thời điểm; retention cohort theo dõi nhóm đó qua thời gian."),
 ("Sean Ellis", "Khảo sát PMF: hỏi 'bạn thất vọng thế nào nếu không dùng được sản phẩm nữa'; ≥ 40% 'rất thất vọng' là có PMF."),
 ("NPS", "Net Promoter Score – mức sẵn sàng giới thiệu sản phẩm (−100 tới 100)."),
 ("CSAT", "Customer Satisfaction – điểm hài lòng sau một lần tương tác/sử dụng."),
 ("Segment", "Nhóm user có đặc điểm chung (nghề nghiệp, hành vi, khu vực…)."),
 ("JTBD", "Jobs-to-be-Done – 'việc' user muốn hoàn thành: Khi [tình huống], tôi muốn [động cơ], để [kết quả]."),
 ("MAU", "Monthly Active Users – số user hoạt động trong tháng."),
 ("CAC", "Customer Acquisition Cost – chi phí để có 1 user mới."),
 ("Funnel", "Chuỗi bước user đi qua (thấy → bấm → làm → hoàn thành); đo tỉ lệ rơi ở mỗi bước."),
 ("Activation", "Tỉ lệ user mới làm được hành động cốt lõi lần đầu (chạm tới giá trị)."),
 ("Aha moment", "Khoảnh khắc user cảm nhận giá trị lần đầu; hành động gắn mạnh với retention."),
 ("North Star", "North Star Metric (NSM) – 1 metric chính phản ánh giá trị user nhận được, dẫn tới doanh thu."),
 ("NSM", "North Star Metric – xem North Star."),
 ("Input metric", "Metric đòn bẩy team tác động trực tiếp được, cộng lại tạo nên North Star."),
 ("Guardrail", "Metric không được xấu đi khi tối ưu metric chính (vd tỉ lệ tắt thông báo, khiếu nại)."),
 ("OKR", "Objectives & Key Results – mục tiêu định tính + 2–4 kết quả đo được."),
 ("KR", "Key Result – kết quả đo được của một Objective (outcome, không phải output)."),
 ("Outcome", "Thay đổi về hành vi / kết quả (vd retention tăng) – khác Output là thứ làm ra (vd ra mắt tính năng)."),
 ("RICE", "Cách chấm ưu tiên: Reach × Impact × Confidence ÷ Effort."),
 ("ICE", "Cách chấm ưu tiên nhanh: Impact × Confidence × Ease."),
 ("Non-goals", "Những việc chủ động KHÔNG làm trong phạm vi này."),
 ("Roadmap", "Kế hoạch làm gì khi nào; nên chia Now / Next / Later và gắn outcome."),
 ("Capacity", "Lượng thời gian thực team có (đã trừ nghỉ, họp, support)."),
 ("Sprint", "Chu kỳ làm việc cố định (thường 2 tuần) với một mục tiêu chung."),
 ("Velocity", "Lượng việc (points) team hoàn thành trung bình mỗi sprint."),
 ("DoD", "Definition of Done – tiêu chí chung để coi một việc là xong."),
 ("PRD", "Product Requirements Document – tài liệu mô tả vấn đề, giải pháp, metric, user story, AC."),
 ("User story", "Mô tả nhu cầu dạng 'Là [user], tôi muốn [việc], để [lợi ích]'."),
 ("AC", "Acceptance Criteria – điều kiện kiểm được (có/không) để nghiệm thu một user story."),
 ("Edge case", "Tình huống bất thường / hiếm (mất mạng, tắt quyền, dữ liệu lạ…)."),
 ("Tracking", "Gắn event để đo hành vi user trong sản phẩm."),
 ("Spike", "Thử nghiệm kỹ thuật ngắn, có timebox, để giảm điều chưa chắc chắn."),
 ("Idempotency", "Gọi lại nhiều lần vẫn chỉ tạo ra một kết quả (chống trùng khi retry)."),
 ("QA", "Quality Assurance – kiểm thử chất lượng."),
 ("UAT", "User Acceptance Testing – người nghiệp vụ / PO nghiệm thu với kịch bản thực tế."),
 ("Regression", "Test lại phần cũ để chắc thay đổi mới không làm hỏng."),
 ("E2E", "End-to-end test – test cả luồng từ đầu tới cuối như user thật."),
 ("Severity", "Mức nghiêm trọng của bug / sự cố: Sev1 (nặng nhất) → Sev4."),
 ("Sev1", "Mức nghiêm trọng cao nhất: sai tiền, lộ dữ liệu, sập flow chính diện rộng."),
 ("Usability test", "Quan sát 5 user thật tự làm task trên prototype / bản build để tìm chỗ khó dùng."),
 ("Prototype", "Bản mô phỏng (thường Figma) để test trước khi code."),
 ("A/B", "A/B test – chia user ngẫu nhiên thành nhóm cũ (A) và nhóm mới (B) để đo impact thật."),
 ("Hypothesis", "Giả thuyết: Nếu [thay đổi] thì [metric] [tăng/giảm] vì [lý do]."),
 ("MDE", "Minimum Detectable Effect – mức thay đổi nhỏ nhất experiment có thể phát hiện; quyết định sample size."),
 ("Sample size", "Số user cần cho mỗi nhóm để kết quả A/B đáng tin."),
 ("SRM", "Sample Ratio Mismatch – nhóm chia không đúng tỉ lệ dự kiến → kết quả A/B không tin được."),
 ("p-value", "Xác suất thấy kết quả như vậy nếu thật ra không có khác biệt; thường cần < 0.05."),
 ("Feature flag", "Công tắc bật/tắt tính năng không cần release lại – dùng để rollout dần và rollback nhanh."),
 ("Rollout", "Mở tính năng dần theo % user (1% → 10% → 50% → 100%)."),
 ("Rollback", "Quay lại trạng thái trước (tắt flag / bản cũ) khi có lỗi."),
 ("Go/No-go", "Quyết định chính thức có release hay không."),
 ("Positioning", "Định vị: sản phẩm tốt nhất ở điều gì, cho ai, so với giải pháp thay thế nào."),
 ("RACI", "Ai Responsible (làm), Accountable (chịu trách nhiệm), Consulted (được hỏi), Informed (được báo)."),
 ("DACI", "Vai trò trong quyết định: Driver, Approver, Contributors, Informed."),
 ("Growth loop", "Cơ chế user cũ tạo ra user mới / quay lại (vd mời bạn), khác funnel một chiều."),
 ("Enablement", "Chuẩn bị cho team nội bộ (CS, Ops…) đủ kiến thức để hỗ trợ user."),
 ("MTTR", "Mean Time To Recovery – thời gian trung bình để khắc phục sự cố."),
 ("Postmortem", "Phân tích sau sự cố (không đổ lỗi): timeline, nguyên nhân gốc, action phòng tránh."),
 ("p95", "95% request nhanh hơn mức này – đo độ chậm của nhóm user chịu ảnh hưởng nhiều."),
 ("Crash-free", "Tỉ lệ phiên dùng app không bị crash."),
 ("WoW", "Week over Week – so với cùng kỳ tuần trước."),
 ("SoT", "Source of Truth – nơi lưu chính thức của một loại thông tin (xem operation/source-config.md)."),
 ("RAID", "SoT ghi Risks, Assumptions, Issues, Dependencies – mỗi dòng có owner và ngày xem lại."),
 ("Product Health", "SoT tổng hợp sức khoẻ sản phẩm định kỳ: PMF, adoption, chất lượng, bất thường."),
 ("Decision Log", "SoT ghi quyết định: nội dung, người quyết, lý do, phương án bị loại."),
 ("Human gate", "Điểm chỉ con người được quyết; agent chỉ đề xuất."),
]

COLLAB.update(_ai.COLLAB)
CONCL_EX.update(_ai.CONCL_EX)
GLOSSARY += [g for g in _ai.GLOSSARY_AI if g[0] not in {t for t, _ in GLOSSARY}]
TABLES.update({})

import re as _re


def terms_in(s):
    blob = " ".join([s["name"], s["q"], s["concl"], s["why"], s["when"], s["inp"], s["out"]]
                    + [" ".join(x) for x in s["tpl"]] + [" ".join(x) for x in s["steps"]] + [" ".join(x) for x in s["rubric"]])
    out = []
    for t, d in GLOSSARY:
        flags = 0 if (len(t) <= 4 and t.isupper()) or t in ("p95", "p-value") else _re.IGNORECASE
        if _re.search(r"(?<![\w-])" + _re.escape(t) + r"(?![\w-])", blob, flags):
            out.append((t, d))
    return out


def layout(s):
    """Trả về (danh sách index trường dọc, danh sách nhóm bảng)."""
    groups = TABLES.get(s["id"], [])
    used = {i for g in groups for i in g}
    return [i for i in range(len(s["tpl"])) if i not in used], groups
