param([ValidateSet('1.5B', '0.5B', 'phi-3.5-mini')][string]$Model = 'phi-3.5-mini')
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
New-Item -ItemType Directory -Force .local | Out-Null
if (!(Test-Path .local/llama-completion.exe)) {
    curl.exe -fL --retry 2 https://github.com/ggml-org/llama.cpp/releases/download/b7400/llama-b7400-bin-win-cpu-x64.zip -o .local/runtime.zip
    if ($LASTEXITCODE) { throw 'Runtime download failed' }
    if ((Get-FileHash .local/runtime.zip).Hash -ne 'AB2FDCE9D3CC88E1E810BD3AAEA3ABFE6F528E9C4DAA91B4F5D964E92E0C6611') { throw 'Runtime hash mismatch' }
    Expand-Archive .local/runtime.zip .local -Force
}
if ($Model -eq 'phi-3.5-mini') {
    $file = 'phi.gguf'
    $hash = 'e4165e3a71af97f1b4820da61079826d8752a2088e313af0c7d346796c38eff5'
    $url = 'https://huggingface.co/bartowski/Phi-3.5-mini-instruct-GGUF/resolve/main/Phi-3.5-mini-instruct-Q4_K_M.gguf'
} else {
    $file = if ($Model -eq '1.5B') { 'qwen-1.5b.gguf' } else { 'model.gguf' }
    $hash = if ($Model -eq '1.5B') { '6A1A2EB6D15622BF3C96857206351BA97E1AF16C30D7A74EE38970E434E9407E' } else { '74A4DA8C9FDBCD15BD1F6D01D621410D31C6FC00986F5EB687824E7B93D7A9DB' }
    $size = $Model.ToLowerInvariant()
    $url = "https://huggingface.co/Qwen/Qwen2.5-${Model}-Instruct-GGUF/resolve/main/qwen2.5-${size}-instruct-q4_k_m.gguf"
}
if (!(Test-Path ".local/$file")) {
    curl.exe -fL --retry 2 $url -o ".local/$file.part"
    if ($LASTEXITCODE) { throw 'Model download failed' }
    if ((Get-FileHash ".local/$file.part").Hash -ne $hash) { throw 'Model hash mismatch' }
    Move-Item ".local/$file.part" ".local/$file"
}
