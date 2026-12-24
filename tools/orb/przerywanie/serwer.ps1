# 24.12.2026 - przerywanie Hexy glosem: kroki na serwerze (ASCII). Uzycie: serwer.ps1 -Co test|kopia|build|install|ptest|przywroc|on|off
# Wyniki: C:\Hexa\orb\przerywanie\serwer_<krok>.log (bez hasel i kluczy).
param([string]$Co = "test", [string]$Tryb = "komunikacja")
$d = "C:\Hexa\orb\przerywanie"; $o = "C:\Hexa\orb"; $log = "$d\serwer_$Co.log"
$adb = "$o\platform-tools\adb.exe"; $s = "100.84.162.93:5555"
$stara = "$o\ORB_rdzen_20261224_przed_przerywaniem.apk"; $zTel = "$o\ORB_telefon_20261224_przed_przerywaniem.apk"
function L($t) { ($t | Out-String).TrimEnd() | Out-File $log -Append -Encoding utf8 }
"start $Co $(Get-Date -Format s)" | Out-File $log -Encoding utf8
try {
  if ($Co -eq "test") {
    L (& python "$d\probki.py" "$d\rob" 2>&1)
    L (Select-String -Path C:\Hexa\rdzen\*.py -Pattern "X-Rate" | ForEach-Object { "$($_.Filename):$($_.LineNumber): $($_.Line.Trim())" })
  }
  if ($Co -eq "kopia") {
    if (-not (Test-Path $stara)) { Copy-Item "$o\ORB_rdzen.apk" $stara }
    L (& $adb connect $s 2>&1)
    $p = ((& $adb -s $s shell pm path com.hexa.orb 2>&1 | Out-String) -replace "package:", "").Trim()
    if (-not (Test-Path $zTel)) { L (& $adb -s $s pull $p $zTel 2>&1) }
    foreach ($f in $stara, $zTel) { if (Test-Path $f) { L ("{0}  {1}  {2}" -f (Get-FileHash $f -Algorithm SHA256).Hash.Substring(0, 16), (Get-Item $f).Length, $f) } else { L "BRAK $f" } }
    $bp = "$o\build_rdzen.ps1"; $t = [IO.File]::ReadAllText($bp)
    if ($t -notmatch "przerywanie_orb") {
      Copy-Item $bp "$bp.bak_20261224"
      $kot = '  if ($LASTEXITCODE) { throw "ksiegowy_orb" }'
      if (-not $t.Contains($kot)) { throw "brak kotwicy w build_rdzen.ps1" }
      $nl = "`r`n"; if (-not $t.Contains("`r`n")) { $nl = "`n" }
      $t = $t.Replace($kot, $kot + $nl + '  & python C:\Hexa\orb\przerywanie\przerywanie_orb.py $b *>> $log' + $nl + '  if ($LASTEXITCODE) { throw "przerywanie" }')
      [IO.File]::WriteAllText($bp, $t, (New-Object System.Text.UTF8Encoding($false)))
      L "build_rdzen.ps1: dopisana latka przerywania (kopia .bak_20261224)"
    } else { L "build_rdzen.ps1: latka juz jest" }
  }
  if ($Co -eq "build") {
    if (-not (Test-Path $stara)) { throw "najpierw -Co kopia" }
    & powershell -NoProfile -ExecutionPolicy Bypass -File "$o\build_rdzen.ps1" | Out-Null
    L (Get-Content "$o\build_rdzen.log" -Tail 25)
    L ("APK: {0} bajtow, {1}" -f (Get-Item "$o\ORB_rdzen.apk").Length, (Get-Item "$o\ORB_rdzen.apk").LastWriteTime)
    $bt = "$o\android-sdk\build-tools\35.0.0"
    L (& "$bt\aapt2.exe" dump badging "$o\ORB_rdzen.apk" 2>&1 | Select-String "^package:")
    L (& "$bt\aapt2.exe" dump badging $stara 2>&1 | Select-String "^package:")
  }
  if ($Co -eq "install" -or $Co -eq "przywroc") {
    $apk = "$o\ORB_rdzen.apk"; if ($Co -eq "przywroc") { $apk = $zTel; if (-not (Test-Path $apk)) { $apk = $stara } }
    L (& $adb connect $s 2>&1)
    L "wgrywam $apk"
    L (& $adb -s $s install -r $apk 2>&1)
    L (& $adb -s $s shell "dumpsys package com.hexa.orb | grep -E 'versionName|versionCode|lastUpdateTime'" 2>&1)
    L (& $adb -s $s shell "am start -n com.hexa.orb/.MainActivity" 2>&1)
    Start-Sleep 4
    L (& $adb -s $s shell "pidof com.hexa.orb; dumpsys window | grep -E 'mCurrentFocus|isKeyguardShowing|mDreamingLockscreen' | head -4" 2>&1)
    L (& $adb -s $s logcat -d -t 400 2>&1 | Select-String "AndroidRuntime|FATAL" | Select-Object -Last 15)
  }
  if ($Co -eq "ptest") {
    L (& $adb connect $s 2>&1)
    L (& $adb -s $s shell "dumpsys window | grep -E 'mCurrentFocus|isKeyguardShowing|mDreamingLockscreen' | head -4; dumpsys audio | grep -A2 -E '^- STREAM_MUSIC' | head -4" 2>&1)
    foreach ($t in ($Tryb -split ",")) {
      L "--- proba: $t"
      & $adb -s $s logcat -c 2>&1 | Out-Null
      L (& $adb -s $s shell "am start -n com.hexa.orb/.MainActivity --es przerwij_test $($t.Trim())" 2>&1 | Out-String)
      Start-Sleep 13
      L (& $adb -s $s logcat -d -s ORB:V AndroidRuntime:E 2>&1 | Select-String "przerwij|pm:|rozmowa|ucho|FATAL|Exception" | Select-Object -Last 170 | ForEach-Object { $_.Line -replace "^\d\d-\d\d \d\d:(\d\d:\d\d\.\d+)\s+\d+\s+\d+ I ORB\s+: ", '$1 ' })
    }
  }
  if ($Co -eq "on" -or $Co -eq "off") {
    L (& $adb connect $s 2>&1)
    L (& $adb -s $s shell "am start -n com.hexa.orb/.MainActivity --es przerywanie $Co" 2>&1)
  }
} catch { L "BLAD: $_" }
"DONE" | Out-File $log -Append -Encoding utf8
