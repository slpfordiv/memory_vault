import streamlit as st
import random

st.set_page_config(page_title="For Divija", page_icon="🌸", layout="centered")

reasons = [
    # Your 5 personal reasons
    "I love the way you smile even though you think it's not beautiful. Your smile makes me the happiest man in the world.",
    "Your bubbliness and joy even when the going gets tough make you my love. You are so strong and when we have kids I want them to be half the person you are.",
    "Your lips and eyes are so striking, they get me weak in the knees and even a little turned on sometimes👀🌶",
    "I love how much you strive to be the best, and even when you aren't confident, you give it your all.",
    "I love you because you make me happy, and when I see you being happy it makes my heart warm. Never stop being you my love, never stop being my beautiful, brilliant girl.",

    # Extra general reasons
    "The sound of your laugh is easily my favorite thing to hear.",
    "How safe and calm I feel whenever I'm talking to you.",
    "The way you believe in me even when I'm stressing out.",
    "How effortlessly you turn boring days into good memories.",
    "Your kindness—it really shows in how you treat people.",
    "How we can joke around like best friends and still be soft with each other.",
    "The way you listen and actually remember the small stuff I tell you.",
    "How proud I am of you and everything you're working toward.",
    "That no matter how busy life gets, you're always my first thought.",
    "Simply because you're you, and I wouldn't want anyone else."
]

css = (
    "<style>"
    ".stApp { background: linear-gradient(145deg, #F8C8DC 0%, #E8A8C0 38%, #6D4C41 85%, #4E342E 100%); color: #FFF5F8; }"
    "#MainMenu, footer, header { visibility: hidden; }"
    ".lily { position: fixed; pointer-events: none; z-index: 0; opacity: 0.28; user-select: none; }"
    ".l1 { top: -15px; left: -10px; font-size: 90px; transform: rotate(-18deg); }"
    ".l2 { top: 20px; right: 10px; font-size: 78px; transform: rotate(22deg); }"
    ".l3 { bottom: -10px; left: 15px; font-size: 105px; transform: rotate(15deg); }"
    ".l4 { bottom: 10px; right: -10px; font-size: 88px; transform: rotate(-25deg); }"
    ".hero-card { position: relative; z-index: 1; background: rgba(78, 52, 46, 0.58); backdrop-filter: blur(8px); "
    "border: 1px solid rgba(248, 200, 220, 0.45); border-radius: 24px; padding: 40px 28px; text-align: center; "
    "margin-top: 40px; box-shadow: 0 12px 32px rgba(45, 25, 20, 0.35); }"
    ".hero-title { font-family: Georgia, serif; font-size: 2.3rem; font-weight: 700; color: #FFE4EE; margin-bottom: 12px; }"
    ".hero-subtitle { font-family: Georgia, serif; font-size: 1.25rem; font-style: italic; color: #FDEEF4; line-height: 1.6; }"
    ".reason-box { position: relative; z-index: 1; background: rgba(255, 240, 245, 0.92); color: #4E342E; "
    "border-left: 6px solid #D87093; border-radius: 16px; padding: 26px 24px; margin-top: 24px; "
    "font-family: Georgia, serif; font-size: 1.22rem; line-height: 1.55; text-align: center; }"
    "div.stButton { text-align: center; margin-top: 24px; position: relative; z-index: 1; }"
    "div.stButton > button { background: linear-gradient(135deg, #F48FB1 0%, #C2185B 100%); color: white; "
    "border: 2px solid #FFE4EE; border-radius: 999px; padding: 14px 36px; font-size: 1.08rem; font-weight: 600; }"
    "</style>"
    "<div class='lily l1'>🌸</div><div class='lily l2'>🌺</div>"
    "<div class='lily l3'>🌸</div><div class='lily l4'>🌺</div>"
)

st.markdown(css, unsafe_allow_html=True)

hero = (
    "<div class='hero-card'>"
    "<div class='hero-title'>For Divija 🌸</div>"
    "<div class='hero-subtitle'>I love you forever, click below to find out some of the reasons</div>"
    "</div>"
)
st.markdown(hero, unsafe_allow_html=True)

if "current_reason" not in st.session_state:
    st.session_state.current_reason = None

if st.button("Show Me a Reason ✨"):
    available = [r for r in reasons if r != st.session_state.current_reason]
    st.session_state.current_reason = random.choice(available)

if st.session_state.current_reason:
    st.markdown(f"<div class='reason-box'>“{st.session_state.current_reason}”</div>", unsafe_allow_html=True)
