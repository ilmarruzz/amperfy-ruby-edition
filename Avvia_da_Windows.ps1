# Amperfy Ruby Edition - Compilazione cloud da Windows
# Prerequisiti: Git for Windows, GitHub CLI, account GitHub.
# Non chiede né trasmette password Apple, token o dati del server musicale.
param([string]$Repository = "amperfy-ruby-edition")
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot

function EnsureCommand([string]$name, [string]$installCommand) {
  if (-not (Get-Command $name -ErrorAction SilentlyContinue)) {
    Write-Host "Manca $name. Installa e riapri PowerShell: $installCommand" -ForegroundColor Yellow
    exit 1
  }
}
EnsureCommand 'git' 'winget install --id Git.Git -e'
EnsureCommand 'gh' 'winget install --id GitHub.cli -e'

Write-Host "Verifico l'accesso a GitHub..." -ForegroundColor Cyan
& gh auth status 2>$null
if ($LASTEXITCODE -ne 0) {
  Write-Host "Accedi a GitHub tramite il browser che si apre..." -ForegroundColor Cyan
  & gh auth login --hostname github.com --web --git-protocol https
  if ($LASTEXITCODE -ne 0) { throw 'Accesso a GitHub non completato' }
}

# Identità Git: usa i dati pubblici dell'account GitHub solo per commit del kit.
$userName = (& gh api user --jq '.login').Trim()
$ownerRepo = "$userName/$Repository"

if (-not (Test-Path '.git')) {
  & git init -b main
  if ($LASTEXITCODE -ne 0) { throw 'git init non riuscito' }
}
& git config user.name "$userName"
& git config user.email "$userName@users.noreply.github.com"

# Non includere mai credenziali, IPA locali, file temporanei o configurazioni private.
& git add apply_ruby.py assets README-WINDOWS.md README-ITALIANO.md LICENSE-NOTICE.txt setup_on_mac.sh .github/workflows/build-ruby.yml Avvia_da_Windows.ps1
if ($LASTEXITCODE -ne 0) { throw 'git add non riuscito' }
& git diff --cached --quiet
if ($LASTEXITCODE -ne 0) {
  & git commit -m 'Amperfy Ruby Edition: build unsigned IPA with GitHub Actions'
  if ($LASTEXITCODE -ne 0) { throw 'git commit non riuscito' }
}

& gh repo view "$ownerRepo" --json name --jq '.name' 2>$null
if ($LASTEXITCODE -ne 0) {
  Write-Host "Creo un repository GitHub PUBBLICO: $ownerRepo" -ForegroundColor Cyan
  & gh repo create "$ownerRepo" --public --source . --remote origin --push --description 'Amperfy Ruby Edition: custom iOS theme and unsigned IPA build'
  if ($LASTEXITCODE -ne 0) { throw 'Impossibile creare il repository. Controlla autorizzazioni GitHub.' }
} else {
  & git remote get-url origin *> $null
  if ($LASTEXITCODE -ne 0) { & git remote add origin "https://github.com/$ownerRepo.git" }
  & git push -u origin main
  if ($LASTEXITCODE -ne 0) { throw 'Push non riuscito' }
}

$url = "https://github.com/$ownerRepo/actions/workflows/build-ruby.yml"
Write-Host ''
Write-Host 'Kit caricato. GitHub Actions avvierà la build dal push su main.' -ForegroundColor Green
Write-Host "Apri $url" -ForegroundColor Cyan
Write-Host 'Al termine con esito verde: entra nella build -> Artifacts -> Amperfy-Ruby-unsigned.'
Write-Host 'Il file scaricato è uno ZIP GitHub; estrailo per ottenere Amperfy-Ruby-unsigned.ipa.'
Start-Process $url
