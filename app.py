import streamlit as st
import random

st.set_page_config(page_title="Konteógyár – Logikai Pletykajáték", page_icon="🕵️", layout="centered")

THEMES = {
    "🏢 A Lépcsőház": {
        "facts": {
            "KI": [
                {"text": "A közös képviselő", "tags": ["hivatalos", "férfi"]},
                {"text": "A harmadikon lakó néni", "tags": ["idős", "nő"]},
                {"text": "A postás", "tags": ["hivatalos", "egyenruhás"]},
                {"text": "A kutyás fiú", "tags": ["fiatal", "állatos"]}
            ],
            "MIKOR": [
                {"text": "Vasárnap hajnali 5-kor", "tags": ["reggel", "csendes"]},
                {"text": "A lépcsőház-takarításkor", "tags": ["nappal", "nyüzsgő"]},
                {"text": "Áramszünet alatt", "tags": ["sötét", "éjszaka"]},
                {"text": "Ebédidőben", "tags": ["nappal", "csendes"]}
            ],
            "MIT": [
                {"text": "kiöntötte a virágföldet", "tags": ["növény", "rendetlenség"]},
                {"text": "lezárta a pinceajtót", "tags": ["zár", "fém"]},
                {"text": "megvizsgálta a villanyórát", "tags": ["elektromos", "fém"]},
                {"text": "bedobott egy borítékot", "tags": ["papír", "titok"]}
            ],
            "HOL": [
                {"text": "a sötét pincében", "tags": ["zárt", "lent"]},
                {"text": "a tetőtéri padláson", "tags": ["zárt", "fent"]},
                {"text": "a lift előtt", "tags": ["nyilvános", "elektromos"]},
                {"text": "a kukatárolóban", "tags": ["nyilvános", "lent"]}
            ],
            "HOGYAN": [
                {"text": "papucsban lopakodva", "tags": ["csendes", "óvatos"]},
                {"text": "zseblámpával világítva", "tags": ["fényes", "óvatos"]},
                {"text": "hangosan fütyörészve", "tags": ["hangos", "nyugodt"]},
                {"text": "idegesen sietve", "tags": ["hangos", "kapkodó"]}
            ]
        },
        "twists": [
            {"slot": "KI", "type": "KONTEÓ", "req": "hivatalos", "hint": "Hivatalos / egyenruhás személy", "text": "a titkosszolgálat beépített ügynöke"},
            {"slot": "KI", "type": "FÉLREHALLÁS", "req": "idős", "hint": "Idősebb lakó", "text": "egy álruhás bűnbanda-főnök"},
            {"slot": "KI", "type": "SCI-FI", "req": "állatos", "hint": "Állattal kapcsolatos alak", "text": "egy alakváltó földönkívüli"},
            {"slot": "MIKOR", "type": "BALJÓS IDŐ", "req": "sötét", "hint": "Sötét / éjszakai időpont", "text": "a titkos kijárási tilalom legsötétebb órájában"},
            {"slot": "MIKOR", "type": "TÚLZÁS", "req": "nappal", "hint": "Nappali időpont", "text": "fényes nappal, mindenki szeme láttára"},
            {"slot": "MIT", "type": "KONTEÓ", "req": "elektromos", "hint": "Műszaki / elektromos tárgy", "text": "felszerelt egy katonai lehallgatókészüléket"},
            {"slot": "MIT", "type": "TÚLZÁS", "req": "papír", "hint": "Papír / irat alapú dolog", "text": "elrejtette az államtitkokat tartalmazó aktát"},
            {"slot": "MIT", "type": "SCI-FI", "req": "növény", "hint": "Növénnyel kapcsolatos dolog", "text": "radioaktív port szórt szét"},
            {"slot": "HOL", "type": "HELYTORZÍTÁS", "req": "zárt", "hint": "Zárt, eldugott helyiség", "text": "a titkos föld alatti atombunkerben"},
            {"slot": "HOL", "type": "KONTEÓ", "req": "nyilvános", "hint": "Mindenki által használt tér", "text": "a lezárt katonai bázis közepén"},
            {"slot": "HOGYAN", "type": "BALJÓS MÓD", "req": "óvatos", "hint": "Óvatos / lopakodó mozgás", "text": "mint egy profi mesterbűnöző"},
            {"slot": "HOGYAN", "type": "KONTEÓ", "req": "hangos", "hint": "Feltűnő / hangos viselkedés", "text": "titkos kódjeleket sugározva"}
        ]
    },
    "💼 Irodai Káosz": {
        "facts": {
            "KI": [
                {"text": "A főnök", "tags": ["vezető", "öltönyös"]},
                {"text": "A rendszergazda", "tags": ["műszaki", "fiatal"]},
                {"text": "A gyakornok", "tags": ["fiatal", "kezdő"]},
                {"text": "A portás", "tags": ["egyenruhás", "idős"]}
            ],
            "MIKOR": [
                {"text": "A hétfői értekezlet előtt", "tags": ["reggel", "feszült"]},
                {"text": "Éjfél után", "tags": ["éjszaka", "sötét"]},
                {"text": "Kávészünetben", "tags": ["nappal", "nyugodt"]},
                {"text": "Fizetésnapon", "tags": ["nappal", "feszült"]}
            ],
            "MIT": [
                {"text": "kihúzta a nyomtatót", "tags": ["műszaki", "elektromos"]},
                {"text": "kiöntötte a kávét", "tags": ["ital", "rendetlenség"]},
                {"text": "ledarált egy paksamétát", "tags": ["papír", "titok"]},
                {"text": "kicserélte a forgószéket", "tags": ["bútor", "tárgy"]}
            ],
            "HOL": [
                {"text": "a szerverszobában", "tags": ["zárt", "műszaki"]},
                {"text": "a teakonyhában", "tags": ["nyilvános", "ital"]},
                {"text": "a tárgyalóban", "tags": ["zárt", "vezető"]},
                {"text": "a mélygarázsban", "tags": ["lent", "sötét"]}
            ],
            "HOGYAN": [
                {"text": "sötét napszemüvegben", "tags": ["titkos", "feltűnő"]},
                {"text": "teljesen véletlenül", "tags": ["nyugodt", "véletlen"]},
                {"text": "feszülten körülnézve", "tags": ["óvatos", "titkos"]},
                {"text": "gumikesztyűben", "tags": ["óvatos", "profi"]}
            ]
        },
        "twists": [
            {"slot": "KI", "type": "KONTEÓ", "req": "vezető", "hint": "Vezető beosztású személy", "text": "a konkurens világcég beépített kémje"},
            {"slot": "KI", "type": "FÉLREHALLÁS", "req": "fiatal", "hint": "Fiatalabb munkatárs", "text": "egy világhírű hackerzseni"},
            {"slot": "MIKOR", "type": "BALJÓS IDŐ", "req": "feszült", "hint": "Feszült / fontos időpont", "text": "a tőzsdei összeomlás pillanatában"},
            {"slot": "MIKOR", "type": "IDŐTORZÍTÁS", "req": "éjszaka", "hint": "Éjszakai időpont", "text": "a titkos éjszakai adatlopás idején"},
            {"slot": "MIT", "type": "KONTEÓ", "req": "műszaki", "hint": "Műszaki / elektronikus eszköz", "text": "vírust telepített a központi számítógépre"},
            {"slot": "MIT", "type": "TÚLZÁS", "req": "papír", "hint": "Irat / papír alapú dolog", "text": "megsemmisítette a milliárdos csalás bizonyítékait"},
            {"slot": "MIT", "type": "SCI-FI", "req": "ital", "hint": "Itallal kapcsolatos", "text": "igazságszérumot kevert az automatába"},
            {"slot": "HOL", "type": "HELYTORZÍTÁS", "req": "zárt", "hint": "Zárt irodai helyiség", "text": "a titkosszolgálat főhadiszállásán"},
            {"slot": "HOL", "type": "KONTEÓ", "req": "lent", "hint": "Föld alatti / alsó szint", "text": "a titkos aranyrúd-raktárban"},
            {"slot": "HOGYAN", "type": "BALJÓS MÓD", "req": "óvatos", "hint": "Óvatos / nyom nélküli mozgás", "text": "mint egy profi bérgyilkos"},
            {"slot": "HOGYAN", "type": "FÉLREHALLÁS", "req": "titkos", "hint": "Titkolózó viselkedés", "text": "miközben rejtjelezett üzenetet küldött"}
        ]
    },

    "🏫 Iskolai Botrány": {
        "facts": {
            "KI": [
                {"text": "Az igazgató", "tags": ["vezető", "öltönyös"]},
                {"text": "A matektanár", "tags": ["tanár", "szigorú"]},
                {"text": "A gondnok", "tags": ["egyenruhás", "idős"]},
                {"text": "A büfés néni", "tags": ["étel", "nő"]}
            ],
            "MIKOR": [
                {"text": "Nagyszünetben", "tags": ["nappal", "nyüzsgő"]},
                {"text": "A tanévnyitó előtt", "tags": ["reggel", "ünnepi"]},
                {"text": "Kémiaóra alatt", "tags": ["nappal", "tudományos"]},
                {"text": "Iskolazárás után", "tags": ["éjszaka", "csendes"]}
            ],
            "MIT": [
                {"text": "elrejtette a krétát", "tags": ["tanítás", "fehér"]},
                {"text": "megkóstolta a menzás levest", "tags": ["étel", "folyadék"]},
                {"text": "bezárta a tornatermet", "tags": ["zár", "sport"]},
                {"text": "kicserélte a csengőt", "tags": ["elektromos", "hangos"]}
            ],
            "HOL": [
                {"text": "a tanári szobában", "tags": ["zárt", "tanár"]},
                {"text": "a sötét kazánházban", "tags": ["zárt", "lent"]},
                {"text": "a büfé pultja mögött", "tags": ["étel", "nyilvános"]},
                {"text": "az iskolaudvaron", "tags": ["szabadban", "nyilvános"]}
            ],
            "HOGYAN": [
                {"text": "lábujjhegyen lopakodva", "tags": ["csendes", "óvatos"]},
                {"text": "hangosan nevetve", "tags": ["hangos", "vidám"]},
                {"text": "gumikesztyűben", "tags": ["óvatos", "tudományos"]},
                {"text": "nagyon álmosan", "tags": ["csendes", "lassú"]}
            ]
        },
        "twists": [
            {"slot": "KI", "type": "KONTEÓ", "req": "vezető", "hint": "Iskolavezető / tanár", "text": "a titkos társaság nagymestere"},
            {"slot": "KI", "type": "FÉLREHALLÁS", "req": "étel", "hint": "Étellel foglalkozó személy", "text": "egy álruhás ételkritikus kém"},
            {"slot": "MIKOR", "type": "BALJÓS IDŐ", "req": "csendes", "hint": "Csendes / üres időpont", "text": "a titkos éjféli szeánsz közepén"},
            {"slot": "MIKOR", "type": "TÚLZÁS", "req": "nappal", "hint": "Nappali tanítási idő", "text": "a világsajtó kamerái előtt"},
            {"slot": "MIT", "type": "SCI-FI", "req": "tudományos", "hint": "Kémiai / tanítási eszköz", "text": "kotyvasztott egy láthatatlanná tévő bájitalt"},
            {"slot": "MIT", "type": "KONTEÓ", "req": "elektromos", "hint": "Elektromos / hangos eszköz", "text": "agykontroll-sugárzót épített be"},
            {"slot": "MIT", "type": "TÚLZÁS", "req": "étel", "hint": "Étellel kapcsolatos", "text": "aranyrögöket főzött bele a kondérba"},
            {"slot": "HOL", "type": "HELYTORZÍTÁS", "req": "zárt", "hint": "Zárt iskolai helyiség", "text": "a titkos föld alatti alkimista laborban"},
            {"slot": "HOL", "type": "KONTEÓ", "req": "nyilvános", "hint": "Nyilvános tér", "text": "az űrállomás parancsnoki hídján"},
            {"slot": "HOGYAN", "type": "BALJÓS MÓD", "req": "óvatos", "hint": "Óvatos / kesztyűs mozdulat", "text": "mint egy őrült tudós"},
            {"slot": "HOGYAN", "type": "FÉLREHALLÁS", "req": "hangos", "hint": "Hangos viselkedés", "text": "ördögi kacajjal"}
        ]
    },

    "🏘️ Kisvárosi Piac": {
        "facts": {
            "KI": [
                {"text": "A polgármester", "tags": ["vezető", "öltönyös"]},
                {"text": "A pék", "tags": ["étel", "egyenruhás"]},
                {"text": "A plébános", "tags": ["egyenruhás", "idős"]},
                {"text": "A kertész", "tags": ["növény", "szabadban"]}
            ],
            "MIKOR": [
                {"text": "Szombat hajnalban", "tags": ["reggel", "csendes"]},
                {"text": "A déli harangszókor", "tags": ["nappal", "hangos"]},
                {"text": "Vihar előtt", "tags": ["sötét", "feszült"]},
                {"text": "Záróra után", "tags": ["éjszaka", "csendes"]}
            ],
            "MIT": [
                {"text": "elásott egy faládát", "tags": ["föld", "titok"]},
                {"text": "megmérte a dinnyét", "tags": ["étel", "növény"]},
                {"text": "lecserélte a cégtáblát", "tags": ["fém", "magas"]},
                {"text": "megöntözte a palántát", "tags": ["növény", "víz"]}
            ],
            "HOL": [
                {"text": "a főtéri szökőkútnál", "tags": ["víz", "nyilvános"]},
                {"text": "a pékség kemencéjénél", "tags": ["zárt", "étel"]},
                {"text": "a templomkertben", "tags": ["növény", "csendes"]},
                {"text": "a piac végén", "tags": ["nyilvános", "szabadban"]}
            ],
            "HOGYAN": [
                {"text": "kalapban és sálban", "tags": ["álca", "óvatos"]},
                {"text": "teljesen gyanútlanul", "tags": ["nyugodt", "véletlen"]},
                {"text": "sietség nélkül", "tags": ["nyugodt", "lassú"]},
                {"text": "halkan suttogva", "tags": ["csendes", "titkos"]}
            ]
        },
        "twists": [
            {"slot": "KI", "type": "KONTEÓ", "req": "vezető", "hint": "Városi vezető", "text": "a titkos háttérhatalom helytartója"},
            {"slot": "KI", "type": "FÉLREHALLÁS", "req": "egyenruhás", "hint": "Munkaruhás / egyenruhás alak", "text": "egy álruhás kincsvadász"},
            {"slot": "MIKOR", "type": "BALJÓS IDŐ", "req": "csendes", "hint": "Csendes / néptelen időpont", "text": "a titkos éjféli találkozó órájában"},
            {"slot": "MIKOR", "type": "TÚLZÁS", "req": "feszült", "hint": "Viharos / feszült időpont", "text": "a napfogyatkozás pillanatában"},
            {"slot": "MIT", "type": "TÚLZÁS", "req": "föld", "hint": "Földdel / ásással kapcsolatos", "text": "elrejtett egy láda kalózaranyat"},
            {"slot": "MIT", "type": "SCI-FI", "req": "növény", "hint": "Növénnyel / terméssel kapcsolatos", "text": "idegen bolygóról származó magokat ültetett"},
            {"slot": "HOL", "type": "HELYTORZÍTÁS", "req": "nyilvános", "hint": "Nyilvános szabadtéri hely", "text": "a titkos katonai kísérleti telepen"},
            {"slot": "HOL", "type": "KONTEÓ", "req": "zárt", "hint": "Zárt helyiség", "text": "a föld alatti aranybánya mélyén"},
            {"slot": "HOGYAN", "type": "BALJÓS MÓD", "req": "álca", "hint": "Eltakart / álcázott megjelenés", "text": "mint egy nemzetközi mesterkém"},
        
                    {"slot": "HOGYAN", "type": "KONTEÓ", "req": "titkos", "hint": "Titkolózó viselkedés", "text": "titkos kódokat suttogva a mikrofonba"}
        ]
    }
}
if "original_story" in st.session_state and st.session_state.original_story:
    if isinstance(st.session_state.original_story.get("KI"), str):
        st.session_state.clear()

