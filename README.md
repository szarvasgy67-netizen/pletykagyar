🕵️ Konteógyár – Vak-csere & Kihallgatás

A Konteógyár egy pörgős, blöffölős és improvizációs társasjáték-alkalmazás Streamlitre, amely a klasszikus Telefonos játék (torzuló álhírek) és a rejtett szerepes Maffia / Secret Hitler típusú partijátékok elemeit ötvözi.

🎯 A játék lényege

Egy titkos, 5 elemből álló hír (KI – MIKOR – HOL – MIT – HOGYAN) fut be a szerkesztőségbe.
• A Műsorvezető látja az eredeti igazságot, és kap egy Titkos Motivációt (pl. „Védd meg az 1. játékost!”, „Szabotáld a HOL kártyát!”).
• A Pletykások (3–4 fő) vakon, a lefordított kártyákat nem látva cserélnek ki egy-egy elemet a saját kezükből.
• A lapok felfordítása után elindul az Élő Kihallgatás: a Műsorvezető a titkos célja szerint kérdez és kavar, a Pletykások pedig próbálják elhitetni a többiekkel, hogy az ő hamisított kártyájuk az eredeti hír része volt!

🕹️ Játékmenet (4–5 fő részére)

1. Műsorvezetői eligazítás (host_brief): Az aktuális kör Műsorvezetője titokban megtekinti az 5 lapos eredeti hírt és a saját titkos motivációját.
2. Vak-csere (blind_swap): A Pletykások egymás után kézbe veszik az eszközt. Mindenki kap 5 lapot (KI, MIKOR, HOL, MIT, HOGYAN), és vakon lecseréli az asztalon fekvő 5 lefordított lap közül az egyiket. Egy helyet csak egyvalaki cserélhet le!
3. Élő Híradó & Kihallgatás (interrogation): Felfordul az 5 lapból álló, eltorzított hír. A Műsorvezető keresztkérdésekkel bombázza a Pletykásokat, akik érvelnek, magyarázkodnak és blöffölnek.
4. Titkos Szavazás (vote_cards): Minden Pletykás titokban megtippeli, melyik kártyák maradtak meg az eredeti hírből.
5. Leleplezés és Pontozás (results): Kiderül az eredeti hír, ki melyik lapot hamisította, és mi volt a Műsorvezető titkos feladata.

🏆 Pontozási rendszer

• +1 pont (Pletykás): Minden egyes helyesen eltalált eredeti kártyáért.
• +2 pont (Blöff-bónusz): Ha az általad becsempészett hamis kártyát legalább 1 másik játékos eredetinek hitte.
• +3 pont (Műsorvezető): Ha a társaság szerint sikeresen teljesítetted a titkos motivációdat anélkül, hogy lebuktál volna.

🚀 Telepítés és futtatás


1. Előfeltételek

Győződj meg róla, hogy telepítve van a Python (3.8+), valamint a streamlit csomag:
bash
pip install streamlit
Körültekintően használja a kódot.

2. Fájlstruktúra

Helyezd a két fájlt ugyanabba a mappába:
Kód megjelenítése
Diagram SVG-jének letöltése

3. Indítás helyben

Futtasd az alábbi parancsot a projekt mappájában:
bash
streamlit run app.py
Körültekintően használja a kódot.

🗂️ A konteokartyak.csv felépítése

A játék alapértelmezetten 120 kártyát kezel pontosvesszővel (;) elválasztott UTF-8 CSV formátumban (tipus;szoveg;extra fejléccel):
• KI (20 lap): A hír főszereplői (pl. A közös képviselő, Egy álcázott földönkívüli).
• MIKOR (20 lap): Időpontok és körülmények (pl. teljes áramszünet alatt, pontosan teliholdkor).
• HOL (20 lap): Helyszínek (pl. a sötét pincében, a szerverszobában).
• MIT (20 lap): Abszurd cselekmények (pl. átprogramozta a kávéfőzőt, jelet küldött az anyahajónak).
• HOGYAN (20 lap): Módhatározók (pl. papucsban lopakodva, titkos morzejeleket villogtatva).
• MOTIVACIO (20 lap): Titkos Műsorvezetői feladatok és karakterirányok.

📜 Szerzői jog

© 2026 Szarvas Gyula. Minden jog fenntartva.
