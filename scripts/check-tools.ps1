Write-Host "Checking required local tools..." -ForegroundColor Cyan

$tools = @("terraform", "aws", "git", "python")
foreach ($tool in $tools) {
    if (Get-Command $tool -ErrorAction SilentlyContinue) {
        Write-Host "$tool : found" -ForegroundColor Green
    } else {
        Write-Host "$tool : NOT FOUND" -ForegroundColor Yellow
    }
}

Write-Host ""
Write-Host "This check does not connect to AWS or create resources."
