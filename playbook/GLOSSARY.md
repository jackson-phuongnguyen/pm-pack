# Glossary

Thuật ngữ dùng trong playbook. Mỗi file step cũng có mục *Thuật ngữ trong step này*.

| Thuật ngữ | Nghĩa |
|---|---|
| **A/B** | A/B test – chia user ngẫu nhiên thành nhóm cũ (A) và nhóm mới (B) để đo impact thật. |
| **AC** | Acceptance Criteria – điều kiện kiểm được (có/không) để nghiệm thu một user story. |
| **Activation** | Tỉ lệ user mới làm được hành động cốt lõi lần đầu (chạm tới giá trị). |
| **Aha moment** | Khoảnh khắc user cảm nhận giá trị lần đầu; hành động gắn mạnh với retention. |
| **CAC** | Customer Acquisition Cost – chi phí để có 1 user mới. |
| **Capacity** | Lượng thời gian thực team có (đã trừ nghỉ, họp, support). |
| **Cohort** | Nhóm user bắt đầu cùng thời điểm; retention cohort theo dõi nhóm đó qua thời gian. |
| **Crash-free** | Tỉ lệ phiên dùng app không bị crash. |
| **CSAT** | Customer Satisfaction – điểm hài lòng sau một lần tương tác/sử dụng. |
| **DACI** | Vai trò trong quyết định: Driver, Approver, Contributors, Informed. |
| **Decision Log** | SoT ghi quyết định: nội dung, người quyết, lý do, phương án bị loại. |
| **DoD** | Definition of Done – tiêu chí chung để coi một việc là xong. |
| **E2E** | End-to-end test – test cả luồng từ đầu tới cuối như user thật. |
| **Edge case** | Tình huống bất thường / hiếm (mất mạng, tắt quyền, dữ liệu lạ…). |
| **Enablement** | Chuẩn bị cho team nội bộ (CS, Ops…) đủ kiến thức để hỗ trợ user. |
| **Feature flag** | Công tắc bật/tắt tính năng không cần release lại – dùng để rollout dần và rollback nhanh. |
| **Funnel** | Chuỗi bước user đi qua (thấy → bấm → làm → hoàn thành); đo tỉ lệ rơi ở mỗi bước. |
| **Go/No-go** | Quyết định chính thức có release hay không. |
| **Growth loop** | Cơ chế user cũ tạo ra user mới / quay lại (vd mời bạn), khác funnel một chiều. |
| **Guardrail** | Metric không được xấu đi khi tối ưu metric chính (vd tỉ lệ tắt thông báo, khiếu nại). |
| **Human gate** | Điểm chỉ con người được quyết; agent chỉ đề xuất. |
| **Hypothesis** | Giả thuyết: Nếu [thay đổi] thì [metric] [tăng/giảm] vì [lý do]. |
| **ICE** | Cách chấm ưu tiên nhanh: Impact × Confidence × Ease. |
| **Idempotency** | Gọi lại nhiều lần vẫn chỉ tạo ra một kết quả (chống trùng khi retry). |
| **Input metric** | Metric đòn bẩy team tác động trực tiếp được, cộng lại tạo nên North Star. |
| **JTBD** | Jobs-to-be-Done – 'việc' user muốn hoàn thành: Khi [tình huống], tôi muốn [động cơ], để [kết quả]. |
| **KR** | Key Result – kết quả đo được của một Objective (outcome, không phải output). |
| **MAU** | Monthly Active Users – số user hoạt động trong tháng. |
| **MDE** | Minimum Detectable Effect – mức thay đổi nhỏ nhất experiment có thể phát hiện; quyết định sample size. |
| **MTTR** | Mean Time To Recovery – thời gian trung bình để khắc phục sự cố. |
| **Non-goals** | Những việc chủ động KHÔNG làm trong phạm vi này. |
| **North Star** | North Star Metric (NSM) – 1 metric chính phản ánh giá trị user nhận được, dẫn tới doanh thu. |
| **NPS** | Net Promoter Score – mức sẵn sàng giới thiệu sản phẩm (−100 tới 100). |
| **NSM** | North Star Metric – xem North Star. |
| **OKR** | Objectives & Key Results – mục tiêu định tính + 2–4 kết quả đo được. |
| **Outcome** | Thay đổi về hành vi / kết quả (vd retention tăng) – khác Output là thứ làm ra (vd ra mắt tính năng). |
| **p-value** | Xác suất thấy kết quả như vậy nếu thật ra không có khác biệt; thường cần < 0.05. |
| **p95** | 95% request nhanh hơn mức này – đo độ chậm của nhóm user chịu ảnh hưởng nhiều. |
| **PMF** | Product-Market Fit – sản phẩm thật sự đáp ứng nhu cầu của một nhóm user đủ lớn; dấu hiệu rõ nhất là retention đi ngang. |
| **Positioning** | Định vị: sản phẩm tốt nhất ở điều gì, cho ai, so với giải pháp thay thế nào. |
| **Postmortem** | Phân tích sau sự cố (không đổ lỗi): timeline, nguyên nhân gốc, action phòng tránh. |
| **PRD** | Product Requirements Document – tài liệu mô tả vấn đề, giải pháp, metric, user story, AC. |
| **Product Health** | SoT tổng hợp sức khoẻ sản phẩm định kỳ: PMF, adoption, chất lượng, bất thường. |
| **Prototype** | Bản mô phỏng (thường Figma) để test trước khi code. |
| **QA** | Quality Assurance – kiểm thử chất lượng. |
| **RACI** | Ai Responsible (làm), Accountable (chịu trách nhiệm), Consulted (được hỏi), Informed (được báo). |
| **RAID** | SoT ghi Risks, Assumptions, Issues, Dependencies – mỗi dòng có owner và ngày xem lại. |
| **Regression** | Test lại phần cũ để chắc thay đổi mới không làm hỏng. |
| **Retention** | Tỉ lệ user còn dùng sau một khoảng thời gian (vd M1 = sau 1 tháng). |
| **RICE** | Cách chấm ưu tiên: Reach × Impact × Confidence ÷ Effort. |
| **Roadmap** | Kế hoạch làm gì khi nào; nên chia Now / Next / Later và gắn outcome. |
| **Rollback** | Quay lại trạng thái trước (tắt flag / bản cũ) khi có lỗi. |
| **Rollout** | Mở tính năng dần theo % user (1% → 10% → 50% → 100%). |
| **Sample size** | Số user cần cho mỗi nhóm để kết quả A/B đáng tin. |
| **Sean Ellis** | Khảo sát PMF: hỏi 'bạn thất vọng thế nào nếu không dùng được sản phẩm nữa'; ≥ 40% 'rất thất vọng' là có PMF. |
| **Segment** | Nhóm user có đặc điểm chung (nghề nghiệp, hành vi, khu vực…). |
| **Sev1** | Mức nghiêm trọng cao nhất: sai tiền, lộ dữ liệu, sập flow chính diện rộng. |
| **Severity** | Mức nghiêm trọng của bug / sự cố: Sev1 (nặng nhất) → Sev4. |
| **SoT** | Source of Truth – nơi lưu chính thức của một loại thông tin (xem operation/source-config.md). |
| **Spike** | Thử nghiệm kỹ thuật ngắn, có timebox, để giảm điều chưa chắc chắn. |
| **Sprint** | Chu kỳ làm việc cố định (thường 2 tuần) với một mục tiêu chung. |
| **SRM** | Sample Ratio Mismatch – nhóm chia không đúng tỉ lệ dự kiến → kết quả A/B không tin được. |
| **Tracking** | Gắn event để đo hành vi user trong sản phẩm. |
| **UAT** | User Acceptance Testing – người nghiệp vụ / PO nghiệm thu với kịch bản thực tế. |
| **Usability test** | Quan sát 5 user thật tự làm task trên prototype / bản build để tìm chỗ khó dùng. |
| **User story** | Mô tả nhu cầu dạng 'Là [user], tôi muốn [việc], để [lợi ích]'. |
| **Velocity** | Lượng việc (points) team hoàn thành trung bình mỗi sprint. |
| **WoW** | Week over Week – so với cùng kỳ tuần trước. |