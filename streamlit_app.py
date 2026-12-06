import streamlit as st
import random

st.set_page_config(
    page_title="Guess the Number",
    page_icon="🎯"
)

st.title("🎯 Number Predictor Game")
st.set_page_config(page_title="NumberPredictorGame", page_icon="🧩", layout="centered")

st.write("Guess a number between **1 and 100**.")

# Generate random number once
if "real_number" not in st.session_state:
    st.session_state.real_number = random.randint(1, 100)

guess = st.number_input(
    "Enter your guess:",
    min_value=1,
    max_value=100,
    step=1
)

if st.button("Check"):
    if guess == st.session_state.real_number:
        st.success("Congrats! You've won the game 🎉")
        st.balloons()
    else:
        st.error("Sorry, You've lost the game 🥲")
        st.write(f"✅ The correct number was **{st.session_state.real_number}**.")

if st.button("Play Again"):
    st.session_state.real_number = random.randint(1, 100)
    st.rerun()
