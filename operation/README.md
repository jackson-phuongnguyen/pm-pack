# Operation – 5 loop chạy nền

Agent chuẩn bị (gom, so ngưỡng, soạn); owner quyết ở human gate. Mỗi lần chạy ghi 1 dòng vào `operation/operation-log.xlsx` (tab theo loop).

| # | Loop | Nhịp / trigger | Input | Output | Informed people | Informed channel | Owner | Prompt |
|---|---|---|---|---|---|---|---|---|
| 1 | **Incident** | Realtime · Alert bắn từ hệ thống giám sát | Dashboards (error rate, latency, metric tiền), Bug, Releases (release gần nhất), RAID | tab `Incident` + Bug, RAID | On-call, PO, CS & Ops; Leadership & Risk nếu Sev1/2 | Kênh incident riêng (vd #incident) + tin nhắn trực tiếp leadership khi Sev1/2 | On-call / Incident lead | [prompt](prompts/1-incident.md) |
| 2 | **Daily Pulse** | Daily · Lịch 9:00 mỗi ngày làm việc | Dashboards (NSM, input metric, guardrail), Experiments (danh sách đang chạy), OKR (ngưỡng tham chiếu), AI Companion (nếu có AI: metric & ngưỡng AI-1) | tab `Daily Pulse` + Product Health | PO, team sản phẩm | Group chat của team (vd #team-product) | PO | [prompt](prompts/2-daily-pulse.md) |
| 3 | **Weekly Review** | Weekly · Lịch thứ 2, 9:30 | Feedback (CS ticket, in-app, store review), Bug, OKR, RAID, Backlog, Tasks (sprint tới), Customer Interviews, Traces & AI Companion (nếu có AI) | tab `Weekly Review` + Insights, Backlog, OKR, RAID, AI Companion | PO, Eng lead, Design, CS lead | Group chat của team + ghim vào thread Weekly Review | PO | [prompt](prompts/3-weekly-review.md) |
| 4 | **Release Follow-up** | Theo sự kiện · Mỗi release: T0, T+2 tuần, T+6 tuần | Releases, Specs (PRD: mục tiêu & metric), Experiments, Dashboards, OKR | tab `Release Follow-up` + GTM Updates, Experiments, Product Health, Decision Log | CS & Ops, Marketing (T0); Data (T+2w); Head of Product (T+6w) | T0: kênh CS & Marketing; T+2w / T+6w: group chat team + gửi Head of Product | PO của tính năng | [prompt](prompts/4-release-follow-up.md) |
| 5 | **Business Review** | Monthly + Quarterly · Ngày làm việc cuối tháng; tuần đầu quý | OKR, Roadmap, Product Health, RAID, Decision Log, Market & Competitors, Operation Log (4 tab còn lại) | tab `Business Review` + Roadmap, Strategy, Meeting Minutes | Leadership, Head of Product, Partner / BU liên quan | Email / tin nhắn tới leadership (sau khi duyệt) + lưu vào Meeting Minutes | Head of Product | [prompt](prompts/5-business-review.md) |

## Human gate & escalate

- **Incident** – gate: Incident lead xác nhận severity, quyết tắt tính năng / rollback / thông báo user · escalate: Sev1/2, hoặc liên quan tiền / dữ liệu cá nhân → báo leadership + Risk ngay · SLA: Phản hồi ≤ 15 phút · thời gian owner: Theo sự cố
- **Daily Pulse** – gate: Không (chỉ thông tin); PO quyết có hành động hay không · escalate: Metric vượt ngưỡng cảnh báo, hoặc guardrail xấu đi 2 ngày liên tiếp; AI: tỉ lệ fallback / chi phí vượt ngân sách AI-S · SLA: Trong ngày · thời gian owner: ~2 phút/ngày
- **Weekly Review** – gate: PO chọn cải tiến đưa vào sprint; team chốt cam kết sprint · escalate: KR at-risk 2 tuần liên tiếp; chủ đề feedback tăng > 30% hoặc liên quan tiền / dữ liệu · SLA: Trước sprint planning · thời gian owner: 30–45 phút/tuần
- **Release Follow-up** – gate: Data xác nhận readout; PO quyết ship / tối ưu / sunset (sunset cần Head of Product) · escalate: Guardrail xấu đi; kết quả < 70% target ở T+6 tuần · SLA: Trong 2 ngày làm việc · thời gian owner: 30 phút / mốc
- **Business Review** – gate: PO / Head of Product duyệt trước khi gửi; Head of Product quyết thay đổi roadmap / strategy · escalate: Rủi ro mới mức cao; item roadmap Now trễ > 2 tuần · SLA: Trước họp review tháng · thời gian owner: 1–2h/tháng

## Informed matrix

| Stakeholder | Nhận gì | Từ loop | Tần suất |
|---|---|---|---|
| Leadership | Incident Sev1/2; update tháng: KR, rủi ro, quyết định cần xin | Incident, Business Review | Realtime; monthly |
| Engineering | Incident; item ready cho sprint tới | Incident, Weekly Review | Realtime; weekly |
| Design | Top chủ đề feedback, lịch phỏng vấn user | Weekly Review | Weekly |
| Data & DS | Experiment đủ sample, readout cần xác nhận | Daily Pulse, Release Follow-up | Theo sự kiện |
| Marketing | Release note, kết quả launch | Release Follow-up | Mỗi release |
| CS & Ops | Release note & FAQ, script khi incident, phản hồi feedback | Release Follow-up, Incident, Weekly Review | Mỗi release; realtime; weekly |
| Risk / Legal / Compliance | Incident liên quan tiền / dữ liệu | Incident | Theo sự kiện |
| Partner / BU | Tiến độ phụ thuộc, kết quả | Business Review | Monthly |

Nguồn dữ liệu: [`source-config.md`](source-config.md)