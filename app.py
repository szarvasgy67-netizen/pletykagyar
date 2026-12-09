import streamlit as st
import random

st.set_page_config(page_title="Konteógyár – Pletykafészek", page_icon="🕵️", layout="centered")

BASE_FACTS = {
    "KI": ["A postás", "A nagymama", "A matektanár", "A szomszéd bácsi", "A macska", "A pék"],
    "MIKOR": ["Hétfő reggel", "Ebéd után", "Éjfélkor", "Vasárnap délelőtt", "Munkaidőben", "Szürkületkor"],
    "MIT": ["elejtett egy kiflit", "megöntözte a virágot", "elrejtett egy kulcsot", "elaludt a padon", "kicserélt egy izzót", "megszámolta az aprópénzt"],
    "HOL": ["a pékség előtt", "a buszmegállóban", "a lépcsőházban", "a piacon", "a parkban", "a könyvtárban"],
    "HOGYAN": ["véletlenül", "nagyon álmosan", "fütyörészve", "sietve", "óvatosan", "unottan"]
}

TWIST_CARDS = [
    {"slot": "KI", "type": "FÉLREHALLÁS", "text": "egy álruhás polgármester"},
    {"slot": "KI", "type": "KONTEÓ", "text": "a titkos háttérhatalom ügynöke"},
    {"slot": "KI", "type": "TÚLZÁS", "text": "egy világhírű filmsztár"},
    {"slot": "KI", "type": "SCI-FI", "text": "egy embernek álcázott földönkívüli"},
    {"slot": "MIKOR", "type": "BALJÓS IDŐ", "text": "pontosan teliholdkor"},
    {"slot": "MIKOR", "type": "IDŐTORZÍTÁS", "text": "a titkos éjszakai kijárási tilalom alatt"},
    {"slot": "MIKOR", "type": "TÚLZÁS", "text": "percre pontosan a világvége előtt"},
    {"slot": "MIKOR", "type": "KONTEÓ", "text": "az állami áramszünet közepén"},
    {"slot": "MIT", "type": "TÚLZÁS", "text": "elásott egy láda aranyrudat"},
    {"slot": "MIT", "type": "KONTEÓ", "text": "méreggel locsolta a lehallgatókészüléket"},
    {"slot": "MIT", "type": "FÉLREHALLÁS", "text": "hatástalanított egy ketyegő időzítőt"},
    {"slot": "MIT", "type": "SCI-FI", "text": "jelet küldött az anyahajónak"},
    {"slot": "HOL", "type": "HELYTORZÍTÁS", "text": "a titkos föld alatti atombunkerben"},
    {"slot": "HOL", "type": "KONTEÓ", "text": "a lezárt katonai bázis kerítésénél"},
    {"slot": "HOL", "type": "TÚLZÁS", "text": "a királyi palota kincstárában"},
    {"slot": "HOL", "type": "FÉLREHALLÁS", "text": "egy elhagyatott metróalagútban"},
    {"slot": "HOGYAN", "type": "BALJÓS MÓD", "text": "ördögi kacajjal"},
    {"slot": "HOGYAN", "type": "KONTEÓ", "text": "titkos morzejeleket villogtatva"},
    {"slot": "HOGYAN", "type": "TÚLZÁS", "text": "lézerfegyverrel a kezében"},
    {"slot": "HOGYAN", "type": "FÉLREHALLÁS", "text": "napszemüvegben és álbajuszban"}
]
defaults = {
    "players": ["Anna", "Bence", "Csilla", "Dávid", "Eszter"],
    "scores": {},
    "round_num": 1,
    "max_rounds": 5,
    "phase": "setup",
    "witness": "",
    "gossipers": [],
    "original_story": {},
    "current_story": {},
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

    orig = {slot: random.choice(options) for slot, options in BASE_FACTS.items()}

    deck = TWIST_CARDS.copy()
    random.shuffle(deck)
    hands = {}
    for g in gossipers:
        hands[g] = [deck.pop() for _ in range(min(4, len(deck)))]

    st.session_state.witness = witness
    st.session_state.gossipers = gossipers
    st.session_state.original_story = orig
    st.session_state.current_story = orig.copy()
    st.session_state.applied_twists = []
    st.session_state.hands = hands
    st.session_state.turn_index = 0
    st.session_state.show_hand = False
    st.session_state.phase = "witness_view"
st.title("🕵️ Konteógyár – Pletykafészek")

if st.session_state.phase == "setup":
    st.caption("Ártatlan hétköznapi tényekből gyártott összeesküvés-elméletek és logikai visszafejtés!")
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
            f"👉 **{orig['KI']}** *{orig['MIKOR'].lower()}* **{orig['MIT']}** *{orig['HOL']}*, **{orig['HOGYAN']}**."
        )
        if st.button("🙈 Megjegyeztem, indulhat a pletyka!", type="primary", use_container_width=True):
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
                f"📰 **{cs['KI']}** *{cs['MIKOR'].lower()}* **{cs['MIT']}** *{cs['HOL']}*, **{cs['HOGYAN']}**."
            )
            st.write("### Válassz 1 Eltérítő kártyát a kezedből:")
            hand = st.session_state.hands[curr_g]
            for idx, card in enumerate(hand):
                btn_label = f"🃏 [{card['slot']} – {card['type']}] ➔ „{card['text']}”"
                if st.button(btn_label, key=f"play_card_{curr_g}_{idx}", use_container_width=True):
                    st.session_state.current_story[card["slot"]] = card["text"]
                    st.session_state.applied_twists.append((curr_g, card))
                    st.session_state.show_hand = False
                    st.session_state.turn_index += 1
                    st.rerun()
    else:
        st.success("✅ A pletyka körbeért! Készen álltok a Híradóra és a visszafejtésre?")
        if st.button("📺 Végső Konteó felolvasása és Nyomozás!", type="primary", use_container_width=True):
            st.session_state.voter_index = 0
            st.session_state.votes = {}
            st.session_state.phase = "deduce"
            st.rerun()

