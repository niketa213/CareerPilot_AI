import streamlit as st
from auth_db import login_user

st.set_page_config(page_title="CareerPilot AI", page_icon="🤖", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"]{
    font-family:'Poppins',sans-serif;
}

.stApp{
    background:linear-gradient(-45deg,#0b1220,#172554,#312e81,#111827);
    background-size:400% 400%;
    animation:bg 14s ease infinite;
    color:white;
}

@keyframes bg{
    0%{background-position:0% 50%;}
    50%{background-position:100% 50%;}
    100%{background-position:0% 50%;}
}

.block-container{
    padding-top:4rem !important;
    max-width:700px;
}

section[data-testid="stSidebar"]{
    background:linear-gradient(180deg,#050816,#08111F,#0F172A);
    border-right:1px solid rgba(255,255,255,.08);
}

.sidebar-box{
    background:rgba(255,255,255,.05);
    border:1px solid rgba(255,255,255,.08);
    border-radius:20px;
    padding:18px;
    margin-bottom:16px;
    box-shadow:0 10px 25px rgba(0,0,0,.20);
}

.brand{
    font-size:28px;
    font-weight:800;
    background:linear-gradient(90deg,#38BDF8,#8B5CF6,#22C55E);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
    margin-bottom:6px;
}

.brand-sub{
    color:#CBD5E1;
    font-size:13px;
    line-height:1.5;
}

.nav-title{
    font-size:14px;
    color:#94A3B8;
    margin-bottom:10px;
    text-transform:uppercase;
    letter-spacing:.8px;
}

.nav-link{
    display:block;
    padding:14px 16px;
    margin-bottom:10px;
    border-radius:14px;
    text-decoration:none;
    color:white;
    background:rgba(255,255,255,.04);
    border:1px solid rgba(255,255,255,.06);
    transition:.25s;
    font-weight:600;
}

.nav-link:hover{
    transform:translateX(4px);
    background:linear-gradient(90deg, rgba(37,99,235,.35), rgba(124,58,237,.35));
    border-color:rgba(96,165,250,.35);
    box-shadow:0 10px 25px rgba(37,99,235,.18);
}

.card{
    max-width:520px;
    margin:0 auto;
    padding:38px;
    border-radius:24px;
    background:rgba(255,255,255,.08);
    border:1px solid rgba(255,255,255,.15);
    backdrop-filter:blur(18px);
    box-shadow:0 20px 60px rgba(0,0,0,.45);
}

.logo{
    text-align:center;
    font-size:60px;
}

.title{
    text-align:center;
    font-size:36px;
    font-weight:800;
    background:linear-gradient(90deg,#38bdf8,#8b5cf6,#ec4899);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

.sub{
    text-align:center;
    color:#d1d5db;
    margin:10px 0 28px;
}

.stTextInput label{
    color:white !important;
    font-weight:600 !important;
}

.stTextInput input{
    background:#1e293b !important;
    color:white !important;
    border-radius:12px !important;
}

.stButton>button{
    width:100%;
    border:none;
    border-radius:12px;
    padding:.8rem;
    font-size:18px;
    font-weight:700;
    color:white;
    background:linear-gradient(90deg,#2563eb,#7c3aed);
}

.footer{
    text-align:center;
    color:#cbd5e1;
    margin-top:20px;
    font-size:14px;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("""
    <div class="sidebar-box">
        <div class="brand">CareerPilot AI</div>
        <div class="brand-sub">
            AI Resume Analyzer<br>
            ATS Score • Role Prediction<br>
            Career Guidance
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-box">', unsafe_allow_html=True)
    st.markdown('<div class="nav-title">Navigation</div>', unsafe_allow_html=True)
    st.page_link("main.py", label="🏠 Home")
    st.page_link("pages/login.py", label="🔐 Login")
    st.page_link("pages/register.py", label="📝 Create Account")
    st.page_link("pages/dashboard.py", label="📊 Dashboard")
    st.page_link("pages/upload.py", label="📄 Upload Resume")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-box">
        <div class="nav-title">Platform</div>
        <div style="color:#CBD5E1;font-size:14px;line-height:1.7;">
            • Resume Parsing<br>
            • ATS Analysis<br>
            • Role Prediction<br>
            • PDF Report
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<div class="logo">🤖</div>', unsafe_allow_html=True)
st.markdown('<div class="title">CareerPilot AI</div>', unsafe_allow_html=True)
st.markdown('<div class="sub">AI Powered Career Recommendation System</div>', unsafe_allow_html=True)

username = st.text_input("👤 Username", placeholder="Enter your username")
password = st.text_input("🔒 Password", type="password", placeholder="Enter your password")

msg = st.empty()

if st.button("🚀 Login"):
    if not username.strip() or not password.strip():
        msg.error("Please enter both username and password.")
    else:
        ok, user = login_user(username, password)
        if ok:
            st.session_state["username"] = user
            msg.success(f"Welcome {user}!")
            st.balloons()
            st.switch_page("pages/dashboard.py")
        else:
            msg.error("Invalid username or password.")

st.page_link("pages/register.py", label="📝 Create New Account")
st.markdown('<div class="footer">© 2026 CareerPilot AI • Built with Streamlit</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)