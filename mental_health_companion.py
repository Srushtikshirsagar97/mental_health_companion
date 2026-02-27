import streamlit as st
from transformers import pipeline
import random
import datetime

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(page_title="Mental Health Companion", page_icon="💙")

st.title("💙 AI Mental Health Companion Chatbot")
st.write("A safe space to share your feelings.")

# ---------------------------
# LOAD EMOTION MODEL
# ---------------------------
@st.cache_resource
def load_emotion_model():
    return pipeline(
        "text-classification",
        model="j-hartmann/emotion-english-distilroberta-base",
        return_all_scores=False
    )

emotion_pipeline = load_emotion_model()

# ---------------------------
# RESPONSE DICTIONARY
# ---------------------------
emotion_responses = {
    "sadness": [
        "I'm really sorry you're feeling this way. Your emotions are valid.",
        "It sounds heavy. You don’t have to carry it alone.",
        "It's okay to feel sad sometimes. I'm here with you."
    ],
    "joy": [
        "That's beautiful to hear! Keep shining ✨",
        "I love that energy! Hold onto this feeling.",
        "You deserve this happiness."
    ],
    "anger": [
        "It sounds like something really frustrated you.",
        "Take a deep breath. Anger is natural, but let's slow it down.",
        "Your feelings matter. Let’s work through this calmly."
    ],
    "fear": [
        "That sounds scary. I’m here with you.",
        "Fear can feel overwhelming, but you're stronger than you think.",
        "Let’s take this one small step at a time."
    ],
    "surprise": [
        "That sounds unexpected!",
        "Life can surprise us sometimes.",
        "Tell me more about what happened."
    ],
    "disgust": [
        "That sounds really uncomfortable.",
        "It’s okay to feel disturbed by something.",
        "Would you like to talk more about it?"
    ]
}

relaxation_tips = [
    "Try deep breathing: inhale 4 seconds, hold 4 seconds, exhale 4 seconds.",
    "Take a 5-minute walk and focus on your surroundings.",
    "Listen to calming instrumental music.",
    "Write down 3 things you're grateful for today.",
    "Close your eyes and relax your shoulders slowly."
]

# Crisis keywords
crisis_keywords = [
    "suicide", "kill myself", "want to die",
    "end my life", "self harm", "harm myself"
]

# ---------------------------
# SESSION MEMORY
# ---------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---------------------------
# CHAT INPUT
# ---------------------------
user_input = st.text_area("How are you feeling today?")

if st.button("Send"):
    if user_input.strip() == "":
        st.warning("Please type something to continue.")
    else:
        timestamp = datetime.datetime.now().strftime("%H:%M")

        # Crisis detection
        if any(keyword in user_input.lower() for keyword in crisis_keywords):
            st.error("⚠️ It sounds like you're going through a crisis.")
            st.write("You are not alone. Please consider contacting a professional immediately.")
            st.write("📞 India Mental Health Helpline (KIRAN): 1800-599-0019")
            st.write("If you're in immediate danger, call local emergency services.")
        else:
            # Emotion detection
            result = emotion_pipeline(user_input)[0]
            detected_emotion = result['label']

            response = random.choice(
                emotion_responses.get(detected_emotion, 
                ["I'm here to listen. Tell me more."])
            )

            tip = random.choice(relaxation_tips)

            # Store chat history
            st.session_state.chat_history.append(
                (timestamp, user_input, detected_emotion, response)
            )

            # Display response
            st.subheader("Detected Emotion:")
            st.write(detected_emotion.capitalize())

            st.subheader("Chatbot Response:")
            st.write(response)

            if detected_emotion in ["sadness", "anger", "fear"]:
                st.subheader("Relaxation Suggestion:")
                st.write(tip)

# ---------------------------
# DISPLAY CHAT HISTORY
# ---------------------------
if st.session_state.chat_history:
    st.subheader("🕒 Chat History")
    for chat in st.session_state.chat_history[::-1]:
        st.write(f"**[{chat[0]}] You:** {chat[1]}")
        st.write(f"**Emotion:** {chat[2]}")
        st.write(f"**Bot:** {chat[3]}")
        st.write("---")