#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="081"
SKILL_SLUG="dgt-affiliate-marketing-compliance"
REPO_URL="https://github.com/vbc-official/dgt-affiliate-marketing-compliance.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Cấu trúc mạng lưới Affiliate" "Mô hình tự vận hành (In-house Affiliate) hay nền tảng trung gian (Affiliate Network) kết nối Advertiser và Publisher."
  printf '  - %s: %s\n' "Chính sách hoa hồng & thanh toán" "Cơ chế tính CPA/CPS/CPL, chu kỳ đối soát đơn hàng, ngưỡng thanh toán và phương thức chi trả."
  printf '  - %s: %s\n' "Bộ tiêu chuẩn nội dung Publisher" "Quy tắc sử dụng thương hiệu, từ khóa chạy quảng cáo, gắn nhãn quảng cáo và sản phẩm bị cấm tiếp thị."
  printf '  - %s: %s\n' "Dữ liệu định danh Publisher" "CCCD, MST cá nhân, tài khoản ngân hàng chính chủ để đối soát và kê khai khấu trừ thuế TNCN."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Quy chế hoạt động Tiếp thị liên kết (Affiliate Policy) chuẩn Luật TMĐT 2025."
  printf '%s\n' "2. [ ] Mẫu Hợp đồng điện tử / Điều khoản cộng tác viên dành cho Publisher cá nhân và doanh nghiệp."
  printf '%s\n' "3. [ ] Bộ hướng dẫn gắn nhãn minh bạch quảng cáo và danh sách hành vi bị cấm cho KOC/Publisher."
  printf '%s\n' "4. [ ] Quy trình đối soát hoa hồng và kê khai khấu trừ 10% thuế TNCN hằng tháng/quý."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
