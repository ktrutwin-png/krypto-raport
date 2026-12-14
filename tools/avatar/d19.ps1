$ErrorActionPreference = "Continue"
$env:PYTHONUTF8 = "1"
$base = "Photorealistic cinematic still of the man from the reference photo (exact same face, clear thin black rectangular glasses, small mohawk with shaved sides, thin goatee strip under the lip, clean-shaven upper lip, no mustache, no full beard, no stubble on jaw), "
$tail = " No earrings, no ear piercings, no necklaces, no rings, no wristwatch, bare wrists, no bracelets. No signs, no billboards, no storefront lettering, no readable text anywhere. Cinematic lighting, depth of field, vertical 9:16."
$out = "C:\Hexa\tmp\d19"
New-Item -ItemType Directory -Force -Path $out | Out-Null
$p = [ordered]@{
 "d19_hologram_point" = "standing in the middle of his trading office, reaching out with one hand and pointing at a large floating holographic weekly candlestick chart, the last candle glowing, confident focused expression, cool morning steel blue and white light with a single amber accent, wearing a charcoal turtleneck and dark trousers, medium shot from a low angle.";
 "d19_kitchen_breakfast" = "in a modern apartment kitchen at dawn, cooking eggs in a pan while glancing at a tablet with a candlestick chart propped against the backsplash, steam rising, warm amber and peach morning light, wearing a black t-shirt, medium shot from the side.";
 "d19_rooftop_wind" = "standing on a rooftop helipad at night in strong wind, long dark coat moving, looking down at the glowing cyberpunk city grid, violet and teal neon haze, light drizzle, wide-medium shot from behind his shoulder showing his face in profile.";
 "d19_desk_lowangle" = "seen from below the desk edge, leaning forward between two monitors, one glowing green and one glowing red, comparing them with a calm thoughtful look, hand on chin, dark office, split green and red rim light on his face, wearing a dark navy shirt."
}
foreach ($k in $p.Keys) {
  "$(Get-Date -Format HH:mm:ss) start $k" | Out-File -Append "$out\flux.log"
  python C:\Hexa\generatory\flux2_ref.py ($base + $p[$k] + $tail) "$out\$k.jpg" C:\Hexa\generatory\szef_zdjecie.jpg 768 1344 *>> "$out\flux.log"
  "$(Get-Date -Format HH:mm:ss) end $k exit=$LASTEXITCODE" | Out-File -Append "$out\flux.log"
}
"DONE" | Out-File -Append "$out\flux.log"
