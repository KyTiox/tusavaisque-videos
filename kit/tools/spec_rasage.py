WORDS = "/home/claude/vo/rasage.words.json"
TAIL = 2.2
BG = "#3a1f4a"
BADGE = "VRAI OU FAUX ?"
MARKS = {"faux": "FAUX", "insult1": "crétin", "insult2": "gros teubé", "insult3": "neuneu", "reveal": "crinière",
         "trois": "Trois", "deux": "deux un", "un": "un FAUX", "f1": "Une chercheuse", "f2": "Mais alors", "f3": "Et s'il", "cta": "Allez", "aucune": "AUCUNE"}
HAIR = ('<svg width="560" height="360" viewBox="0 0 560 360">'
        '<rect x="0" y="300" width="560" height="60" rx="14" fill="#F2B48C" stroke="#000" stroke-width="6"/>'
        '<path d="M120 300 L120 120 Q120 40 140 10 Q160 40 160 120 L160 300Z" fill="#2B1A12" stroke="#000" stroke-width="5"/>'
        '<path d="M400 300 L400 150 L440 150 L440 300Z" fill="#2B1A12" stroke="#000" stroke-width="5"/>'
        '<line x1="380" y1="150" x2="460" y2="150" stroke="#FF3B3B" stroke-width="8" stroke-dasharray="10 8"/></svg>')
