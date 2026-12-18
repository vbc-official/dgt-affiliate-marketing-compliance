<#
.SYNOPSIS
PowerShell runner for standalone skill repository dgt-affiliate-marketing-compliance.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/dgt-affiliate-marketing-compliance'
)

$ErrorActionPreference = 'Stop'
$SkillId = '081'
$SkillSlug = 'dgt-affiliate-marketing-compliance'
$RepoUrl = 'https://github.com/vbc-official/dgt-affiliate-marketing-compliance.git'

$RequiredInputs = @(
    @{ Field = 'Cấu trúc mạng lưới Affiliate'; Detail = 'Mô hình tự vận hành (In-house Affiliate) hay nền tảng trung gian (Affiliate Network) kết nối Advertiser và Publisher.' },
    @{ Field = 'Chính sách hoa hồng & thanh toán'; Detail = 'Cơ chế tính CPA/CPS/CPL, chu kỳ đối soát đơn hàng, ngưỡng thanh toán và phương thức chi trả.' },
    @{ Field = 'Bộ tiêu chuẩn nội dung Publisher'; Detail = 'Quy tắc sử dụng thương hiệu, từ khóa chạy quảng cáo, gắn nhãn quảng cáo và sản phẩm bị cấm tiếp thị.' },
    @{ Field = 'Dữ liệu định danh Publisher'; Detail = 'CCCD, MST cá nhân, tài khoản ngân hàng chính chủ để đối soát và kê khai khấu trừ thuế TNCN.' }
)
$Checklist = @(
    'Quy chế hoạt động Tiếp thị liên kết (Affiliate Policy) chuẩn Luật TMĐT 2025.',
    'Mẫu Hợp đồng điện tử / Điều khoản cộng tác viên dành cho Publisher cá nhân và doanh nghiệp.',
    'Bộ hướng dẫn gắn nhãn minh bạch quảng cáo và danh sách hành vi bị cấm cho KOC/Publisher.',
    'Quy trình đối soát hoa hồng và kê khai khấu trừ 10% thuế TNCN hằng tháng/quý.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Quy chế hoạt động Tiếp thị liên kết (Affiliate) theo Luật TMĐT 2025'
            Category = 'TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
