# Bibliothèque commune (30/11/2026)

- tsqlib.py : classe Video (mots Scribe horodatés, scènes par mots-ancres, sous-titres, index.html). v.bounds([...]) puis v.scene(...) puis v.write().
- style_mc.py (Mid-century), style_ht.py (Halftone Dossier), style_mg.py (Microgame Frenzy) : palette, polices, fond, transitions, sous-titres.
- Polices en plus : TitanOne, LilitaOne, BagelFatOne, JetBrainsMono (copier dans assets/fonts/ avec celles de midcentury/fonts).
- mix.py <nom> : musique + whoosh/pop/reveal depuis marks.json.
- Exemples : midcentury/gen_araignee.py, halftone/gen_trepied.py, microgame/gen_cheveux.py (à lancer depuis le dossier du projet, avec sys.path vers ce dossier lib).

Pièges vus : W(mot, après) prend un temps VIDÉO (brut/1.06) ; en SVG, rotation avec svgOrigin ; flash en fromTo -> immediateRender:false ; titres mot par mot (nowrap) sinon coupure au milieu des mots ; la transition « dots » doit durer < 0,5 s (stagger amount).
