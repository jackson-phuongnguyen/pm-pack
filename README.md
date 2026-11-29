# PM Pack – Product Development Playbook

**Xem online:** https://jackson-phuongnguyen.github.io/pm-pack/

## 3 tầng

| Tầng | Stage | Dùng gì | File |
|---|---|---|---|
| **1 · Strategy** | 1. Assessment & Discovery, 2. Strategy & Priority | Template Strategy – đầu quý / khi đổi chiến lược. Initiative được duyệt → chạy bằng New Feature | [`files/strategy/strategy.xlsx`](files/strategy/strategy.xlsx) |
| **2 · Development** | 3. Problem & Solution, 4. Testing & Experiment, 5. GTM & Growth | Template theo loại việc – mỗi việc copy 1 file | [`bug`](files/development/bug.xlsx) · [`small-improvement`](files/development/small-improvement.xlsx) · [`new-feature`](files/development/new-feature.xlsx) |
| **3 · Operation** | 6. Monitor & Support, 7. Engage | Operating Cadence – vòng lặp chạy nền (system / agent) để người & agent luôn informed. Không phải template | [`files/operation/operating-cadence.xlsx`](files/operation/operating-cadence.xlsx) |

Dùng chung: [`files/source-of-truth-directory.xlsx`](files/source-of-truth-directory.xlsx) – nơi lưu từng loại thông tin (điền link & owner).
Thư viện tra cứu / đào tạo: [`files/library/`](files/library/) – 7 worksheet theo stage, 47 step.

Mỗi template = sheet **Checklist** + các tab step (Câu hỏi cần chốt, Template, Guide, Eval 1–5, Resources, Agent mode).

## Chọn đúng chỗ (dừng ở câu "Có" đầu tiên)

1. Đang ảnh hưởng nhiều user, tiền, hoặc sập flow chính ngay lúc này? → **Incident** (Operation – loop Incident response)
2. Việc lặp lại / theo dõi / báo cáo? → **Operating Cadence**
3. Thay đổi chiến lược, mở segment / mô hình / sản phẩm mới, lập kế hoạch quý? → **Strategy**
4. Có thứ gì chạy sai so với spec? → **Bug**
5. Làm khác hành vi user và ≤ 1 sprint? → **Small Improvement**
6. Còn lại (kể cả initiative từ Strategy) → **New Feature**

Overlay: đụng tiền, dữ liệu cá nhân hoặc khuyến mãi → bắt buộc Risk & Compliance Review.

## Sửa nội dung & build lại

Nội dung: `src/stage1.py` … `src/stage7.py` (step), `src/res.py` (tài liệu học), `src/checklist.py` (template theo loại việc), `src/cadence.py` (loops), `src/sot.py` (SoT).

```bash
cd src && mkdir -p out
for i in 1 2 3 4 5 6 7; do
  name=$(python -c "import stage$i as m; print(f'{m.STAGE[\"num\"]}-{m.STAGE[\"name\"]}')")
  python build.py stage$i "out/$name.xlsx"
done
python sot.py && python templates.py && python site.py
cd .. && rm -rf files index.html && cp -r src/site/. .
```

Cần `openpyxl`.
