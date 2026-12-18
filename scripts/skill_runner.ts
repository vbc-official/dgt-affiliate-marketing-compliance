import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
