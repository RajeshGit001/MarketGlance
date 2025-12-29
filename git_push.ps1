# ----------------------------------------------------
# Auto Git Push Script for MarketGlance
# Always runs from correct repo root
# ----------------------------------------------------

Set-Location "D:\Pre-Open_Hub\Scripts\MarketGlance"

Write-Host "📦 Staging changes..."
git add .

$timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
$commitMsg = "Auto commit - $timestamp"

Write-Host "📝 Committing..."
git commit -m "$commitMsg" 2>$null

Write-Host "🚀 Pushing to GitHub..."
git push

Write-Host "✅ Git push completed successfully"
