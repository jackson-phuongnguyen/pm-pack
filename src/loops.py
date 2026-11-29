"""Đặc tả 5 loop của tầng Operation: input, prompt, output template, output file, informed."""

LOG_FILE = "operation-log.xlsx"
COMMON_HEAD = ["Ngày cập nhật", "Chạy bởi"]
COMMON_TAIL = ["Escalate?", "Đã informed (ai / kênh)", "Owner xử lý / quyết định", "Link chi tiết"]

RULES = """Quy tắc chung:
- Chỉ dùng dữ liệu đọc được từ input; mỗi con số ghi kèm nguồn. Thiếu dữ liệu thì ghi "N/A – thiếu <source>", không ước đoán.
- Không tự quyết ở human gate; chỉ đề xuất.
- Thêm đúng 1 dòng mới vào cuối tab "{tab}" của file {log}, cột "Ngày cập nhật" = hôm nay (YYYY-MM-DD), "Chạy bởi" = Agent.
- Escalate = Có nếu chạm điều kiện escalate; khi đó tag owner ngay trong tin nhắn.
- Gửi bản tóm tắt ≤ 8 dòng tới {channel}; ghi lại đã gửi cho ai ở cột "Đã informed"."""

LOOPS = [
 dict(key="Incident", tab="Incident", cadence="Realtime", trigger="Alert bắn từ hệ thống giám sát",
  input=["Dashboards (error rate, latency, metric tiền)", "Bug", "Releases (release gần nhất)", "RAID"],
  owner="On-call / Incident lead",
  gate="Incident lead xác nhận severity, quyết tắt tính năng / rollback / thông báo user",
  escalate="Sev1/2, hoặc liên quan tiền / dữ liệu cá nhân → báo leadership + Risk ngay",
  people="On-call, PO, CS & Ops; Leadership & Risk nếu Sev1/2",
  channel="Kênh incident riêng (vd #incident) + tin nhắn trực tiếp leadership khi Sev1/2",
  owner_time="Theo sự cố", sla="Phản hồi ≤ 15 phút",
  fields=[("Incident ID", "INC-2026-031"), ("Phát hiện lúc", "09:42"), ("Mô tả", "Lỗi lưu tiến độ tăng lên 3.2%"),
          ("Severity đề xuất / xác nhận", "Sev2 / Sev2"), ("Flow & số user ảnh hưởng", "Lưu tiến độ · ~1.800 user"),
          ("Release liên quan", "v5.12 (rollout 50%)"), ("Trạng thái", "Đã giảm thiểu"), ("Incident lead", "Anh A"),
          ("Root cause", "Retry gửi trùng request"), ("Action postmortem (owner – hạn)", "Thêm idempotency key – BE A – 10/12")],
  task="""Khi có alert:
1. Mở incident mới: mô tả ngắn, thời điểm phát hiện, flow bị ảnh hưởng, ước tính số user bị ảnh hưởng.
2. Đối chiếu release gần nhất và % rollout; nêu release nghi ngờ (nếu có).
3. Đề xuất severity theo định nghĩa Sev1–Sev4 kèm lý do.
4. Soạn 2 thông báo: (a) cho CS – script trả lời user, (b) cho leadership – tình trạng, impact, phương án.
5. Mỗi 30 phút: nhắc incident lead cập nhật trạng thái, ghi timeline.
6. Khi đã xử lý: soạn postmortem nháp (timeline, root cause, action có owner & hạn) theo format blameless."""),
 dict(key="Daily Pulse", tab="Daily Pulse", cadence="Daily", trigger="Lịch 9:00 mỗi ngày làm việc",
  input=["Dashboards (NSM, input metric, guardrail)", "Experiments (danh sách đang chạy)", "OKR (ngưỡng tham chiếu)", "AI Companion (nếu có AI: metric & ngưỡng AI-1)"],
  owner="PO",
  gate="Không (chỉ thông tin); PO quyết có hành động hay không",
  escalate="Metric vượt ngưỡng cảnh báo, hoặc guardrail xấu đi 2 ngày liên tiếp; AI: tỉ lệ fallback / chi phí vượt ngân sách AI-S",
  people="PO, team sản phẩm",
  channel="Group chat của team (vd #team-product)",
  owner_time="~2 phút/ngày", sla="Trong ngày",
  fields=[("NSM (giá trị · Δ so hôm qua · Δ WoW)", "52.1k bài · +1.2% · +3.0%"), ("Input metrics bất thường", "Tỉ lệ hoàn thành bài −4% WoW"),
          ("Guardrail", "Tắt thông báo 2.1% (ngưỡng 3%) – OK"), ("Experiment đủ sample", "EXP-07 đủ sample, chờ readout"),
          ("AI quality (nếu có AI)", "Fallback 0.4% · latency p95 180ms · không dấu hiệu drift"),
          ("Cần PO làm gì", "Xem drop hoàn thành bài ở cấp độ B1")],
  task="""1. Đọc NSM, input metric và guardrail; so với hôm qua, cùng kỳ tuần trước và ngưỡng đã cấu hình.
2. Chỉ nêu metric lệch khỏi ngưỡng hoặc thay đổi > 2 độ lệch chuẩn; không liệt kê metric bình thường.
3. Kiểm danh sách experiment: cái nào đã đủ sample / tới ngày kết thúc → ghi để Release Follow-up xử lý.
4. Nếu sản phẩm có AI Companion: đọc online metric & guardrail AI-1, latency / chi phí so với ngân sách AI-S, tỉ lệ fallback; nêu dấu hiệu drift (metric giảm dần nhiều ngày).
5. Viết 1 dòng "Cần PO làm gì"; nếu không có gì thì ghi "Không cần hành động"."""),
 dict(key="Weekly Review", tab="Weekly Review", cadence="Weekly", trigger="Lịch thứ 2, 9:30",
  input=["Feedback (CS ticket, in-app, store review)", "Bug", "OKR", "RAID", "Backlog", "Tasks (sprint tới)", "Customer Interviews", "Traces & AI Companion (nếu có AI)"],
  owner="PO",
  gate="PO chọn cải tiến đưa vào sprint; team chốt cam kết sprint",
  escalate="KR at-risk 2 tuần liên tiếp; chủ đề feedback tăng > 30% hoặc liên quan tiền / dữ liệu",
  people="PO, Eng lead, Design, CS lead",
  channel="Group chat của team + ghim vào thread Weekly Review",
  owner_time="30–45 phút/tuần", sla="Trước sprint planning",
  fields=[("Tuần", "2026-W49"), ("Top 3 chủ đề feedback (số · Δ)", "Không đổi được giờ nhắc 230 (+40%) · …"),
          ("KR status", "KR1 on-track 62% · KR2 at-risk"), ("Rủi ro / phụ thuộc tới hạn", "API Notification – hạn 20/12"),
          ("Sprint tới: item chưa sẵn sàng", "2 item thiếu AC"), ("Top 3 cải tiến đề xuất", "Nút đổi giờ ra màn lộ trình (ICE 8) · …"),
          ("User interview tuần này", "3 lịch đã đặt"),
          ("AI: ca lỗi mới từ sampled review", "6/40 mẫu lỗi – 4 ở khâu Retrieve (user mới) → đề xuất thêm vào eval set v2")],
  task="""1. Gom feedback 7 ngày qua từ mọi kênh, gắn tag theo bộ tag cố định, đếm và so với tuần trước; lấy 2 trích dẫn cho mỗi chủ đề top 3.
2. Cập nhật từng KR: giá trị hiện tại, % tiến độ, on-track / at-risk.
3. Liệt kê rủi ro và phụ thuộc trong RAID tới hạn xem lại trong 7 ngày tới.
4. Kiểm item đầu backlog cho sprint tới: thiếu AC, design hay estimate thì liệt kê.
5. Đề xuất top 3 cải tiến (mỗi cái: vấn đề, metric kỳ vọng, điểm ICE, nguồn bằng chứng).
6. Mời 1–3 user phù hợp câu hỏi đang mở để phỏng vấn trong tuần (soạn tin mời, chưa gửi nếu PO chưa duyệt).
7. Nếu sản phẩm có AI: lấy mẫu 20–50 output / trace trong tuần, đánh dấu đạt / lỗi theo định nghĩa "tốt" ở AI-1, xếp lỗi theo 5 khâu (AI-S); đề xuất ca thêm vào eval set (AI-2); chất lượng tụt so với lần đã ĐẠT cổng → đề xuất mở Bug AI."""),
 dict(key="Release Follow-up", tab="Release Follow-up", cadence="Theo sự kiện", trigger="Mỗi release: T0, T+2 tuần, T+6 tuần",
  input=["Releases", "Specs (PRD: mục tiêu & metric)", "Experiments", "Dashboards", "OKR"],
  owner="PO của tính năng",
  gate="Data xác nhận readout; PO quyết ship / tối ưu / sunset (sunset cần Head of Product)",
  escalate="Guardrail xấu đi; kết quả < 70% target ở T+6 tuần",
  people="CS & Ops, Marketing (T0); Data (T+2w); Head of Product (T+6w)",
  channel="T0: kênh CS & Marketing; T+2w / T+6w: group chat team + gửi Head of Product",
  owner_time="30 phút / mốc", sla="Trong 2 ngày làm việc",
  fields=[("Release", "v5.12 – Lộ trình học tự động"), ("Mốc", "T+6w"), ("Mục tiêu (từ PRD)", "Retention tuần 3: 38% → 45%"),
          ("Kết quả thực tế", "43% (dashboard X)"), ("Guardrail", "Tắt thông báo 2.4% – OK"),
          ("Đề xuất", "Tối ưu activation 1 quý"), ("Quyết định & người duyệt", "Tối ưu – Head of Product")],
  task="""Xác định mốc hiện tại của release rồi làm đúng phần của mốc đó:
- T0: soạn release note & FAQ cho CS / Ops / Marketing (tính năng, ai được dùng, % rollout, câu hỏi user hay hỏi, cách xử lý lỗi).
- T+2 tuần: readout experiment theo đúng thiết kế đã đăng ký – kiểm sample & SRM, metric chính, guardrail; không đổi metric.
- T+6 tuần: post-launch review – so kết quả với mục tiêu trong PRD, điều làm tốt / chưa tốt, đề xuất tiếp tục / tối ưu / sunset."""),
 dict(key="Business Review", tab="Business Review", cadence="Monthly + Quarterly", trigger="Ngày làm việc cuối tháng; tuần đầu quý",
  input=["OKR", "Roadmap", "Product Health", "RAID", "Decision Log", "Market & Competitors", "Operation Log (4 tab còn lại)"],
  owner="Head of Product",
  gate="PO / Head of Product duyệt trước khi gửi; Head of Product quyết thay đổi roadmap / strategy",
  escalate="Rủi ro mới mức cao; item roadmap Now trễ > 2 tuần",
  people="Leadership, Head of Product, Partner / BU liên quan",
  channel="Email / tin nhắn tới leadership (sau khi duyệt) + lưu vào Meeting Minutes",
  owner_time="1–2h/tháng", sla="Trước họp review tháng",
  fields=[("Kỳ", "2026-11 (Monthly)"), ("TL;DR (3 dòng)", "KR1 62% on-track; KR2 at-risk do API; cần quyết ngân sách T1"),
          ("KR", "KR1 62% · KR2 41% · KR3 70%"), ("Rủi ro chính", "API Notification trễ 1 tuần"),
          ("Đề xuất chỉnh roadmap", "Lùi 'Học theo nhóm' sang Next"), ("Quyết định cần xin (hạn)", "Ngân sách T1 – trước 05/12")],
  task="""Monthly:
1. Tổng hợp từ Operation Log của tháng (Daily Pulse, Weekly Review, Release Follow-up, Incident): điều gì thay đổi, điều gì cần chú ý.
2. Soạn update cho leadership: TL;DR 3 dòng → KR → rủi ro → quyết định cần xin (kèm phương án & hạn).
3. Đề xuất chỉnh roadmap Now / Next / Later kèm lý do.
Quarterly (thêm):
4. Mở template Strategy, điền sẵn dữ liệu cho các tab Assessment (PMF, channel, adoption, quality, đối thủ) từ dữ liệu của quý."""),
]


def prompt(L):
    inp = "\n".join(f"- {x}" for x in L["input"])
    fields = "; ".join(f for f, _ in L["fields"])
    return f"""Bạn là agent vận hành loop "{L['key']}" của team sản phẩm.
Trigger: {L['trigger']}.

Input (đọc theo Source Config):
{inp}

Nhiệm vụ:
{L['task']}

Output: 1 dòng mới với các cột: {fields}.
Escalate khi: {L['escalate']}.
Human gate (không tự quyết): {L['gate']}.

{RULES.format(tab=L['tab'], log=LOG_FILE, channel=L['channel'])}"""
