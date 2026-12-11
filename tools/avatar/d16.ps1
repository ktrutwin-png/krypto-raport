$ErrorActionPreference = "Continue"
$env:PYTHONUTF8 = "1"
$base = "Photorealistic cinematic still of the man from the reference photo (exact same face, clear thin black rectangular glasses, small mohawk with shaved sides, thin goatee strip under the lip, clean-shaven upper lip, no mustache, no full beard), "
$tail = " No earrings, no ear piercings, no necklaces, no rings, no wristwatch, bare wrists, no bracelets. No signs, no billboards, no storefront lettering, no readable text anywhere. Cinematic lighting, depth of field, vertical 9:16."
$out = "C:\Hexa\krypto-raport\out\2026-12-11-18"
New-Item -ItemType Directory -Force -Path $out | Out-Null
$p = [ordered]@{
 "d16_holo_point" = "standing in his dark trading office at night, reaching out with one hand to touch a large floating holographic candlestick chart in mid-air, the chart glowing cyan and violet, one candle highlighted with a horizontal line, wearing a black shirt with rolled sleeves, medium shot from the side, focused expression, rain on the big window behind with blurred neon city.";
 "d16_treadmill" = "running on a treadmill in a glass-walled rooftop gym at sunrise, wearing a dark athletic t-shirt, peach and golden morning light, city skyline and palm trees below, slight sweat, determined calm look, medium shot from the front three-quarter angle.";
 "d16_night_market" = "walking through a crowded covered night market in a cyberpunk city, steam from food stalls, red paper lanterns and amber light, holding a phone at his side, wearing a dark grey bomber jacket over a black shirt, shot from slightly behind over his shoulder as he turns his head, warm red and amber palette.";
 "d16_over_shoulder" = "seated at his trading desk late at night, seen over his shoulder, his hands on a mechanical keyboard, two monitors in front showing green and red candlestick charts with a single horizontal line, emerald and deep teal palette, desk lamp off, glow from screens on his glasses, concentrated."
}
foreach ($k in $p.Keys) {
  "$(Get-Date -Format HH:mm:ss) start $k" | Out-File -Append "$out\flux.log"
  python C:\Hexa\generatory\flux2_ref.py ($base + $p[$k] + $tail) "$out\$k.jpg" C:\Hexa\generatory\szef_zdjecie.jpg 768 1344 *>> "$out\flux.log"
  "$(Get-Date -Format HH:mm:ss) end $k exit=$LASTEXITCODE" | Out-File -Append "$out\flux.log"
}
"DONE" | Out-File -Append "$out\flux.log"

