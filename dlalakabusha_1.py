import streamlit as st
import random

# ==================================================
# Page configuration (MUST be at the top)
# ==================================================
st.set_page_config(
    page_title="IsiZulu-Wordle",
    layout="centered"
)

# ==================================================
# Sidebar: Author information
# ==================================================
with st.sidebar:
    st.markdown("### 👥 Umlobi wohlelo")
    st.info(
        "**Lolu hlelo lusungulwe ngu:**\n\n"
        "🎓 **Mthuli Buthelezi**\n\n"
        "🎓 **Ubuchwepheshe boLuntu**\n\n"
        "**ubuchwephesheboluntu@gmail.com**"
    )

# ==================================================
# IsiZulu Word List (5-letter words only)
# ==================================================
WORDS = [
    "pheka","wothi","khuma","thela","thula","thena","phuma","thuma","phuza","khula",
    "xubha","phula","lokhu","zonke","ntula","bhema","chela","vutha","butha","qhuba",
    "khiza","shona","vunwa","khuza","isimo","umusa","yipha","yidla","nweba","bheka",
    "bhula","iqhwa","umoya","ubuso","elama","centa","bukwa","bopha","ilifu","elula",
    "ubaba","umama","usisi","klama","xosha","ulimi","isisu","inunu","ilisu","senga",
    "indlu","gwaza","nxese","bhaka","igazi","uzalo","isono","esula","yimba","nyela",
    "izulu","zalwa","hlela","shela","usebe","phuka","inoni","izolo","sonta","amasu",
    "amafu","itshe","ipapa","igula","iliso","ihaba","ikati","ukusa","umufi","ukona",
    "yenda","bhala","ibala","futha","funda","hlola","donsa","shuba","lotha","iholo",
    "isilo","ixoxo","hhema","ubisi","solwa","icici","yizwa","sitha","felwa","zwela",
    "cwila","ndiza","iqoqo","isiko"
]

# Keep only 5-letter words
WORDS = [w for w in WORDS if len(w) == 5]

# ==================================================
# Session state initialisation
# ==================================================
if "target_word" not in st.session_state:
    st.session_state.target_word = random.choice(WORDS)
    st.session_state.attempts = []
    st.session_state.game_over = False

# ==================================================
# Title
# ==================================================
st.markdown(
    "<h1 style='text-align:center;'>🎯 IsiZulu-Wordle</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;'>Zama ukuqagela igama lesiZulu elinamagama amahlanu.</p>",
    unsafe_allow_html=True
)

# ==================================================
# Input
# ==================================================
if not st.session_state.game_over:
    guess = st.text_input(
        "✍🏽 Faka igama elinezinhlamvu ezinhlanu:",
        max_chars=5
    ).lower()

    if st.button("📤 Hambisa Imiphumela"):
        if len(guess) != 5 or not guess.isalpha():
            st.error("❌ Faka igama lesiZulu elinezinhlamvu ezinhlanu.")
        elif guess not in WORDS:
            st.warning("⚠️ Leli gama alikho ohlwini lwamagama esiZulu.")
        else:
            st.session_state.attempts.append(guess)

            if guess == st.session_state.target_word:
                st.success("🎉 Siyakuhalalisela! Ulicabange kahle igama!")
                st.session_state.game_over = True
            elif len(st.session_state.attempts) == 6:
                st.error(
                    f"😢 Wehlulekile sahluleki. Igama elilungile bekuyileli elithi **{st.session_state.target_word.upper()}**."
                )
                st.session_state.game_over = True

# ==================================================
# Display attempts
# ==================================================
def colour_letter(letter, index, target, used):
    if letter == target[index]:
        return "🟩"
    elif letter in target and used[letter] > 0:
        used[letter] -= 1
        return "🟨"
    else:
        return "⬜"

for attempt in st.session_state.attempts:
    used_letters = {l: st.session_state.target_word.count(l) for l in set(st.session_state.target_word)}
    result = ""
    for i, l in enumerate(attempt):
        result += colour_letter(l, i, st.session_state.target_word, used_letters)
    st.markdown(f"`{attempt.upper()}`  {result}")

# ==================================================
# Restart button
# ==================================================
if st.session_state.game_over:
    if st.button("🔄 Qala Kabusha"):
        st.session_state.clear()
        st.experimental_rerun()

# ==================================================
# Footer (BOTTOM – as requested)
# ==================================================
st.markdown("---")

st.markdown(
    """
    <div style='text-align: center; color: #666;'>
        <p><strong>🔬 Uhlelo LwesiZulu Lokufunda ukubumba izinhlamvu zamagama esiZulu</strong></p>
        <p><em>Uhlelo Lwesizindalwazi Lokucwaninga kanye Nokufunda Ulimi LwesiZulu</em></p>
    </div>
    """,
    unsafe_allow_html=True
)
