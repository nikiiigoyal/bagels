
import random
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Bagels | Logic Challenge",
    page_icon="🥯",
    layout="centered"
)

# Custom styling
st.markdown("""
<style>
    .block-container {
        max-width: 750px;
        padding-top: 2rem;
    }

    h1 {
        text-align: center;
        letter-spacing: 5px;
    }

    .subtitle {
        text-align: center;
        color: #94a3b8;
        margin-bottom: 25px;
    }

    div[data-testid="stMetric"] {
        background-color: #1e293b;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #334155;
    }

    .stButton > button,
    .stFormSubmitButton > button {
        width: 100%;
        border-radius: 10px;
        font-weight: 600;
    }

    /* Hide default Streamlit controls */
    [data-testid="stHeader"],
    [data-testid="stToolbar"],
    [data-testid="stDecoration"],
    .stAppDeployButton,
    #MainMenu,
    footer {
        display: none !important;
    }

    /* GitHub icon */
    .github-link {
        position: fixed;
        top: 20px;
        right: 25px;
        z-index: 999999;
        color: #94a3b8 !important;
        text-decoration: none;
        transition: all 0.2s ease;
    }

    .github-link:hover {
        color: #ffffff !important;
        transform: scale(1.12);
    }
</style>
""", unsafe_allow_html=True)


# GitHub icon
st.html("""
<a href="https://github.com/nikiiigoyal/bagels"
   target="_blank"
   rel="noopener noreferrer"
   class="github-link"
   title="View source code on GitHub">

    <img
        src="https://cdn.simpleicons.org/github/FFFFFF"
        width="28"
        height="28"
        alt="GitHub"
    />

</a>
""")


# Initialize game
def new_game():
    st.session_state.secret_num = "".join(
        random.sample("0123456789", 3)
    )
    st.session_state.attempt = 0
    st.session_state.history = []
    st.session_state.game_over = False
    st.session_state.won = False


if "secret_num" not in st.session_state:
    new_game()


# Game heading
st.title("🥯 BAGELS")

st.markdown(
    '<p class="subtitle">'
    '3 digits. 10 attempts. Can you crack the code?'
    '</p>',
    unsafe_allow_html=True
)


# Game instructions
with st.expander("📖 How to play", expanded=True):
    st.write(
        "Guess the secret number containing three "
        "different digits within 10 attempts."
    )

    st.markdown("""
    - 🟢 **Fermi:** Correct digit, correct position.
    - 🟡 **Pico:** Correct digit, wrong position.
    - 🔴 **Bagels:** No matching digits.
    - Each guess must contain three unique digits.
    """)


# Attempt tracker
col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Attempts used",
        f"{st.session_state.attempt}/10"
    )

with col2:
    st.metric(
        "Attempts remaining",
        10 - st.session_state.attempt
    )

st.progress(st.session_state.attempt / 10)


# User input
if not st.session_state.game_over:

    with st.form("guess_form", clear_on_submit=True):

        guess = st.text_input(
            "Enter your guess",
            max_chars=3,
            placeholder="e.g. 427"
        )

        submitted = st.form_submit_button(
            "Submit Guess",
            type="primary"
        )

    if submitted:

        # Input validation
        if (
            len(guess) != 3
            or len(set(guess)) != 3
            or not guess.isascii()
            or not guess.isdigit()
        ):
            st.warning(
                "Please enter exactly three different digits."
            )

        else:
            st.session_state.attempt += 1
            clues = []

            secret_num = st.session_state.secret_num

            # Original Bagels comparison logic
            for i in range(len(secret_num)):

                if guess[i] == secret_num[i]:
                    clues.append("Fermi")

                elif guess[i] in secret_num:
                    clues.append("Pico")

            # Winning condition
            if guess == secret_num:
                result = "Correct!"
                st.session_state.won = True
                st.session_state.game_over = True

            elif len(clues) == 0:
                result = "Bagels"

            else:
                result = " · ".join(clues)

            # Store guess history
            st.session_state.history.append({
                "Attempt": st.session_state.attempt,
                "Guess": guess,
                "Clues": result
            })

            # Losing condition
            if st.session_state.attempt == 10:
                st.session_state.game_over = True

            st.rerun()


# Display final result
if st.session_state.game_over:

    if st.session_state.won:
        st.success(
            f"🎉 You cracked the code in "
            f"{st.session_state.attempt} attempts!"
        )
        st.balloons()

    else:
        st.error(
            "Game over! The secret number was: "
            + st.session_state.secret_num
        )


# Guess history
st.subheader("🕹️ Guess History")

if st.session_state.history:

    for item in reversed(st.session_state.history):

        with st.container(border=True):

            c1, c2, c3 = st.columns([1, 1, 3])

            c1.write(f"#{item['Attempt']}")
            c2.markdown(f"**{item['Guess']}**")
            c3.write(item["Clues"])

else:
    st.info("Your guesses will appear here.")


# Restart game
st.divider()

if st.button("🔄 Start New Game"):
    new_game()
    st.rerun()
