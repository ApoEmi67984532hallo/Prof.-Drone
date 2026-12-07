import streamlit as st
import random

st.set_page_config(page_title="Flucht vor Prof. Drone", page_icon="image_15a84292.jpeg")

def spiel_zuruecksetzen():
    st.session_state.schritt = "start"
    st.session_state.inventar = []
    st.session_state.zustand = []
    st.session_state.name = ""
    st.session_state.q1 = ""
    st.session_state.q21 = ""
    st.session_state.q23 = ""
    st.session_state.wei = ""
    st.session_state.q25 = ""
    st.session_state.wuerfel = None
    st.session_state.code_versuche = 0

if "schritt" not in st.session_state:
    spiel_zuruecksetzen()

with st.sidebar:
    if st.button("🔄 Spiel komplett neu starten"):
        spiel_zuruecksetzen()
        st.rerun()

st.title("🔦 Flucht vor Prof. Drone")

if st.session_state.inventar or st.session_state.zustand:
    col1, col2 = st.columns(2)
    with col1:
        if st.session_state.inventar:
            st.info("🎒 **Tasche:** " + ", ".join(st.session_state.inventar))
    with col2:
        if st.session_state.zustand:
            st.warning("❤️ **Zustand:** " + ", ".join(st.session_state.zustand))

st.divider()

# ==========================================
# TAG 1
# ==========================================

if st.session_state.schritt == "start":
    st.image("image_15a84292.jpeg", use_container_width=True)
    st.subheader("Bist du bereit?")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ Ja", use_container_width=True):
            st.session_state.schritt = "intro"
            st.rerun()
    with col2:
        if st.button("❌ Nein", use_container_width=True):
            st.session_state.schritt = "sicher"
            st.rerun()

elif st.session_state.schritt == "sicher":
    st.subheader("Bist du dir sicher?")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Doch, ich bin bereit!", use_container_width=True):
            st.session_state.schritt = "intro"
            st.rerun()
    with col2:
        if st.button("Ja, ich bin mir sicher!", use_container_width=True):
            st.session_state.schritt = "egal_start"
            st.rerun()

elif st.session_state.schritt == "egal_start":
    st.write("*Egal, lass uns starten!*")
    if st.button("Weiter ➡️"):
        st.session_state.schritt = "intro"
        st.rerun()

elif st.session_state.schritt == "intro":
    st.write("⏳ *loading...*")
    st.write(
        "Du wachst in einem fremden Raum auf, es ist dunkel. Als du dich umschaust, "
        "siehst du ein kleines, enges Fenster, wodurch nur ein einziger Lichtstrahl leuchtet. "
        "Vor dem Fenster ist ein enges Gitter. *'Da passt kein Mensch durch'*, denkst du dir. "
        "Nachdem du eine Weile nachdenkst, erschließt du dir, dass dies wahrscheinlich ein Keller ist. "
        "Nicht deiner."
    )
    st.write("Rechts neben dir findest du eine Tasche. In der Tasche findest du einen Brief:")
    st.info(
        "✉️ *'Willkommen in meinem Labor. Du und deine Freunde werdet mein nächstes Testobjekt sein. "
        "Ich habe bei allen meinen Versuchskaninchen jedoch eine Regel. Ihr habt 7 Tage zu entkommen. "
        "Lasst euch nicht erwischen, liebe Grüße, Prof. Drone.'*"
    )
    st.write("Du hebst die Tasche auf.")
    st.divider()
    st.write("**Du schaust dich um. Was möchtest du tun?**")

    if st.button("🪟 (A) Versuchen aus dem Fenster zu klettern", use_container_width=True):
        st.session_state.q1 = "A"
        st.session_state.zustand.append("Wunde")
        st.session_state.schritt = "wahl_a"
        st.rerun()

    if st.button("🔍 (B) Den Raum erkunden", use_container_width=True):
        st.session_state.q1 = "B"
        st.session_state.inventar.append("Taschenlampe")
        st.session_state.schritt = "wahl_b"
        st.rerun()

elif st.session_state.schritt == "wahl_a":
    st.write(
        "Du reißt an dem Gitter, jedoch ohne Erfolg. Es bewegt sich nichts. "
        "Als du probierst, stärker zu ziehen, rutscht du ab und verletzt dich."
    )
    st.error("🩸 **Du hast jetzt eine Wunde**")
    if st.button("Weiter ➡️"):
        st.session_state.schritt = "name_fragen"
        st.rerun()

elif st.session_state.schritt == "wahl_b":
    st.write(
        "Du schaust dich um und tastest an einer Wand entlang. Du stößt gegen einen Schrank, "
        "wodurch eine Box runterfällt. Als du die Box öffnest, findest du eine Taschenlampe. "
        "Du hebst sie auf und tust sie in deine Tasche."
    )
    st.success("🔦 **Du hast jetzt eine Taschenlampe**")
    if st.button("Weiter ➡️"):
        st.session_state.schritt = "name_fragen"
        st.rerun()

