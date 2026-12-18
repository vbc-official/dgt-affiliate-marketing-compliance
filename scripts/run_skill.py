#!/usr/bin/env python3
"""Python runner and input validator for dgt-affiliate-marketing-compliance."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "081",
  "slug": "dgt-affiliate-marketing-compliance",
  "title": "Quy chế hoạt động Tiếp thị liên kết (Affiliate) theo Luật TMĐT 2025",
  "description": "Xây dựng Quy chế quản lý mạng lưới tiếp thị liên kết (Affiliate), chuẩn hóa hợp đồng với Publisher/KOC, cơ chế gắn nhãn quảng cáo tài trợ, kiểm soát link bẩn và khấu trừ thuế thu nhập hoa hồng.",
  "category": "TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Cấu trúc mạng lưới Affiliate",
      "detail": "Mô hình tự vận hành (In-house Affiliate) hay nền tảng trung gian (Affiliate Network) kết nối Advertiser và Publisher."
    },
    {
      "field": "Chính sách hoa hồng & thanh toán",
      "detail": "Cơ chế tính CPA/CPS/CPL, chu kỳ đối soát đơn hàng, ngưỡng thanh toán và phương thức chi trả."
    },
    {
      "field": "Bộ tiêu chuẩn nội dung Publisher",
      "detail": "Quy tắc sử dụng thương hiệu, từ khóa chạy quảng cáo, gắn nhãn quảng cáo và sản phẩm bị cấm tiếp thị."
    },
    {
      "field": "Dữ liệu định danh Publisher",
      "detail": "CCCD, MST cá nhân, tài khoản ngân hàng chính chủ để đối soát và kê khai khấu trừ thuế TNCN."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xây dựng Quy chế và Điều khoản tham gia Affiliate",
      "actions": [
        "Soạn Quy chế hoạt động Affiliate quy định rõ quyền, nghĩa vụ của Nhãn hàng, Nền tảng và Publisher.",
        "Quy định danh mục hàng hóa/dịch vụ cấm chạy Affiliate (hàng cấm, thuốc kê đơn, nội dung vi phạm thuần phong mỹ tục)."
      ]
    },
    {
      "stepTitle": "Thiết lập cơ chế định danh và ký hợp đồng điện tử với Publisher",
      "actions": [
        "Yêu cầu Publisher xác thực CCCD/MST và ký Điều khoản/Hợp đồng cộng tác điện tử trước khi cấp link theo dõi (tracking link).",
        "Phân loại Publisher là Doanh nghiệp (xuất hóa đơn GTGT) hay Cá nhân (khấu trừ thuế TNCN tại nguồn)."
      ]
    },
    {
      "stepTitle": "Áp dụng quy tắc minh bạch quảng cáo và kiểm soát nội dung",
      "actions": [
        "Bắt buộc Publisher gắn nhãn công khai nội dung có hoa hồng/tài trợ (ví dụ: #quangcao, #affiliate, #sponsored) trên bài đăng và video.",
        "Cấm hành vi cookie stuffing, chạy quảng cáo giả mạo tên thương hiệu (brand bidding) hoặc spam link độc hại."
      ]
    },
    {
      "stepTitle": "Thiết lập luồng đối soát đơn hàng và khấu trừ thuế TNCN",
      "actions": [
        "Khóa đối soát hoa hồng chỉ trên đơn hàng thành công (đã qua thời gian đổi trả) để tránh chi hoa hồng ảo.",
        "Tự động khấu trừ 10% thuế TNCN đối với cá nhân cư trú khi chi trả từ 2.000.000 VNĐ/lần trở lên và cấp chứng từ khấu trừ thuế."
      ]
    },
    {
      "stepTitle": "Giám sát vi phạm và chế tài xử lý Publisher",
      "actions": [
        "Thiết lập hệ thống quét link vi phạm, tiếp nhận phản ánh từ người tiêu dùng để tạm khóa tài khoản Publisher trong 24 giờ.",
        "Quy định rõ cơ chế giữ lại hoặc thu hồi hoa hồng đối với đơn hàng gian lận hoặc nội dung vi phạm pháp luật."
      ]
    }
  ],
  "rules": [
    "Công thức thuế TNCN cá nhân cư trú: Nếu Hoa hồng chi trả >= 2.000.000 VNĐ/lần -> Khấu trừ = Hoa hồng x 10% (trừ trường hợp có cam kết mẫu 08/CK-TNCN hợp lệ).",
    "Công thức hoa hồng thực nhận: Hoa hồng ròng = (Giá trị đơn thành công x Tỷ lệ hoa hồng) - Thuế khấu trừ - Phí chuyển khoản (nếu có).",
    "Nguyên tắc gắn nhãn: Mọi nội dung tiếp thị liên kết của KOC/KOL phải có thông báo tài trợ dễ nhận biết ngay phần đầu nội dung."
  ],
  "pitfalls": [
    "Chi trả hoa hồng cho cá nhân qua ví điện tử hoặc tài khoản ngân hàng nhưng quên khấu trừ 10% thuế TNCN, dẫn đến bị loại chi phí và phạt thuế.",
    "Không kiểm soát Publisher tự ý chạy quảng cáo sai sự thật về công dụng sản phẩm, gây rủi ro pháp lý cho chủ sở hữu thương hiệu.",
    "Không có cơ chế hủy link Affiliate khi sản phẩm đã hết hiệu lực giấy phép hoặc bị thu hồi trên thị trường."
  ],
  "checklist": [
    "Quy chế hoạt động Tiếp thị liên kết (Affiliate Policy) chuẩn Luật TMĐT 2025.",
    "Mẫu Hợp đồng điện tử / Điều khoản cộng tác viên dành cho Publisher cá nhân và doanh nghiệp.",
    "Bộ hướng dẫn gắn nhãn minh bạch quảng cáo và danh sách hành vi bị cấm cho KOC/Publisher.",
    "Quy trình đối soát hoa hồng và kê khai khấu trừ 10% thuế TNCN hằng tháng/quý."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