SCENES = [
    {"anchor": "Vrai ou faux", "els": [
        ("title", {"t": "Se raser fait repousser<br>les poils plus épais ?", "y": 440, "size": 64, "c": "yel"}),
        ("emo", {"n": "razor", "x": 504, "y": 720, "s": 330}),
        ("pill", {"t": "VRAI", "x": 300, "y": 960, "c": "grn", "size": 64}),
        ("pill", {"t": "FAUX", "x": 710, "y": 960, "c": "red", "size": 64}),
        ("pill", {"t": "LA RÉPONSE VA TE VEXER", "y": 560, "c": "pnk", "size": 36, "at": "réponse"}),
    ]},
    {"anchor": "T'as trois secondes", "enter": "punch", "els": [
        ("title", {"t": "T'as 3 secondes", "y": 400, "size": 80}),
        ("emo", {"n": "hourglass_done", "x": 504, "y": 640, "s": 200, "loop": "shake", "out": "Trois"}),
        ("gold", {"t": "3", "y": 700, "size": 300, "at": "Trois", "out": "deux"}),
        ("gold", {"t": "2", "y": 700, "size": 300, "at": "deux", "out": "un"}),
        ("gold", {"t": "1", "y": 700, "size": 300, "at": "un"}),
        ("mascot", {"p": "reflechit", "side": "l", "h": 380, "y": 960, "at": 0.2}),
    ]},
    {"anchor": "FAUX Archi", "enter": "punch", "els": [
        ("flash", {"at": 0.1}),
        ("title", {"t": "FAUX !", "y": 430, "size": 200, "c": "red", "anim": "slam"}),
        ("emo", {"n": "cross_mark", "x": 504, "y": 690, "s": 220, "at": "Archi"}),
        ("pill", {"t": "ON LE SAIT DEPUIS 1928", "y": 860, "c": "yel", "size": 44, "at": "depuis"}),
        ("mascot", {"p": "moqueur", "side": "r", "h": 380, "y": 960, "at": "mille"}),
        ("ins", {"t": "Crétin", "y": 980, "size": 130, "at": "crétin"}),
    ]},
    {"anchor": "Une chercheuse", "els": [
        ("cnt", {"t": "PREUVE 1/3"}),
        ("emo", {"n": "woman_scientist", "x": 330, "y": 640, "s": 300, "anim": "left"}),
        ("emo", {"n": "microscope", "x": 710, "y": 640, "s": 260, "at": "mesuré", "anim": "right", "out": "AUCUNE"}),
        ("title", {"t": "Mildred Trotter<br>1928", "y": 430, "size": 78, "c": "yel", "at": "Mildred"}),
        ("pill", {"t": "AVANT / APRÈS RASAGE", "y": 870, "c": "cya", "at": "avant", "out": "AUCUNE"}),
        ("gold", {"t": "AUCUNE<br>DIFFÉRENCE", "x": 504, "y": 800, "size": 96, "at": "AUCUNE"}),
        ("src", {"t": "Source : Trotter, Anatomical Record, 1928"}),
    ]},
    {"anchor": "Mais alors pourquoi", "els": [
        ("cnt", {"t": "PREUVE 2/3"}),
        ("title", {"t": "Pourquoi<br>ça pique ?", "y": 440, "size": 100, "c": "pnk"}),
        ("emo", {"n": "razor", "x": 504, "y": 720, "s": 280, "loop": "shake"}),
        ("pill", {"t": "IL COUPE LE POIL, PAS LA RACINE", "y": 930, "c": "yel", "size": 38, "at": "racine"}),
        ("mascot", {"p": "explique", "side": "l", "h": 360, "y": 980, "at": "poil"}),
    ]},
    {"anchor": "Un poil normal", "enter": "whip", "els": [
        ("title", {"t": "Le bout du poil", "y": 380, "size": 80}),
        ("raw", {"html": HAIR, "y": 650}),
        ("pill", {"t": "NATUREL : FIN", "x": 290, "y": 880, "c": "grn", "size": 38, "at": "fin"}),
        ("pill", {"t": "RASÉ : PLAT", "x": 720, "y": 880, "c": "red", "size": 38, "at": "Rasé"}),
        ("ins", {"t": "Gros teubé", "y": 1000, "size": 100, "at": "gros"}),
    ]},
    {"anchor": "Et s'il paraît", "els": [
        ("cnt", {"t": "PREUVE 3/3"}),
        ("title", {"t": "Plus foncé ?", "y": 430, "size": 100, "c": "yel"}),
        ("emo", {"n": "sun", "x": 504, "y": 700, "s": 300, "loop": "spin", "at": "soleil"}),
        ("pill", {"t": "PAS ENCORE ÉCLAIRCI PAR LE SOLEIL", "y": 930, "c": "cya", "size": 36, "at": "éclairci"}),
    ]},
    {"anchor": "Et le plus fou", "enter": "zoomout", "els": [
        ("title", {"t": "Et le plus fou…", "y": 640, "size": 110, "c": "pnk", "anim": "slam"}),
    ]},
    {"anchor": "Si c'était vrai", "els": [
        ("emo", {"n": "man_bald", "x": 380, "y": 620, "s": 320}),
        ("emo", {"n": "razor", "x": 720, "y": 600, "s": 220, "at": "raseraient", "loop": "shake"}),
        ("flash", {"at": "crinière"}),
        ("gold", {"t": "UNE CRINIÈRE ?!", "y": 870, "size": 96, "at": "crinière"}),
        ("title", {"t": "Si c'était vrai…", "y": 400, "size": 86}),
    ]},
    {"anchor": "Et toi t'as", "enter": "punch", "els": [
        ("emo", {"n": "old_woman", "x": 330, "y": 640, "s": 320, "at": "grand-mère", "anim": "drop"}),
        ("title", {"t": "T'as cru<br>ta grand-mère", "y": 420, "size": 84, "c": "yel"}),
        ("mascot", {"p": "facepalm", "side": "r", "h": 400, "y": 900, "at": 0.2}),
        ("ins", {"t": "Espèce de neuneu", "y": 980, "size": 84, "at": "espèce"}),
    ]},
    {"anchor": "Allez avoue", "els": [
        ("title", {"t": "T'y croyais ?", "y": 420, "size": 110, "c": "yel"}),
        ("pill", {"t": "OUI", "x": 330, "y": 650, "c": "grn", "size": 100, "at": "croyais"}),
        ("pill", {"t": "NON", "x": 660, "y": 650, "c": "red", "size": 100, "at": "oui"}),
        ("pill", {"t": "RÉPONDS EN COMMENTAIRE", "x": 420, "y": 840, "c": "wht", "size": 38}),
        ("mascot", {"p": "pouce", "side": "r", "h": 340, "y": 1050, "at": 0.3}),
    ]},
]
