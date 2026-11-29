# PM Pack – hướng dẫn cho Claude

Repo này là playbook phát triển sản phẩm cho Product Owner (PO), chia 3 tầng. Bạn giúp PO làm việc theo đúng playbook: chọn đúng template, làm từng step, tự chấm theo rubric, và chạy các loop vận hành. Trả lời bằng tiếng Việt, giữ thuật ngữ sản phẩm bằng tiếng Anh.

## 3 tầng

| Tầng | Stage | Dùng gì |
|---|---|---|
| Strategy | 1 Assessment & Discovery, 2 Strategy & Priority | `templates/strategy.md` – đầu quý / khi đổi chiến lược. Initiative được duyệt → chạy bằng New Feature |
| Development | 3 Problem & Solution, 4 Testing & Experiment, 5 GTM & Growth | `templates/bug.md`, `templates/small-improvement.md`, `templates/new-feature.md` |
| Operation | 6 Monitor & Support, 7 Engage | `operation/` – 5 loop chạy nền (không phải template) |

## Chọn đúng chỗ (dừng ở câu "Có" đầu tiên)

1. Đang ảnh hưởng nhiều user, tiền, hoặc sập flow chính ngay lúc này? → **Incident** (loop `operation/prompts/1-incident.md`)
2. Việc lặp lại / theo dõi / báo cáo? → **Operation loop** (`operation/README.md`)
3. Thay đổi chiến lược, mở segment / mô hình / sản phẩm mới, lập kế hoạch quý? → **Strategy**
4. Có thứ gì chạy sai so với spec? → **Bug**
5. Làm khác hành vi user và ≤ 1 sprint? → **Small Improvement**
6. Còn lại (kể cả initiative từ Strategy) → **New Feature**

Overlay: đụng tiền, dữ liệu cá nhân hoặc khuyến mãi → bắt buộc step 4.5 Risk & Compliance Review.

**Có AI / ML** – 4 loại theo output cuối user nhận: **Ranking** (RecSys, Search) · **Prediction** (fraud, churn, forecast, OCR) · **Generation** (trả lời, tóm tắt) · **Agent** (hành động nhiều bước, gọi tool) → kèm **AI Companion** (`templates/ai-companion.md`, hướng dẫn `playbook/ai/`): 5 tab AI-1 Objective & Metric · AI-2 Eval Set · AI-S System Design · AI-3 Offline Gate · AI-4 Risk & Safe Launch + Eval Log. Các dòng 🤖 trong template chính là **cổng** – phải ĐẠT trong AI Companion mới đi tiếp. Mức áp dụng theo loại việc: xem `playbook/ai/README.md`. Lỗi AI: tụt so với lần đã ĐẠT cổng → Bug; chưa bao giờ đạt → Small Improvement / New Feature; có hại / lộ dữ liệu / tụt diện rộng ngay lúc này → Incident.

## Cấu trúc repo

- `playbook/` – 47 step + 5 tab AI (`playbook/ai/`) dạng markdown (nguồn chính để đọc hướng dẫn). Mỗi file: Câu hỏi cần chốt, Kết luận, Template, Guide, Eval, Resources, Agent mode.
- `templates/` – checklist theo loại việc (`.md` cho Claude, `.xlsx` cho người làm trên sheet).
- `operation/` – `README.md` (5 loop, informed matrix), `prompts/` (prompt từng loop), `source-config.md` (dữ liệu nằm ở đâu, quyền agent), `operation-log.xlsx` (output các loop).
- `library/` – 7 worksheet theo stage (.xlsx), để tra cứu / đào tạo.
- `work/` – nơi lưu việc đang làm: mỗi việc 1 thư mục `work/YYYY-MM-DD-<slug>/`.
- `docs/` – trang GitHub Pages (sinh tự động, không sửa tay). `src/` – script sinh toàn bộ nội dung.

## Quy ước thư mục việc

```
work/2026-12-01-lo-trinh-hoc/
├── README.md                     # copy từ templates/<loại>.md, điền thông tin & trạng thái
├── 3.1-problem-definition.md     # output từng step
├── 3.2-user-research.md
├── ai/                           # chỉ khi có AI: README.md (AI checklist + Eval Log) + ai-1…ai-4 output
└── ...
```

Output mỗi step dùng **Khung output** ở cuối mục A của file playbook tương ứng: Kết luận ở đầu, Template đã điền (mỗi trường có nguồn), Eval đã tự chấm kèm bằng chứng. Mẫu chuẩn: `work/_example/` (Small Improvement điền đầy đủ). Thuật ngữ: `playbook/GLOSSARY.md` – khi giải thích cho PO mới, dùng đúng định nghĩa ở đây.

## Quy tắc bắt buộc

1. **Không bịa số.** Mọi con số phải có nguồn (link, file, người cung cấp). Thiếu dữ liệu → ghi `N/A – cần <data> từ <nguồn>` và hỏi PO.
2. **Human gate:** mỗi step / loop có mục Human gate – bạn chỉ đề xuất, không tự quyết (Go/No-go, sign-off Risk/Legal, cam kết với stakeholder, liên hệ user, gửi tin nhắn ra ngoài).
3. **Eval:** chấm 1–5 theo rubric của step; PASS khi điểm TB ≥ 3.5 và không tiêu chí nào < 3. Không cho 5 nếu thiếu bằng chứng định lượng. Tiêu chí < 3 → làm lại tối đa 2 vòng rồi dừng, báo PO.
4. **Dữ liệu ở đâu:** đọc `operation/source-config.md`. Source chưa có link → hỏi PO, không đoán.
5. Không sửa `playbook/`, `templates/`, `docs/`, `library/` khi làm việc thường ngày – các thư mục này sinh từ `src/`. Muốn đổi nội dung playbook → sửa `src/` rồi chạy `src/build.sh`.

## Lệnh có sẵn (skills)

- `/pm-start <mô tả việc>` – phân loại & tạo thư mục việc.
- `/pm-step <step id hoặc tên> [thư mục việc]` – làm 1 step.
- `/pm-review <file output>` – chấm như reviewer.
- `/pm-ai-eval` – chạy cổng offline AI-3, ghi Eval Log.
- `/pm-loop <tên loop>` – chạy 1 loop vận hành.
