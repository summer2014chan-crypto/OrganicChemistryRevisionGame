import streamlit as st
import random

# Store the quiz questions inside a list
questions = [
    {
        "question": "What functional group is characterized by a -OH group bonded to a carbon atom?",
        "options": ["Alcohol", "Ketone", "Aldehyde", "Carboxylic Acid"],
        "correct": "Alcohol",
        "explanation": "Alcohols contain the hydroxyl (-OH) functional group."
    },
    {
        "question": "Which hydrocarbon type contains at least one carbon-carbon double bond?",
        "options": ["Alkane", "Alkene", "Alkyne", "Arene"],
        "correct": "Alkene",
        "explanation": "Alkenes contain C=C double bonds."
    },
    {
        "question": "What is the correct IUPAC name for a straight-chain alkane with three carbon atoms?",
        "options": ["Methane", "Ethane", "Propane", "Butane"],
        "correct": "Propane",
        "explanation": "Propane has 3 carbons (Methane = 1, Ethane = 2)."
    }
]

# Initialize game progress when the webpage refreshes
if "current_q" not in st.session_state:
    st.session_state.current_q = 0
    st.session_state.score = 0
    st.session_state.game_over = False

st.title("🧪 Organic Chemistry Revision Game")
st.write("Test your knowledge and practice your functional groups!")

# Display the game screen or game over screen
if not st.session_state.game_over:
    q_index = st.session_state.current_q
    q = questions[q_index]
    
    st.subheader(f"Question {q_index + 1} of {len(questions)}")
    st.write(q["question"])
    
    # Create the multiple choice interface
    user_choice = st.radio("Choose your answer:", q["options"], key=f"q_{q_index}")
    
    # Submit button
    if st.button("Submit Answer"):
        if user_choice == q["correct"]:
            st.success("🎉 CORRECT!")
            st.session_state.score += 1
        else:
            st.error(f"❌ INCORRECT. The correct answer was {q['correct']}.")
            
        st.info(f"Explanation: {q['explanation']}")
        
        # Move to next question or end game
        if q_index + 1 < len(questions):
            st.session_state.current_q += 1
            st.button("Next Question")
        else:
            st.session_state.game_over = True
            st.button("See Results")

else:
    # Final Score screen
    st.header("🏁 Game Over!")
    st.write(f"Your final score is **{st.session_state.score}** out of {len(questions)}.")
    
    # Restart button
    if st.button("Play Again"):
        st.session_state.current_q = 0
        st.session_state.score = 0
        st.session_state.game_over = False
        st.rerun()