elif st.session_state.phase == "deduce":
    cs = st.session_state.current_story
    st.subheader("📺 A Végső Konteó (Híradó)")
    st.error(
        f"🚨 **RENDKÍVÜLI HÍREK:**\n\n"
        f"### „{cs['KI']} {cs['MIKOR'].lower()} {cs['MIT']} {cs['HOL']}, {cs['HOGYAN']}!”"
    )

    # Megkeverve mutatjuk, milyen eltérítő kártyák kerültek játékba
    revealed_twists = [f"**{card['type']}** ({card['slot']})" for _, card in st.session_state.applied_twists]
    random.Random(st.session_state.round_num).shuffle(revealed_twists)
    st.info(f"🧩 **A nyomozók által talált eltérítési nyomok (megkeverve):** {', '.join(revealed_twists)}")

    voters = st.session_state.gossipers
    if st.session_state.voter_index < len(voters):
        curr_v = voters[st.session_state.voter_index]
        st.write(f"### 🕵️ Visszafejtés – Most tippel: **{curr_v}**")
        with st.form(key=f"deduce_form_{curr_v}"):
            guesses = {}
            for slot, options in BASE_FACTS.items():
                guesses[slot] = st.selectbox(
                    f"Mi volt az eredeti **{slot}?** (Jelenleg: *{cs[slot]}*)",
                    options=options,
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

            # Tippelők pontozása
            for voter, guesses in st.session_state.votes.items():
                for slot, true_val in orig.items():
                    if guesses.get(slot) == true_val:
                        round_gain[voter] += 1
                        total_correct_guesses += 1

            # Eltérítő bónusz (+1 pont, ha legalább 2 ember rosszul tippelte azt az oszlopot, amit te takartál le)
            for gossiper, card in st.session_state.applied_twists:
                slot = card["slot"]
                wrong_count = sum(1 for v, g in st.session_state.votes.items() if v != gossiper and g.get(slot) != orig[slot])
                if wrong_count >= max(1, len(voters) - 2):
                    round_gain[gossiper] += 1

            # Szemtanú pontozása (Dixit-egyensúly)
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
        f"👉 **{orig['KI']}** *{orig['MIKOR'].lower()}* **{orig['MIT']}** *{orig['HOL']}*, **{orig['HOGYAN']}**."
    )

    st.write("### 🔄 Hogyan torzult el a pletyka?")
    for gossiper, card in st.session_state.applied_twists:
        st.write(f"- **{gossiper}** kijátszott egy **{card['type']}** lapot (`{card['slot']}`): *„{card['text']}”*")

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
