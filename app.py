import streamlit as st
import random
import csv
import os

st.set_page_config(page_title="Konteógyár – Vak-csere & Kihallgatás", page_icon="🕵️", layout="centered")

SLOTS = ["KI", "MIKOR", "HOL", "MIT", "HOGYAN"]

def load_konteo_csv(csv_path="konteokartyak.csv"):
    pool = {s: [] for s in SLOTS}
    motivations = []
    if os.path.exists(csv_path):
        with open(csv_path, mode="r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f, delimiter=";")
            for row in reader:
                t = row.get("tipus", "").strip().upper()
                sz = row.get("szoveg", "").strip()
                if t in pool and sz:
                    pool[t].append(sz)
                elif t == "MOTIVACIO" and sz:
                    motivations.append(sz)
    return pool, motivations

defaults = {
    "players": ["Anna", "Bence", "Csilla", "Dávid"],
    "scores": {},
    "round_num": 1,
    "max_rounds": 4,
    "phase": "setup",
    "host": "",
    "gossipers": [],
    "original_cards": {},
    "board_cards": {},
    "swapped_slots": {},
    "host_motivation": "",
    "hands": {},
    "turn_index": 0,
    "show_secret": False,
    "voter_index": 0,
    "votes": {}
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

pool, motivations = load_konteo_csv("konteokartyak.csv")

def start_new_round():
    players = st.session_state.players
    h_idx = (st.session_state.round_num - 1) % len(players)
    host = players[h_idx]
    gossipers = [p for p in players if p != host]

    orig = {}
    hands = {g: [] for g in gossipers}

    for slot in SLOTS:
        available = pool[slot].copy()
        random.shuffle(available)
        orig[slot] = available.pop()
        for g in gossipers:
            if available:
                hands[g].append({"slot": slot, "text": available.pop()})

    for g in gossipers:
        random.shuffle(hands[g])

    st.session_state.host = host
    st.session_state.gossipers = gossipers
    st.session_state.original_cards = orig
    st.session_state.board_cards = orig.copy()
    st.session_state.swapped_slots = {}
    st.session_state.host_motivation = random.choice(motivations) if motivations else "Kérdezz ki mindenkit!"
    st.session_state.hands = hands
    st.session_state.turn_index = 0
    st.session_state.show_secret = False
    st.session_state.phase = "host_brief"
st.title("🕵️ Konteógyár – Vak-csere & Kihallgatás")

if st.session_state.phase == "setup":
    st.caption("Beérkezik az 5 lapos hír – a pletykások vakon kicserélik, a Műsorvezető pedig a titkos célja szerint kihallgatja őket!")
    player_count = st.slider("Játékosok száma (1 Műsorvezető + 3–4 Pletykás):", 4, 5, 4)
    default_names = ["Anna", "Bence", "Csilla", "Dávid", "Eszter"]
    current_players = []
    cols = st.columns(player_count)
    for i in range(player_count):
        with cols[i]:
            name = st.text_input(
                f"{i + 1}. játékos:",
                value=st.session_state.players[i] if i < len(st.session_state.players) else default_names[i],
                key=f"vc_player_{i}"
            )
            if name.strip():
                current_players.append(name.strip())

    st.session_state.max_rounds = st.slider("Hány körös legyen a játék?", 2, 10, player_count)

    if any(len(pool[s]) < player_count for s in SLOTS):
        st.error("Hiányzik a `konteokartyak.csv` fájl, vagy túl kevés kártya van benne!")
    elif len(set(current_players)) < player_count:
        st.warning("Minden játékosnak adj meg egyedi nevet!")
    elif st.button("🚀 Játék indítása", type="primary", use_container_width=True):
        st.session_state.players = current_players
        st.session_state.scores = {p: 0 for p in current_players}
        st.session_state.round_num = 1
        start_new_round()
        st.rerun()

elif st.session_state.phase == "host_brief":
    st.info(f"🎙️ **{st.session_state.round_num} / {st.session_state.max_rounds}. kör** | Műsorvezető: **{st.session_state.host}**")
    st.subheader(f"Add át a képernyőt a Műsorvezetőnek: **{st.session_state.host}**")
    if not st.session_state.show_secret:
        if st.button("👀 Eredeti hír és Titkos Motivációm megnyitása", type="primary", use_container_width=True):
            st.session_state.show_secret = True
            st.rerun()
    else:
        orig = st.session_state.original_cards
        st.success(
            f"**📰 Az eredeti, beérkezett hír (csak te látod!):**\n\n"
            f"👉 **{orig['KI']}** *{orig['MIKOR']}* **{orig['HOL']}** **{orig['MIT']}**, *{orig['HOGYAN']}*!"
        )
        st.warning(f"🎭 **A te Titkos Műsorvezetői Motivációd:**\n\n**{st.session_state.host_motivation}**")
        if st.button("🙈 Megjegyeztem, jöhetnek a vak-cserék!", type="primary", use_container_width=True):
            st.session_state.show_secret = False
            st.session_state.phase = "blind_swap"
            st.rerun()

elif st.session_state.phase == "blind_swap":
    gossipers = st.session_state.gossipers
    if st.session_state.turn_index < len(gossipers):
        curr_g = gossipers[st.session_state.turn_index]
        st.info(f"🃏 Vak-csere ({st.session_state.turn_index + 1}/{len(gossipers)}) | Következik: **{curr_g}**")
        if not st.session_state.show_secret:
            if st.button(f"👀 {curr_g} lapjainak megnyitása", type="primary", use_container_width=True):
                st.session_state.show_secret = True
                st.rerun()
        else:
            st.write("Az asztalon 5 lefordított kártya fekszik (`KI, MIKOR, HOL, MIT, HOGYAN`). **Nem látod, mi van rajtuk!**")
            already_swapped = set(st.session_state.swapped_slots.keys())
            if already_swapped:
                st.caption(f"Már lecserélt helyek (ezekhez már nem nyúlhatsz): **{', '.join(already_swapped)}**")

            st.write("### Válassz 1 kártyát a kezedből, amivel vakon lecseréled a megfelelő lefordított lapot:")
            hand = st.session_state.hands[curr_g]
            for idx, card in enumerate(hand):
                slot = card["slot"]
                if slot in already_swapped:
                    st.button(
                        f"🚫 [{slot}] „{card['text']}” (Ezt a helyet már lecserélte valaki)",
                        key=f"blocked_{curr_g}_{idx}",
                        disabled=True,
                        use_container_width=True
                    )
                else:
                    if st.button(
                        f"🔄 [{slot}] Lecserélem erre: „{card['text']}”",
                        key=f"swap_{curr_g}_{idx}",
                        use_container_width=True
                    ):
                        st.session_state.board_cards[slot] = card["text"]
                        st.session_state.swapped_slots[slot] = curr_g
                        st.session_state.show_secret = False
                        st.session_state.turn_index += 1
                        st.rerun()
    else:
        st.success("✅ Minden pletykás végrehajtotta a vak-cserét!")
        if st.button("📺 Kártyák felfordítása és Élő Kihallgatás!", type="primary", use_container_width=True):
            st.session_state.voter_index = 0
            st.session_state.votes = {}
            st.session_state.phase = "interrogation"
            st.rerun()
elif st.session_state.phase == "interrogation":
    bc = st.session_state.board_cards
    st.subheader(f"📺 Élő Híradó & Kihallgatás (Műsorvezető: {st.session_state.host})")
    st.error(
        f"🚨 **A FELFORDÍTOTT HÍR:**\n\n"
        f"### „{bc['KI']} {bc['MIKOR']} {bc['HOL']} {bc['MIT']}, {bc['HOGYAN']}!”"
    )

    cols = st.columns(5)
    for idx, slot in enumerate(SLOTS):
        with cols[idx]:
            st.markdown(f"**{slot}**\n\n{bc[slot]}")

    orig_count = 5 - len(st.session_state.swapped_slots)
    st.info(
        f"🎙️ **Kihallgatási fázis:** Az 5 kártyából **{orig_count} db EREDETI**, és **{len(st.session_state.swapped_slots)} db HAMIS (cserélt)**! "
        f"A Műsorvezető ({st.session_state.host}) most kérdéseket tesz fel a titkos motivációja alapján, a pletykások pedig érvelnek és blöffölnek!"
    )

    if st.button("🗳️ Kihallgatás lezárása és Titkos Szavazás indítása", type="primary", use_container_width=True):
        st.session_state.voter_index = 0
        st.session_state.votes = {}
        st.session_state.phase = "vote_cards"
        st.rerun()

elif st.session_state.phase == "vote_cards":
    bc = st.session_state.board_cards
    voters = st.session_state.gossipers
    orig_count = 5 - len(st.session_state.swapped_slots)

    st.subheader("🗳️ Titkos Szavazás – Melyik az EREDETI?")
    if st.session_state.voter_index < len(voters):
        curr_v = voters[st.session_state.voter_index]
        st.info(f"Most szavaz: **{curr_v}** (Jelöld be pontosan azt a **{orig_count} darab** kártyát, amelyik szerinted az EREDETI hír része volt!)")

        with st.form(key=f"vote_orig_{curr_v}"):
            selected_orig = []
            for slot in SLOTS:
                label = f"**[{slot}]** {bc[slot]}"
                if st.session_state.swapped_slots.get(slot) == curr_v:
                    label += " *(⚠️ Ezt te cserélted ki!)*"
                if st.checkbox(label, key=f"chk_{curr_v}_{slot}"):
                    selected_orig.append(slot)

            if st.form_submit_button("✅ Szavazat leadása és Továbbadás", type="primary", use_container_width=True):
                if len(selected_orig) != orig_count:
                    st.warning(f"Pontosan {orig_count} darab kártyát jelölj be eredetinek!")
                else:
                    st.session_state.votes[curr_v] = selected_orig
                    st.session_state.voter_index += 1
                    st.rerun()
    else:
        st.success("✅ Mindenki leadta a tippjét!")
        if st.button("🎉 Titkos Akta felnyitása és Pontozás!", type="primary", use_container_width=True):
            orig = st.session_state.original_cards
            swapped = st.session_state.swapped_slots
            true_orig_slots = {s for s in SLOTS if s not in swapped}

            round_gain = {p: 0 for p in st.session_state.players}
            for voter, guesses in st.session_state.votes.items():
                # +1 pont minden eltalált eredeti lapért
                for g_slot in guesses:
                    if g_slot in true_orig_slots:
                        round_gain[voter] += 1

            # +2 blöff-bónusz annak, akinek a hamis kártyáját legalább 1 másik játékos eredetinek hitte
            for slot, swapper in swapped.items():
                fooled = sum(1 for v, g in st.session_state.votes.items() if v != swapper and slot in g)
                if fooled >= 1:
                    round_gain[swapper] += 2

            st.session_state.last_round_gain = round_gain
            st.session_state.phase = "results"
            st.rerun()

elif st.session_state.phase == "results":
    orig = st.session_state.original_cards
    swapped = st.session_state.swapped_slots
    st.subheader(f"📂 {st.session_state.round_num}. kör Leleplezése")

    st.success(
        f"**📰 Az EREDETI hír ez volt:**\n\n"
        f"👉 **{orig['KI']}** *{orig['MIKOR']}* **{orig['HOL']}** **{orig['MIT']}**, *{orig['HOGYAN']}*!"
    )

    st.write("### 🔄 Kártyák sorsa:")
    for slot in SLOTS:
        if slot in swapped:
            st.write(f"- **[{slot}]** ❌ HAMIS – **{swapped[slot]}** cserélte ki erre: *„{st.session_state.board_cards[slot]}”* (Eredeti: *{orig[slot]}*)")
        else:
            st.write(f"- **[{slot}]** ✅ EREDETI – *„{orig[slot]}”*")

    st.warning(f"🎭 **A Műsorvezető ({st.session_state.host}) titkos motivációja ez volt:**\n\n**{st.session_state.host_motivation}**")
    host_bonus = st.checkbox(f"🎙️ Teljesítette {st.session_state.host} a titkos motivációját a társaság szerint? (+3 pont)")

    if st.button("💾 Pontok jóváírása és Tovább", type="primary", use_container_width=True):
        gain = st.session_state.last_round_gain.copy()
        if host_bonus:
            gain[st.session_state.host] += 3
        for p, pts in gain.items():
            st.session_state.scores[p] += pts
        st.session_state.last_round_gain = gain
        st.session_state.phase = "scoreboard"
        st.rerun()

elif st.session_state.phase == "scoreboard":
    st.subheader("🏆 Állás a kör után")
    for p, pts in sorted(st.session_state.scores.items(), key=lambda x: x[1], reverse=True):
        st.write(f"**{p}:** {pts} pont (ebben a körben: +{st.session_state.last_round_gain.get(p, 0)})")

    if st.session_state.round_num < st.session_state.max_rounds:
        if st.button("➡️ Következő kör indítása", type="primary", use_container_width=True):
            st.session_state.round_num += 1
            start_new_round()
            st.rerun()
    else:
        st.balloons()
        st.success("🏆 Vége a játéknak! Gratulálunk a győztesnek!")
        if st.button("🔄 Új játék indítása", use_container_width=True):
            st.session_state.phase = "setup"
            st.rerun()
