#!/usr/bin/env bash
# Sinh lại toàn bộ nội dung từ src/: library, templates, operation, playbook md, docs (GitHub Pages).
# Yêu cầu: python3 + openpyxl. Chạy: bash src/build.sh
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p out/templates
for i in 1 2 3 4 5 6 7; do
  name=$(python3 -c "import stage$i as m; print(f'{m.STAGE[\"num\"]}-{m.STAGE[\"name\"]}')")
  python3 build.py "stage$i" "out/$name.xlsx" >/dev/null
done
python3 templates.py >/dev/null
python3 aicomp.py >/dev/null
python3 site.py            # sinh playbook/, templates/*.md, operation/*, library/, docs/
echo "Done. Kiểm tra: git status"
