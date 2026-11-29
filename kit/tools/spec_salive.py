WORDS = "/home/claude/vo/salive.words.json"
TAIL = 2.2
BG = "#0f3d2e"
MARKS = {"paf": "PAF", "insult1": "abruti", "insult2": "crétin", "metre": "MÈTRE", "reveal": "CENT QUATRE",
         "f1": "Fait numéro un", "f2": "Mais attends", "f3": "Fait numéro trois", "cta": "Alors avoue", "litre": "TRENTE-SIX"}
SCENES = [
    {"anchor": "Tu savais", "els": [
        ("title", {"t": "Le jet sous<br>ta langue", "y": 380, "size": 96, "c": "yel"}),
        ("title", {"t": "a un nom", "y": 540, "size": 80}),
        ("emo", {"n": "tongue", "x": 504, "y": 800, "s": 380}),
        ("emo", {"n": "sweat_droplets", "x": 700, "y": 690, "s": 170, "loop": "bob"}),
        ("pill", {"t": "LE DERNIER FAIT EST DÉGUEU", "y": 1000, "c": "pnk", "size": 38, "at": "dernier"}),
    ]},
    {"anchor": "Ça s'appelle", "enter": "punch", "els": [
        ("title", {"t": "Ça s'appelle le", "y": 400, "size": 76}),
        ("gold", {"t": "GLEEKING", "y": 600, "size": 150, "at": "gliking"}),
        ("pill", {"t": "COMME UN SPORT", "y": 800, "c": "cya", "size": 42, "at": "sport"}),
        ("mascot", {"p": "rigole", "side": "r", "h": 360, "y": 990, "at": "Oui"}),
    ]},
    {"anchor": "Fait numéro un", "els": [
        ("cnt", {"t": "FAIT 1/3"}),
        ("title", {"t": "Des glandes<br>sous ta langue", "y": 440, "size": 86}),
        ("emo", {"n": "mouth", "x": 504, "y": 740, "s": 320, "at": "glandes"}),
        ("pill", {"t": "RÉSERVE DE SALIVE", "y": 940, "c": "cya", "size": 42, "at": "salive"}),
        ("emo", {"n": "droplet", "x": 760, "y": 640, "s": 140, "at": "salive", "loop": "bob"}),
    ]},
    {"anchor": "Quand ta langue", "enter": "whip", "els": [
        ("emo", {"n": "tongue", "x": 504, "y": 640, "s": 300, "loop": "shake", "out": "PAF"}),
        ("pill", {"t": "LA LANGUE APPUIE", "y": 420, "c": "yel", "size": 46, "out": "PAF"}),
        ("flash", {"at": "PAF"}),
        ("emo", {"n": "collision", "x": 504, "y": 560, "s": 300, "at": "PAF"}),
        ("title", {"t": "PAF !", "y": 400, "size": 150, "c": "yel", "anim": "slam", "at": "PAF"}),
        ("burst", {"n": "droplet", "count": 12, "at": "salive", "y0": 620, "y1": 1000}),
        ("emo", {"n": "water_pistol", "x": 504, "y": 840, "s": 260, "at": "pistolet"}),
    ]},
    {"anchor": "T'as un pistolet", "els": [
        ("title", {"t": "Pistolet à eau<br>intégré", "y": 420, "size": 86, "c": "cya"}),
        ("emo", {"n": "water_pistol", "x": 330, "y": 680, "s": 280, "anim": "left"}),
        ("emo", {"n": "wastebasket", "x": 720, "y": 680, "s": 240, "at": "poubelle", "anim": "drop"}),
        ("mascot", {"p": "moqueur", "side": "r", "h": 360, "y": 1000, "at": "toujours"}),
        ("ins", {"t": "Abruti", "y": 930, "size": 140, "at": "abruti"}),
    ]},
    {"anchor": "Mais attends", "els": [
        ("title", {"t": "Mais attends…<br>c'est pire", "y": 640, "size": 100, "c": "pnk", "anim": "slam", "out": "bouche"}),
        ("cnt", {"t": "FAIT 2/3", "at": "Fait"}),
        ("emo", {"n": "face_with_open_mouth", "x": 260, "y": 640, "s": 240, "at": "bouche"}),
        ("emo", {"n": "straight_ruler", "x": 640, "y": 640, "s": 300, "at": "jet", "anim": "right"}),
        ("gold", {"t": "+ D'1 MÈTRE", "y": 900, "size": 120, "at": "MÈTRE"}),
        ("src", {"t": "Source : Wikipédia (gleeking)", "at": "MÈTRE"}),
    ]},
    {"anchor": "Ça arrive en parlant", "enter": "drop", "els": [
        ("emo", {"n": "face_with_open_mouth", "x": 260, "y": 470, "s": 200, "at": "parlant"}),
        ("emo", {"n": "yawning_face", "x": 504, "y": 470, "s": 200, "at": "bâillant"}),
        ("emo", {"n": "hamburger", "x": 750, "y": 470, "s": 200, "at": "mangeant"}),
        ("emo", {"n": "heart_eyes", "x": 504, "y": 760, "s": 300, "at": "crush", "loop": "shake"}),
        ("burst", {"n": "droplet", "count": 8, "at": "crush", "cx": 504, "cy": 760, "y0": 620, "y1": 900}),
        ("ins", {"t": "Espèce de crétin", "y": 990, "size": 88, "at": "espèce"}),
    ]},
    {"anchor": "Fait numéro trois", "els": [
        ("cnt", {"t": "FAIT 3/3"}),
        ("title", {"t": "Certains le font<br>EXPRÈS", "y": 450, "size": 78, "c": "yel"}),
        ("emo", {"n": "lemon", "x": 504, "y": 720, "s": 300, "at": "citron", "loop": "shake"}),
        ("pill", {"t": "UN TRUC ACIDE = JET + FORT", "y": 940, "c": "grn", "size": 40, "at": "acide"}),
        ("mascot", {"p": "explique", "side": "l", "h": 360, "y": 980, "at": "EXPRÈS"}),
    ]},
    {"anchor": "Et le dernier", "enter": "zoomout", "els": [
        ("title", {"t": "Et le dernier…", "y": 640, "size": 110, "c": "pnk", "anim": "slam"}),
    ]},
    {"anchor": "Tu fabriques", "els": [
        ("pill", {"t": "+ D'1 LITRE DE SALIVE PAR JOUR", "y": 380, "c": "cya", "size": 36}),
        ("emo", {"n": "droplet", "x": 504, "y": 620, "s": 260, "loop": "bob", "out": "TRENTE-SIX"}),
        ("count", {"to": 36000, "y": 600, "at": "TRENTE-SIX", "dur": 0.8, "size": 150, "out": "CENT"}),
        ("title", {"t": "litres dans ta vie", "y": 760, "size": 70, "at": "litres", "out": "CENT"}),
        ("flash", {"at": "CENT"}),
        ("gold", {"t": "180<br>BAIGNOIRES", "y": 620, "size": 120, "at": "CENT"}),
        ("emo", {"n": "bathtub", "x": 504, "y": 900, "s": 230, "at": "baignoires"}),
        ("mascot", {"p": "choque", "side": "l", "h": 360, "y": 990, "at": "CENT"}),
        ("src", {"t": "Sources : Britannica, techno-science.net", "at": "TRENTE-SIX"}),
    ]},
    {"anchor": "Alors avoue", "els": [
        ("title", {"t": "Ça t'est déjà<br>arrivé ?", "y": 430, "size": 100, "c": "yel"}),
        ("pill", {"t": "OUI", "x": 330, "y": 680, "c": "grn", "size": 100, "at": "arrivé"}),
        ("pill", {"t": "NON", "x": 660, "y": 680, "c": "red", "size": 100, "at": "quelqu'un"}),
        ("pill", {"t": "RÉPONDS EN COMMENTAIRE", "x": 420, "y": 860, "c": "wht", "size": 38}),
        ("mascot", {"p": "pouce", "side": "r", "h": 340, "y": 1050, "at": 0.3}),
    ]},
]
