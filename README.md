# PM Pack – Product Development Playbook

Quy trình phát triển sản phẩm 7 stage, 47 step. Mỗi step có: Câu hỏi cần chốt, Template output, Guide từng bước, Eval 1–5, Resources và Agent mode.

- **Xem online:** https://jackson-phuongnguyen.github.io/pm-pack/
- **Bắt đầu từ đây – Checklist theo loại việc:** [`files/0-checklist-theo-loai-viec.xlsx`](files/0-checklist-theo-loai-viec.xlsx) – Sự cố, Bug, Cải tiến nhỏ, Tính năng mới, Big bet, Nhịp định kỳ.
- **Source of Truth Directory:** [`files/0-source-of-truth-directory.xlsx`](files/0-source-of-truth-directory.xlsx) – template, tự điền link & owner.
- **Worksheet (.xlsx):** thư mục [`files/`](files/) – import được vào Google Sheets / Excel / Lark Sheets.

| # | Stage | Output | PIC | Tần suất |
|---|---|---|---|---|
| 1 | Assessment & Discovery | Product Audit | Product Owner | Quarterly |
| 2 | Strategy & Priority | Product Strategy | Head of Product | Quarterly |
| 3 | Problem & Solution | Product Spec | Product Owner | Weekly |
| 4 | Testing & Experiment | Quality Checklist | Product Owner | Weekly |
| 5 | GTM & Growth | GTM Checklist | Product Owner | Weekly |
| 6 | Monitor & Support | PMF Tracker | Product Owner | Daily |
| 7 | Engage | Decision Log | Product Owner | Daily |

## Sửa nội dung

Nội dung nằm trong `src/stage1.py` … `src/stage7.py` và `src/res.py` (tài liệu học). Build lại:

```bash
cd src
mkdir -p out
for i in 1 2 3 4 5 6 7; do
  name=$(python -c "import stage$i as m; print(f'{m.STAGE[\"num\"]}-{m.STAGE[\"name\"]}')")
  python build.py stage$i "out/$name.xlsx"
done
python checklist.py     # checklist theo loại việc
python sot.py           # template Source of Truth Directory
python site.py          # tạo site/ (index.html + files/)
cp -r site/. ..         # cập nhật trang Pages ở root repo
```

Cần `openpyxl`.
