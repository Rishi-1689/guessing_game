import streamlit as st
import random

st.set_page_config(page_title="Guessing Game", page_icon="🎲")
st.title("🎲 Welcome to the Rishi's Guessing Game!")


if "secret_number" not in st.session_state:
    st.session_state.secret_number = random.randint(1, 9)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    


guess = st.number_input(
    "Take a guess:",
    min_value=1,
    max_value=9,
    key="guess_input",
)



if st.button("Submit Guess", key="guess_button") and not st.session_state.game_over:
    st.session_state.attempts += 1

    if guess == st.session_state.secret_number:
        st.success("🎉 Congratulations! You guessed the correct number!")
        st.session_state.game_over = True

    elif st.session_state.attempts >= 3:
        st.error(
            f"Game over! The correct number was {st.session_state.secret_number}"
        )
        st.session_state.game_over = True

    else:
        st.warning("Wrong guess. Try again!")
elif st.session_state.game_over:
    st.info("The game is over. Please refresh the page to play again.")

    

st.write(f"Attempts: {st.session_state.attempts}/3")