defaults = {
    "players": ["Anna", "Bence", "Csilla", "Dávid", "Eszter"],
    "scores": {},
    "round_num": 1,
    "max_rounds": 4,
    "selected_theme": "🏢 A Lépcsőház",
    "phase": "setup",
    "witness": "",
    "gossipers": [],
    "original_story": {},
    "current_story": {},
    "witness_clue": "",
    "applied_twists": [],
    "hands": {},
    "turn_index": 0,
    "show_hand": False,
    "voter_index": 0,
    "votes": {}
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

def start_new_round():
    players = st.session_state.players
    w_idx = (st.session_state.round_num - 1) % len(players)
    witness = players[w_idx]
    gossipers = [p for p in players if p != witness]

    theme_data = THEMES[st.session_state.selected_theme]
    orig = {slot: random.choice(options) for slot, options in theme_data["facts"].items()}

    deck = theme_data["twists"].copy()
    random.shuffle(deck)
    hands = {}
    for g in gossipers:
        hands[g] = [deck.pop() for _ in range(min(4, len(deck)))]

    st.session_state.witness = witness
    st.session_state.gossipers = gossipers
    st.session_state.original_story = orig
    st.session_state.current_story = {slot: obj.copy() for slot, obj in orig.items()}
    st.session_state.witness_clue = ""
    st.session_state.applied_twists = []
    st.session_state.hands = hands
    st.session_state.turn_index = 0
    st.session_state.show_hand = False
    st.session_state.phase = "witness_view"
st.title("🕵️ Konteógyár – Logikai Pletykajáték")

if st.session_state.phase == "setup":
    st.session_state.selected_theme = st.selectbox("Válassz témakört:", list(THEMES.keys()))
    player_count = st.slider("Játékosok száma (ajánlott: 4–6 fő):", 3, 7, 5)
    default_names = ["Anna", "Bence", "Csilla", "Dávid", "Eszter", "Feri", "Gréta"]
    current_players = []
    cols = st.columns(player_count)
    for i in range(player_count):
        with cols[i]:
            name = st.text_input(
                f"{i + 1}. játékos:",
                value=st.session_state.players[i] if i < len(st.session_state.players) else default_names[i],
                key=f"k_player_{i}"
            )
            if name.strip():
                current_players.append(name.strip())

    st.session_state.max_rounds = st.slider("Hány körös legyen a játék?", 2, 10, player_count)

    if len(set(current_players)) < player_count:
        st.warning("Minden játékosnak adj meg egyedi nevet!")
    elif st.button("🚀 Játék indítása", type="primary", use_container_width=True):
        st.session_state.players = current_players
        st.session_state.scores = {p: 0 for p in current_players}
        st.session_state.round_num = 1
        start_new_round()
        st.rerun()

elif st.session_state.phase == "witness_view":
    st.info(f"👁️ **{st.session_state.round_num} / {st.session_state.max_rounds}. kör** | Szemtanú: **{st.session_state.witness}**")
    st.subheader(f"Add át a képernyőt a Szemtanúnak: **{st.session_state.witness}**")
    if not st.session_state.show_hand:
        if st.button("🔍 Eredeti tények megtekintése", type="primary", use_container_width=True):
            st.session_state.show_hand = True
            st.rerun()
    else:
        orig = st.session_state.original_story
        st.success(
            f"**Az eredeti, ártatlan tény:**\n\n"
            f"👉 **{orig['KI']['text']}** *{orig['MIKOR']['text'].lower()}* **{orig['MIT']['text']}** *{orig['HOL']['text']}*, **{orig['HOGYAN']['text']}**."
        )
        clue = st.text_input("Adj meg egy **1 szavas kulcsszót** a nyomozóknak (ami utal az eredeti tényekre, pl. *Hétvége, Kaja, Sötét*):")
        if st.button("🙈 Kulcsszó rögzítése és Pletyka indítása!", type="primary", use_container_width=True):
            if not clue.strip():
                st.warning("Írj be egy 1 szavas kulcsszót!")
            else:
                st.session_state.witness_clue = clue.strip().upper()
                st.session_state.show_hand = False
                st.session_state.phase = "gossip_turn"
                st.rerun()

elif st.session_state.phase == "gossip_turn":
    gossipers = st.session_state.gossipers
    if st.session_state.turn_index < len(gossipers):
        curr_g = gossipers[st.session_state.turn_index]
        st.info(f"🗣️ Pletyka fázis ({st.session_state.turn_index + 1}/{len(gossipers)}) | Következik: **{curr_g}**")
        if not st.session_state.show_hand:
            if st.button(f"👀 {curr_g} kártyáinak megnyitása", type="primary", use_container_width=True):
                st.session_state.show_hand = True
                st.rerun()
        else:
            cs = st.session_state.current_story
            st.warning(
                f"**Az aktuális sztori előtted:**\n\n"
                f"📰 **{cs['KI']['text']}** *{cs['MIKOR']['text'].lower()}* **{cs['MIT']['text']}** *{cs['HOL']['text']}*, **{cs['HOGYAN']['text']}**."
            )
            st.write("### Válassz 1 illeszkedő Eltérítő kártyát a kezedből:")
            hand = st.session_state.hands[curr_g]
            valid_found = False
            for idx, card in enumerate(hand):
                target_slot_tags = cs[card["slot"]]["tags"]
                is_valid = card["req"] in target_slot_tags
                if is_valid:
                    valid_found = True
                    btn_label = f"✅ [{card['slot']} – {card['type']}: {card['hint']}] ➔ „{card['text']}”"
                    if st.button(btn_label, key=f"play_card_{curr_g}_{idx}", use_container_width=True):
                        st.session_state.current_story[card["slot"]]["text"] = card["text"]
                        st.session_state.applied_twists.append((curr_g, card))
                        st.session_state.show_hand = False
                        st.session_state.turn_index += 1
                        st.rerun()
                else:
                    st.button(
                        f"🚫 [{card['slot']} – {card['type']}: {card['hint']}] (Nem illik az aktuális mondatra)",
                        key=f"disabled_{curr_g}_{idx}",
                        disabled=True,
                        use_container_width=True
                    )
            if not valid_found:
                st.info("Egyik lapod sem illik a jelenlegi mondatra – most továbbadod változatlanul!")
                if st.button("➡️ Továbbadás", type="primary", use_container_width=True):
                    st.session_state.show_hand = False
                    st.session_state.turn_index += 1
                    st.rerun()
    else:
        st.success("✅ A pletyka körbeért! Készen álltok a Híradóra és a logikai visszafejtésre?")
        if st.button("📺 Végső Konteó felolvasása és Nyomozás!", type="primary", use_container_width=True):
            st.session_state.voter_index = 0
            st.session_state.votes = {}
            st.session_state.phase = "deduce"
            st.rerun()
elif st.session_state.phase == "deduce":
    cs = st.session_state.current_story
    theme_data = THEMES[st.session_state.selected_theme]
    st.subheader("📺 A Végső Konteó (Híradó)")
    st.error(
        f"🚨 **RENDKÍVÜLI HÍREK:**\n\n"
        f"### „{cs['KI']['text']} {cs['MIKOR']['text'].lower()} {cs['MIT']['text']} {cs['HOL']['text']}, {cs['HOGYAN']['text']}!”"
    )

    st.success(f"🔑 **A Szemtanú 1 szavas kulcsszava:** **{st.session_state.witness_clue}**")

    revealed_twists = [f"**{card['slot']}** ({card['type']} – *{card['hint']}*)" for _, card in st.session_state.applied_twists]
    random.Random(st.session_state.round_num).shuffle(revealed_twists)
    if revealed_twists:
        st.info(f"🧩 **Használt eltérítők logikai nyomai:** {' | '.join(revealed_twists)}")
    else:
        st.info("🧩 Ebben a körben nem történt eltérítés!")

    voters = st.session_state.gossipers
    if st.session_state.voter_index < len(voters):
        curr_v = voters[st.session_state.voter_index]
        st.write(f"### 🕵️ Logikai visszafejtés – Most tippel: **{curr_v}**")
        with st.form(key=f"deduce_form_{curr_v}"):
            guesses = {}
            for slot, options in theme_data["facts"].items():
                option_texts = [o["text"] for o in options]
                guesses[slot] = st.selectbox(
                    f"Mi volt az eredeti **{slot}?** (Jelenleg: *{cs[slot]['text']}*)",
                    options=option_texts,
                    key=f"v_{curr_v}_{slot}"
                )
            if st.form_submit_button("✅ Tipp leadása és Továbbadás", type="primary", use_container_width=True):
                st.session_state.votes[curr_v] = guesses
                st.session_state.voter_index += 1
                st.rerun()
    else:
        st.success("✅ Minden nyomozó leadta a visszafejtését!")
        if st.button("🎉 Eredeti tények felfedése és Pontozás!", type="primary", use_container_width=True):
            orig = st.session_state.original_story
            round_gain = {p: 0 for p in st.session_state.players}
            total_correct_guesses = 0

            for voter, guesses in st.session_state.votes.items():
                for slot, true_obj in orig.items():
                    if guesses.get(slot) == true_obj["text"]:
                        round_gain[voter] += 1
                        total_correct_guesses += 1

            for gossiper, card in st.session_state.applied_twists:
                slot = card["slot"]
                wrong_count = sum(1 for v, g in st.session_state.votes.items() if v != gossiper and g.get(slot) != orig[slot]["text"])
                if wrong_count >= max(1, len(voters) - 2):
                    round_gain[gossiper] += 1

            max_possible = len(voters) * 5
            ratio = total_correct_guesses / max_possible if max_possible > 0 else 0
            if 0.3 <= ratio <= 0.85:
                round_gain[st.session_state.witness] += 3
            elif total_correct_guesses > 0:
                round_gain[st.session_state.witness] += 1

            st.session_state.last_round_gain = round_gain
            for p, pts in round_gain.items():
                st.session_state.scores[p] += pts
            st.session_state.phase = "results"
            st.rerun()

elif st.session_state.phase == "results":
    orig = st.session_state.original_story
    st.subheader(f"📂 {st.session_state.round_num}. kör – Titkos Akta felnyitása")
    st.success(
        f"**Az eredeti, ártatlan tény ez volt:**\n\n"
        f"👉 **{orig['KI']['text']}** *{orig['MIKOR']['text'].lower()}* **{orig['MIT']['text']}** *{orig['HOL']['text']}*, **{orig['HOGYAN']['text']}**."
    )

    st.write("### 🔄 Hogyan torzult el a pletyka?")
    for gossiper, card in st.session_state.applied_twists:
        st.write(f"- **{gossiper}** kijátszott egy **{card['type']}** lapot (`{card['slot']}` – *{card['hint']}*): *„{card['text']}”*")

    st.write("### 🏆 Pontszámok:")
    for p, pts in sorted(st.session_state.scores.items(), key=lambda x: x[1], reverse=True):
        st.write(f"**{p}:** {pts} pont (ebben a körben: +{st.session_state.last_round_gain.get(p, 0)})")

    if st.session_state.round_num < st.session_state.max_rounds:
        if st.button("➡️ Következő kör indítása", type="primary", use_container_width=True):
            st.session_state.round_num += 1
            start_new_round()
            st.rerun()
    else:
        st.balloons()
        st.success("🏆 Vége a játéknak! Gratulálunk a Főszerkesztőnek!")
        if st.button("🔄 Új játék indítása", use_container_width=True):
            st.session_state.phase = "setup"
            st.rerun()
