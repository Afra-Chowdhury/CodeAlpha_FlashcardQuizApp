import streamlit as st
import pandas as pd
from datetime import datetime

# Load or initialize dataset
def load_data():
    try:
        return pd.read_csv("flashcards.csv")
    except FileNotFoundError:
        return pd.DataFrame(columns=["Question", "Answer", "Times_Shown", "Times_Correct", "Last_Reviewed"])

df = load_data()

if "index" not in st.session_state:
    st.session_state.index = 0
if "show_answer" not in st.session_state:
    st.session_state.show_answer = False

st.title("📚 Flashcard Quiz App (Data Science Style)")

# Display current card
if not df.empty:
    card = df.iloc[st.session_state.index]
    st.subheader(f"Q: {card['Question']}")

    if st.session_state.show_answer:
        st.write(f"**Answer:** {card['Answer']}")

    if st.button("Show Answer"):
        st.session_state.show_answer = not st.session_state.show_answer

    col1, col2 = st.columns(2)
    if col1.button("Previous"):
        st.session_state.index = (st.session_state.index - 1) % len(df)
        st.session_state.show_answer = False
    if col2.button("Next"):
        st.session_state.index = (st.session_state.index + 1) % len(df)
        st.session_state.show_answer = False
else:
    st.info("No flashcards yet. Add some below.")

# Add flashcard
st.subheader("➕ Add Flashcard")
new_q = st.text_input("Question")
new_a = st.text_input("Answer")

if st.button("Add"):
    if new_q.strip() and new_a.strip():
        new_row = {
            "Question": new_q,
            "Answer": new_a,
            "Times_Shown": 0,
            "Times_Correct": 0,
            "Last_Reviewed": datetime.now()
        }
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        df.to_csv("flashcards.csv", index=False)
        st.success("Flashcard Added!")
    else:
        st.warning("Please enter both question and answer.")

# Delete current card
if not df.empty and st.button("Delete Current Flashcard"):
    df = df.drop(st.session_state.index).reset_index(drop=True)
    df.to_csv("flashcards.csv", index=False)
    st.success("Flashcard Deleted!")
    st.session_state.index = 0

# Simple analytics
if not df.empty:
    st.subheader("📊 Flashcard Stats")
    st.write(f"Total Cards: {len(df)}")
