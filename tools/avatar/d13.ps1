$ErrorActionPreference = "Continue"
$env:PYTHONUTF8 = "1"
$base = "Photorealistic cinematic still of the man from the reference photo (exact same face, clear thin black rectangular glasses, small mohawk with shaved sides, thin goatee strip under the lip, clean-shaven upper lip, no mustache, no full beard), "
$tail = " No earrings, no ear piercings, no necklaces, no rings, no wristwatch, bare wrists, no bracelets. No signs, no billboards, no storefront lettering, no readable text anywhere. Cinematic lighting, depth of field, vertical 9:16."
$out = "C:\Hexa\krypto-raport\out\2026-12-08-18"
New-Item -ItemType Directory -Force -Path $out | Out-Null
$p = @{
 "d13_elevator" = "stepping out of a glass elevator into a dark cyberpunk trading floor at night, wearing a charcoal overcoat over a black shirt, tablet in hand glowing with candlestick chart, magenta and teal neon reflections on polished floor, medium shot, walking toward camera, focused expression.";
 "d13_handshake_hall" = "standing alone in a grand marble hall of an old bank at dusk, looking up at a giant translucent holographic padlock made of light floating under the dome, cold steel-blue and silver palette, wearing a dark navy suit, seen from a low angle three-quarter view.";
 "d13_train_window" = "sitting in a high-speed maglev train at night, reading a candlestick chart on a phone, rain streaks on the window, blurred orange and violet city lights outside, wearing a black turtleneck and dark blazer, close-up profile, calm and thoughtful.";
 "d13_whiteboard" = "drawing two horizontal lines with a marker on a large glass board in his cyberpunk office at night, red and green candles faintly projected behind the glass, emerald green and warm amber palette, wearing a dark waistcoat over a black shirt, sleeves rolled up, medium shot from the side."
}
foreach ($k in $p.Keys) {
  "$(Get-Date -Format HH:mm:ss) start $k" | Out-File -Append "$out\flux.log"
  python C:\Hexa\generatory\flux2_ref.py ($base + $p[$k] + $tail) "$out\$k.jpg" C:\Hexa\generatory\szef_zdjecie.jpg 768 1344 *>> "$out\flux.log"
  "$(Get-Date -Format HH:mm:ss) end $k exit=$LASTEXITCODE" | Out-File -Append "$out\flux.log"
}
"DONE" | Out-File -Append "$out\flux.log"
