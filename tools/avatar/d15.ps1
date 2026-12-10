$ErrorActionPreference = "Continue"
$env:PYTHONUTF8 = "1"
$base = "Photorealistic cinematic still of the man from the reference photo (exact same face, clear thin black rectangular glasses, small mohawk with shaved sides, thin goatee strip under the lip, clean-shaven upper lip, no mustache, no full beard), "
$tail = " No earrings, no ear piercings, no necklaces, no rings, no wristwatch, bare wrists, no bracelets. No signs, no billboards, no storefront lettering, no readable text anywhere. Cinematic lighting, depth of field, vertical 9:16."
$out = "C:\Hexa\krypto-raport\out\2026-12-10-18"
New-Item -ItemType Directory -Force -Path $out | Out-Null
$p = [ordered]@{
 "d15_bridge" = "standing on a pedestrian footbridge above a neon highway at blue hour in light rain, looking down at a phone in his hand, wearing a dark grey trench coat over a black shirt, streaks of red and white car lights below, cold blue and crimson palette, medium shot from slightly below, serious expression.";
 "d15_desk_lean" = "leaning back in a leather chair at his trading desk at night, arms crossed, studying three monitors where one tall red candle has a long upper wick, warm orange desk lamp light on his face, teal city glow through the window behind, wearing a dark waistcoat over a black shirt, three-quarter view, calm skeptical look.";
 "d15_archive" = "standing between tall shelves in a quiet modern library at night, reading a long report on a tablet, green banker's lamps glowing, deep emerald and brass palette, wearing a black turtleneck and dark blazer, medium shot from the side, concentrated.";
 "d15_taxi" = "sitting in the back seat of a cyberpunk taxi at night, looking out of the rain-streaked window, magenta and violet neon blur outside, a small glowing chart on a phone resting on his knee, wearing a navy overcoat, close-up profile, thoughtful."
}
foreach ($k in $p.Keys) {
  "$(Get-Date -Format HH:mm:ss) start $k" | Out-File -Append "$out\flux.log"
  python C:\Hexa\generatory\flux2_ref.py ($base + $p[$k] + $tail) "$out\$k.jpg" C:\Hexa\generatory\szef_zdjecie.jpg 768 1344 *>> "$out\flux.log"
  "$(Get-Date -Format HH:mm:ss) end $k exit=$LASTEXITCODE" | Out-File -Append "$out\flux.log"
}
"DONE" | Out-File -Append "$out\flux.log"
