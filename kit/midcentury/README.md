# Style Mid-century Cartoon (Lemo-Opuscar)

Modèle : vidéo gleeking du 30/11/2026 (gen_midcentury.py). Réutiliser les helpers (toon, ellipse, star4, burst, rays, ground, medallion, mascot, head, body), le système de scènes, les sous-titres en carte papier, le grain et le jitter des aplats. Réécrire seulement RAW (limites de scènes en temps brut) et les scènes.

Montage du dossier de travail :
- assets/fonts/ = ces 3 polices (Alfa Slab One, Oleo Script, Jost)
- assets/vendor/gsap.min.js, assets/mascot/*.png, assets/audio/*.mp3 = kit/fact1 et kit/mascot/poses
- words.json = transcription Scribe (mots horodatés), assets/vo.mp3 = voix accélérée x1.06
- python3 gen_midcentury.py puis lint, check, snapshot, render

Pièges vus : en SVG, toujours transformOrigin:"50% 50%" dans les tweens GSAP (le transform-origin CSS est ignoré) ; pas de jitter dans une scène sans .cel ; pas de repeat:-1 ; mascotte top 650 pour ne pas manger le titre ; sous-titres 20 caractères max par groupe.
