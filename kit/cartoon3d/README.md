# Style cartoon 2D dans monde 3D (moteur du kit ricksclips-style de @caesarscales, MIT)

Kit source : https://stickstyle.pages.dev/ricksclips-style-kit.zip (à dézipper, puis `python3 tools/new_project.py <slug>`).
Projets faits le 06/12/2026 : bébé pigeon et pont de Brooklyn. Ici : story.js et main.js (monde modifié) de ces 2 vidéos.
main_pont.js = moteur + monde village/pont/rivière + pigeons 3D + panneaux 3D + tours et câbles Brooklyn + cabine de péage + prison + bateau.
Pipeline : voix Mathieu v4 -> Scribe -> kit/tools/tighten.py -> story.js (temps en frames, 30 fps) -> stills de contrôle (tools/render.mjs) -> rendu 1 frame sur 2 (~2,4 s/frame dans le cloud) -> ffmpeg 15->30 fps + glow + captions.ass (tools/captions.py) -> mixage.
Pièges : caméra à l'intérieur du tablier (z < 2) sinon la rambarde masque les persos ; DECK = 6 (ajouter aux hauteurs) ; panneaux devant les persos les masquent.