elif st.session_state.schritt == "name_fragen":
    st.write("Du überlegst, was dein Name ist...")
    eingabe = st.text_input("Was ist dein Name?")
    if st.button("Namen bestätigen"):
        if eingabe.strip() != "":
            st.session_state.name = eingabe.strip()
            st.session_state.schritt = "tag1_ende"
            st.rerun()
        else:
            st.warning("Bitte gib zuerst einen Namen ein!")

elif st.session_state.schritt == "tag1_ende":
    st.write(f"Genau! Mein Name war **{st.session_state.name}**.")
    st.write("Es wird langsam dunkel, also entscheidest du dich ins Bett zu gehen.")
    st.divider()
    st.subheader("🌙 ~ TAG 1 IST VORBEI ~")
    if st.button("☀️ Weiter zu Tag 2 ➡️", use_container_width=True):
        st.session_state.schritt = "tag2_start"
        st.rerun()

# ==========================================
# TAG 2
# ==========================================

elif st.session_state.schritt == "tag2_start":
    st.subheader("☀️ ~ TAG 2 BEGINNT ~")
    st.write(
        "Leichte Sonnenstrahlen leuchten durch das Gitter. Man kann den Staub regelrecht durch das kleine Zimmer schweben sehen. "
        "Du wachst auf. Deine Augen müssen sich nicht mal an das Licht gewöhnen, da es so dunkel ist. "
        "Du streckst dich und schaust dich ein letztes Mal um."
    )
    st.divider()

    if st.session_state.q1 == "A":
        st.write("Deine Wunde sieht schon besser aus und ist halbwegs verheilt.")
        st.write("**Was hast du heute vor?**")
        if st.button("🔍 (C) Das Zimmer erkunden", use_container_width=True):
            st.session_state.q21 = "C"
            if "Taschenlampe" not in st.session_state.inventar:
                st.session_state.inventar.append("Taschenlampe")
            st.session_state.schritt = "tag2_wunde_c"
            st.rerun()
        if st.button("🛏️ (D) Sich von seiner Verletzung erholen", use_container_width=True):
            st.session_state.q21 = "D"
            st.session_state.schritt = "tag2_wunde_d"
            st.rerun()

    elif st.session_state.q1 == "B":
        st.write("Du suchst den Raum mit der Taschenlampe genauer ab und findest eine Tür.")
        st.write("**Was möchtest du tun?**")
        if st.button("🚪 (A) Versuchen die Tür zu öffnen", use_container_width=True):
            st.session_state.schritt = "tag2_gesund_a"
            st.rerun()
        if st.button("🔎 (B) Die Tür untersuchen", use_container_width=True):
            st.session_state.schritt = "tag2_gesund_b"
            st.rerun()

elif st.session_state.schritt == "tag2_wunde_c":
    st.write(
        "Du schaust dich um und tastest an einer Wand entlang. Du stößt gegen einen Schrank, "
        "wodurch eine Box runterfällt. Als du die Box öffnest, findest du eine Taschenlampe. Du hebst sie auf."
    )
    st.success("🔦 **Du hast jetzt eine Taschenlampe**")
    st.write("Du suchst den Raum mit der Taschenlampe genauer ab und findest eine Tür. Als du die Tür untersuchst, findest du ein kleines Schloss.")
    st.write("Du untersuchst weiterhin das Zimmer, mit der Hoffnung einen Schlüssel zu finden, jedoch ohne Erfolg. Die Zeit vergeht schneller als du denkst, bevor es schon wieder Abend ist.")
    if st.button("Weiter ➡️"):
        st.session_state.schritt = "tag2_ende"
        st.rerun()

elif st.session_state.schritt == "tag2_wunde_d":
    st.write("Du hast dich entschieden, heute doch noch lieber im Bett zu bleiben und dich auszuruhen. Du legst dich sofort wieder hin.")
    if st.button("Weiter ➡️"):
        st.session_state.schritt = "tag2_ende"
        st.rerun()

elif st.session_state.schritt == "tag2_gesund_a":
    st.write("Du reißt mit voller Kraft an der Tür, jedoch ohne Erfolg.")
    st.write("Als du die Tür danach untersuchst, findest du ein kleines Schloss.")
    st.write("Du untersuchst das Zimmer, mit der Hoffnung einen Schlüssel zu finden, jedoch ohne Erfolg. Die Zeit vergeht schneller als du denkst, bevor es schon wieder Abend ist.")
    if st.button("Weiter ➡️"):
        st.session_state.schritt = "tag2_ende"
        st.rerun()

elif st.session_state.schritt == "tag2_gesund_b":
    st.write("Als du die Tür untersuchst, findest du ein kleines Schloss.")
    st.write("Du untersuchst weiterhin das Zimmer, mit der Hoffnung einen Schlüssel zu finden, jedoch ohne Erfolg. Die Zeit vergeht schneller als du denkst, bevor es schon wieder Abend ist.")
    if st.button("Weiter ➡️"):
        st.session_state.schritt = "tag2_ende"
        st.rerun()

elif st.session_state.schritt == "tag2_ende":
    st.divider()
    st.subheader("🌙 ~ TAG 2 IST VORBEI ~")
    if st.button("☀️ Weiter zu Tag 3 ➡️", use_container_width=True):
        st.session_state.schritt = "tag3_start"
        st.rerun()
