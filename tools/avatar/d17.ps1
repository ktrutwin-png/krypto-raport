$ErrorActionPreference = "Continue"
$env:PYTHONUTF8 = "1"
$base = "Photorealistic cinematic still of the man from the reference photo (exact same face, clear thin black rectangular glasses, small mohawk with shaved sides, thin goatee strip under the lip, clean-shaven upper lip, no mustache, no full beard, no stubble on jaw), "
$tail = " No earrings, no ear piercings, no necklaces, no rings, no wristwatch, bare wrists, no bracelets. No signs, no billboards, no storefront lettering, no readable text anywhere. Cinematic lighting, depth of field, vertical 9:16."
$out = "C:\Hexa\krypto-raport\out\2026-12-12-18"
New-Item -ItemType Directory -Force -Path $out | Out-Null
$p = [ordered]@{
 "d17_bike_promenade" = "riding a bicycle slowly along a waterfront promenade on a Saturday morning at blue hour, wearing a navy knit sweater, calm look ahead, misty harbor and pastel neon reflections on the water, cool blue and soft pink palette, medium shot from the front three-quarter angle.";
 "d17_old_drives" = "standing in a dim dusty archive room holding an old silver laptop from the early 2010s in both hands, studying it, shelves of old hard drives behind him, warm amber dust light beams, wearing a dark charcoal shirt, medium close-up.";
 "d17_floor_tablet" = "sitting on the floor of his trading office leaning against the wall, legs stretched, reviewing a weekly candlestick chart on a tablet, lime green and violet glow from the screen, rain streaks on the floor-to-ceiling window beside him, relaxed weekend clothes, black t-shirt, wide-medium shot.";
 "d17_garage_phone" = "walking through an underground parking garage at night, glancing at his phone, neon green and magenta strip lights reflecting on wet concrete, wearing a long dark coat, shot from a low angle in motion."
}
foreach ($k in $p.Keys) {
  "$(Get-Date -Format HH:mm:ss) start $k" | Out-File -Append "$out\flux.log"
  python C:\Hexa\generatory\flux2_ref.py ($base + $p[$k] + $tail) "$out\$k.jpg" C:\Hexa\generatory\szef_zdjecie.jpg 768 1344 *>> "$out\flux.log"
  "$(Get-Date -Format HH:mm:ss) end $k exit=$LASTEXITCODE" | Out-File -Append "$out\flux.log"
}
"DONE" | Out-File -Append "$out\flux.log"
