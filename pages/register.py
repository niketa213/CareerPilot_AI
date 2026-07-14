import streamlit as st
from auth_db import register_user, valid_email

st.set_page_config(page_title="Register | CareerPilot AI", page_icon="📝", layout="centered")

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
    max-width:700px;
    padding-top:4rem !important;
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

.card{
    max-width:440px;
    margin:auto;
    padding:50px;
    border-radius:24px;
    background:rgba(255,255,255,.08);
    backdrop-filter:blur(18px);
    border:1px solid rgba(255,255,255,.15);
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
    background:linear-gradient(90deg,#38bdf8,#8b5cf6,#22c55e);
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
    padding:.85rem;
    border:none;
    border-radius:12px;
    font-size:18px;
    font-weight:700;
    color:white;
    background:linear-gradient(90deg,#2563eb,#7c3aed);
}

.footer{
    text-align:center;
    margin-top:18px;
    color:#cbd5e1;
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
st.markdown('<div class="logo">📝</div>', unsafe_allow_html=True)
st.markdown('<div class="title">Create Account</div>', unsafe_allow_html=True)
st.markdown('<div class="sub">Join CareerPilot AI</div>', unsafe_allow_html=True)

u = st.text_input("👤 Username", placeholder="Choose a username")
e = st.text_input("📧 Email", placeholder="Enter your email")
p = st.text_input("🔒 Password", type="password", placeholder="Create a password")
c = st.text_input("🔐 Confirm Password", type="password", placeholder="Confirm password")

msg = st.empty()

if st.button("🚀 Register"):
    if not u.strip() or not e.strip() or not p or not c:
        msg.error("All fields are required.")
    elif not valid_email(e):
        msg.error("Please enter a valid email address.")
    elif p != c:
        msg.error("Passwords do not match.")
    else:
        ok, text = register_user(u, e, p)
        if ok:
            msg.success(text)
            st.balloons()
            st.switch_page("pages/login.py")
        else:
            msg.error(text)

st.page_link("pages/login.py", label="🔑 Already have an account? Login")
st.markdown('<div class="footer">© 2026 CareerPilot AI • Built with Streamlit</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)