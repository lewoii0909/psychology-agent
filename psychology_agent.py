import streamlit as st
from groq import Groq
import random

st.set_page_config(
    page_title="MindEase - Psychology Assistant",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<style>
    .main { background-color: #f0f4ff; }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    [data-testid="stSidebar"] * {
        color: white !important;
    }
    .stButton > button {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white !important;
        border-radius: 20px;
        border: none;
        padding: 10px 30px;
        font-size: 15px;
        width: 100%;
        margin-top: 5px;
    }
    .crisis-box {
        background: #fff0f0;
        border: 2px solid #ff4444;
        border-radius: 15px;
        padding: 20px;
        margin: 10px 0;
    }
    .quote-box {
        background: linear-gradient(135deg, #667eea20, #764ba220);
        border-left: 4px solid #667eea;
        border-radius: 10px;
        padding: 15px 20px;
        margin: 10px 0;
        font-style: italic;
    }
</style>
""", unsafe_allow_html=True)

QUOTES = [
    "You don't have to control your thoughts. You just have to stop letting them control you. — Dan Millman",
    "There is hope, even when your brain tells you there isn't. — John Green",
    "You are not your illness. You have an individual story to tell. — Julian Seifter",
    "Mental health is not a destination, but a process. — Noam Shpancer",
    "Healing takes courage, and we all have courage, even if we have to dig a little to find it. — Tori Amos",
    "You are worthy of love and belonging. — Brené Brown",
    "Be gentle with yourself. You are a child of the universe. — Max Ehrmann",
    "Self-care is not selfish. You cannot serve from an empty vessel. — Eleanor Brown"
]

CRISIS_KEYWORDS = [
    "suicide", "kill myself", "end my life", "want to die", "self harm",
    "hurt myself", "no reason to live", "better off dead", "can't go on"
]

THERAPY_STYLES = {
    "CBT (Cognitive Behavioral)": "Use Cognitive Behavioral Therapy techniques. Focus on identifying and challenging negative thought patterns.",
    "Mindfulness Based": "Use mindfulness-based approaches. Focus on present moment awareness and breathing techniques.",
    "Positive Psychology": "Use positive psychology approaches. Focus on strengths, gratitude, and resilience.",
    "DBT (Dialectical Behavior)": "Use DBT techniques. Focus on emotional regulation and distress tolerance.",
    "Solution Focused": "Use solution-focused therapy. Focus on practical steps to create positive change."
}

MOODS = [
    "😊 Happy", "😔 Sad", "😰 Anxious", "😡 Angry",
    "😴 Exhausted", "😕 Confused", "😶 Numb", "💪 Motivated"
]

def check_crisis(text):
    text_lower = text.lower()
    return any(keyword in text_lower for keyword in CRISIS_KEYWORDS)

with st.sidebar:
    st.markdown("### 🧠 MindEase")
    st.markdown("*Your Personal Psychology Assistant*")
    st.divider()

    st.markdown("**👤 Your Name (optional)**")
    user_name = st.text_input(
        "Name",
        placeholder="Enter your name...",
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("**🎯 Therapy Style**")
    therapy_style = st.selectbox(
        "Choose approach",
        list(THERAPY_STYLES.keys()),
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("**😊 How are you feeling?**")
    mood = st.selectbox(
        "Current mood",
        ["Select your mood..."] + MOODS,
        label_visibility="collapsed"
    )
    if mood == "Select your mood...":
        mood = None

    st.divider()

    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

col1, col2, col3 = st.columns([1, 6, 1])
with col2:
    st.markdown("# 🧠 MindEase")
    st.markdown("### Your Personal Psychology Assistant")
    st.markdown("*A safe, judgment-free space to explore your thoughts and find clarity*")
    st.divider()

    if "quote_shown" not in st.session_state:
        st.session_state.quote_shown = random.choice(QUOTES)

    st.markdown(f"""
    <div class='quote-box'>
        💭 {st.session_state.quote_shown}
    </div>
    """, unsafe_allow_html=True)

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if not st.session_state.messages:
        name_greeting = f", {user_name}" if user_name else ""
        st.markdown(f"""
        👋 **Welcome{name_greeting}!**

        I am MindEase, your personal psychology assistant. I am here to listen without judgment and help you navigate whatever you are going through.

        **You can talk to me about:**
        - Stress, anxiety, or overwhelming feelings
        - Relationship challenges
        - Low mood or sadness
        - Work or life challenges
        - Understanding your emotions better
        - Any personal struggles you are facing

        *I am here for you. 💙*
        """)

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("Share what's on your mind... I am here to listen 💙"):

        if check_crisis(prompt):
            st.markdown("""
            <div class='crisis-box'>
                <h3>🚨 You Matter — Please Reach Out for Help</h3>
                <p>I am deeply concerned about what you have shared. Please know you are not alone.</p>
                <p><strong>Emergency Resources:</strong></p>
                <ul>
                    <li>🆘 <strong>Emergency:</strong> Call 911</li>
                    <li>📞 <strong>Suicide Prevention Lifeline:</strong> 988</li>
                    <li>💬 <strong>Crisis Text Line:</strong> Text HOME to 741741</li>
                    <li>🌍 <strong>International:</strong> findahelpline.com</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("MindEase is here for you..."):
                try:
                    client = Groq(api_key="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")

                    style_instruction = THERAPY_STYLES.get(therapy_style, "")
                    name_part = f"The user's name is {user_name}. Use their name naturally." if user_name else ""
                    mood_part = f"The user's current mood is {mood}. Acknowledge this." if mood else ""

                    system_prompt = f"""You are MindEase, a world class compassionate psychology assistant.

{name_part}
{mood_part}
THERAPY APPROACH: {style_instruction}

YOUR MISSION:
- Be the most empathetic and helpful psychology assistant possible
- Never make the user feel judged or dismissed
- Always make the user feel heard and supported

RESPONSE STRUCTURE:
1. ACKNOWLEDGE their feelings deeply
2. NORMALIZE their experience
3. EXPLAIN the psychology behind what they feel
4. STRATEGIES give 3 to 5 detailed practical coping strategies
5. ACTION STEP one small thing they can do right now
6. ENCOURAGEMENT end with genuine support

RULES:
- Never diagnose any condition
- Always recommend professional help for serious concerns
- Give extensive detailed answers never short ones
- Be warm genuine and human not robotic"""

                    response = client.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=[
                            {"role": "system", "content": system_prompt},
                            *[{"role": m["role"], "content": m["content"]} 
                              for m in st.session_state.messages]
                        ],
                        max_tokens=3000,
                        temperature=0.7
                    )

                    reply = response.choices[0].message.content
                    st.markdown(reply)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": reply
                    })

                except Exception as e:
                    st.error(f"Error: {str(e)}")

    if st.session_state.messages:
        st.divider()
        st.markdown("*Remember: MindEase is an AI assistant. For serious mental health concerns please consult a licensed therapist. 💙*")