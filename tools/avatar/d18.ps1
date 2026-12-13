$ErrorActionPreference = "Continue"
$env:PYTHONUTF8 = "1"
$base = "Photorealistic cinematic still of the man from the reference photo (exact same face, clear thin black rectangular glasses, small mohawk with shaved sides, thin goatee strip under the lip, clean-shaven upper lip, no mustache, no full beard, no stubble on jaw), "
$tail = " No earrings, no ear piercings, no necklaces, no rings, no wristwatch, bare wrists, no bracelets. No signs, no billboards, no storefront lettering, no readable text anywhere. Cinematic lighting, depth of field, vertical 9:16."
$out = "C:\Hexa\krypto-raport\out\2026-12-13-18"
New-Item -ItemType Directory -Force -Path $out | Out-Null
$p = [ordered]@{
 "d18_stylus_detail" = "extreme close-up over his shoulder, his hand drawing one horizontal line across a weekly candlestick chart on a tablet with a stylus, his face in profile in sharp focus above the screen, concentrated, deep crimson and cyan screen glow in a dark office at night, wearing a dark grey hoodie.";
 "d18_wall_clock" = "standing in his dark trading office late on Sunday night, arms crossed, looking up at a large round analog wall clock with no numbers whose hands are near midnight, monitors with candlestick charts glowing behind him, indigo and warm copper palette, medium shot from a low angle.";
 "d18_park_bench" = "sitting on a wet bench in a quiet neon-lit city park on a Sunday evening under a clear umbrella, reading a chart on his phone, light rain, emerald green and soft magenta reflections on the path, wearing a camel wool coat, medium-wide shot from the side.";
 "d18_observation_deck" = "standing inside a glass observation deck high above the city at golden sunset, one hand raised toward a floating holographic weekly candle hovering near a glowing horizontal line, warm gold and teal palette, wearing a navy blazer over a white shirt, three-quarter shot from behind his shoulder."
}
foreach ($k in $p.Keys) {
  "$(Get-Date -Format HH:mm:ss) start $k" | Out-File -Append "$out\flux.log"
  python C:\Hexa\generatory\flux2_ref.py ($base + $p[$k] + $tail) "$out\$k.jpg" C:\Hexa\generatory\szef_zdjecie.jpg 768 1344 *>> "$out\flux.log"
  "$(Get-Date -Format HH:mm:ss) end $k exit=$LASTEXITCODE" | Out-File -Append "$out\flux.log"
}
"DONE" | Out-File -Append "$out\flux.log"
