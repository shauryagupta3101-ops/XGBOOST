# import streamlit as st
# import pickle
# import numpy as np
# import pandas as pd
# import time
# import math
# from pathlib import Path

# # ══════════════════════════════════════════════════════════════
# #  PAGE CONFIG
# # ══════════════════════════════════════════════════════════════
# st.set_page_config(
#     page_title="AttritionAI · HR Intelligence",
#     page_icon="🔮",
#     layout="wide",
#     initial_sidebar_state="collapsed",
# )

# # ══════════════════════════════════════════════════════════════
# #  FULL CSS — 3-D cards, neon glow, particle hero, animations
# # ══════════════════════════════════════════════════════════════
# st.markdown(r"""
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Inter:wght@300;400;500;600;700&display=swap');

# /* ─── RESET & BASE ─── */
# *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
# html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

# /* ─── BACKGROUND ─── */
# .stApp {
#     background: #050510;
#     background-image:
#         radial-gradient(ellipse 80% 50% at 20% 10%, rgba(99,102,241,.18) 0%, transparent 60%),
#         radial-gradient(ellipse 60% 40% at 80% 90%, rgba(168,85,247,.15) 0%, transparent 60%),
#         radial-gradient(ellipse 40% 30% at 50% 50%, rgba(6,182,212,.08) 0%, transparent 70%);
#     min-height: 100vh;
# }

# /* ─── KEYFRAMES ─── */
# @keyframes float      { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-14px)} }
# @keyframes floatSlow  { 0%,100%{transform:translateY(0) rotate(0deg)} 50%{transform:translateY(-8px) rotate(3deg)} }
# @keyframes pulseGlow  { 0%,100%{opacity:.7} 50%{opacity:1} }
# @keyframes slideUp    { from{opacity:0;transform:translateY(40px)} to{opacity:1;transform:translateY(0)} }
# @keyframes slideRight { from{opacity:0;transform:translateX(-30px)} to{opacity:1;transform:translateX(0)} }
# @keyframes neonPulse  {
#     0%,100%{ box-shadow: 0 0 10px rgba(99,102,241,.4), 0 0 40px rgba(99,102,241,.15), inset 0 0 20px rgba(99,102,241,.05); }
#     50%    { box-shadow: 0 0 25px rgba(168,85,247,.7), 0 0 80px rgba(168,85,247,.25), inset 0 0 30px rgba(168,85,247,.08); }
# }
# @keyframes scanline {
#     0%  { background-position: 0 -100%; }
#     100%{ background-position: 0  200%; }
# }
# @keyframes borderRotate {
#     0%   { border-image-source: linear-gradient(0deg,   #6366f1,#a855f7,#06b6d4); }
#     25%  { border-image-source: linear-gradient(90deg,  #6366f1,#a855f7,#06b6d4); }
#     50%  { border-image-source: linear-gradient(180deg, #6366f1,#a855f7,#06b6d4); }
#     75%  { border-image-source: linear-gradient(270deg, #6366f1,#a855f7,#06b6d4); }
#     100% { border-image-source: linear-gradient(360deg, #6366f1,#a855f7,#06b6d4); }
# }
# @keyframes shimmerBtn {
#     0%  { background-position: 200% center; }
#     100%{ background-position:-200% center; }
# }
# @keyframes orbit {
#     from{ transform:rotate(0deg) translateX(90px) rotate(0deg); }
#     to  { transform:rotate(360deg) translateX(90px) rotate(-360deg); }
# }
# @keyframes countUp { from{opacity:0;transform:scale(.6)} to{opacity:1;transform:scale(1)} }
# @keyframes fadeIn  { from{opacity:0} to{opacity:1} }

# /* ─── HERO ─── */
# .hero-wrapper {
#     position: relative;
#     background: linear-gradient(135deg,rgba(99,102,241,.12),rgba(168,85,247,.10),rgba(6,182,212,.08));
#     border: 1px solid rgba(99,102,241,.35);
#     border-radius: 28px;
#     padding: 3rem 2rem 2.5rem;
#     text-align: center;
#     margin-bottom: 2.2rem;
#     backdrop-filter: blur(24px);
#     overflow: hidden;
#     animation: neonPulse 4s ease-in-out infinite;
# }
# .hero-wrapper::before {
#     content:'';
#     position:absolute; inset:0;
#     background: repeating-linear-gradient(
#         transparent 0px, transparent 2px,
#         rgba(99,102,241,.03) 2px, rgba(99,102,241,.03) 4px
#     );
#     pointer-events:none;
#     animation: scanline 8s linear infinite;
# }
# .hero-logo {
#     font-size:3.6rem;
#     animation: float 3s ease-in-out infinite;
#     display:block; margin-bottom:.4rem;
# }
# .hero-title {
#     font-family:'Orbitron',sans-serif;
#     font-size:2.6rem; font-weight:900;
#     background: linear-gradient(90deg,#818cf8,#c084fc,#22d3ee,#818cf8);
#     background-size:300%;
#     -webkit-background-clip:text; -webkit-text-fill-color:transparent;
#     background-clip:text;
#     animation: shimmerBtn 4s linear infinite;
#     letter-spacing:2px;
# }
# .hero-sub {
#     color:rgba(255,255,255,.6);
#     font-size:1rem; margin-top:.5rem; letter-spacing:.5px;
# }
# .hero-badge {
#     display:inline-block;
#     background:rgba(99,102,241,.2);
#     border:1px solid rgba(99,102,241,.5);
#     border-radius:999px;
#     padding:.25rem .8rem;
#     font-size:.78rem; color:#818cf8;
#     margin-top:.8rem; letter-spacing:.8px;
# }

# /* ─── GLASS CARD (3-D) ─── */
# .g-card {
#     background: rgba(255,255,255,.04);
#     border: 1px solid rgba(255,255,255,.1);
#     border-radius: 22px;
#     padding: 1.6rem 1.8rem;
#     backdrop-filter: blur(20px);
#     margin-bottom: 1.4rem;
#     transition: transform .3s cubic-bezier(.34,1.56,.64,1), box-shadow .3s;
#     transform: perspective(900px) rotateX(0deg) rotateY(0deg);
#     box-shadow: 0 8px 32px rgba(0,0,0,.5), inset 0 1px 0 rgba(255,255,255,.08);
#     position: relative; overflow: hidden;
#     animation: slideUp .7s ease both;
# }
# .g-card::after {
#     content:'';
#     position:absolute; top:0; left:0; right:0; height:1px;
#     background: linear-gradient(90deg,transparent,rgba(99,102,241,.6),transparent);
# }
# .g-card:hover {
#     transform: perspective(900px) rotateX(3deg) rotateY(-1.5deg) translateY(-6px);
#     box-shadow: 0 24px 64px rgba(99,102,241,.25), 0 8px 32px rgba(0,0,0,.5),
#                 inset 0 1px 0 rgba(255,255,255,.12);
# }

# /* ─── SECTION HEADING ─── */
# .s-head {
#     font-family:'Orbitron',sans-serif;
#     font-size:.85rem; font-weight:700; letter-spacing:1.5px;
#     background:linear-gradient(90deg,#818cf8,#c084fc);
#     -webkit-background-clip:text; -webkit-text-fill-color:transparent;
#     background-clip:text;
#     margin-bottom:1.1rem;
#     padding-bottom:.5rem;
#     border-bottom:1px solid rgba(99,102,241,.2);
# }

# /* ─── WIDGET SKIN ─── */
# .stSlider > div > div > div > div { background:linear-gradient(90deg,#6366f1,#a855f7) !important; }
# .stSelectbox [data-baseweb="select"] > div,
# .stNumberInput input {
#     background:rgba(99,102,241,.08) !important;
#     border:1px solid rgba(99,102,241,.3) !important;
#     border-radius:10px !important;
#     color:white !important;
# }
# label, p, .stMarkdown p { color:rgba(255,255,255,.8) !important; }
# .stSelectbox [data-baseweb="select"] svg { color:rgba(255,255,255,.5) !important; }

# /* ─── PREDICT BUTTON ─── */
# div.stButton > button {
#     width:100% !important;
#     background: linear-gradient(90deg,#6366f1,#a855f7,#06b6d4,#6366f1);
#     background-size:300% auto;
#     animation: shimmerBtn 3s linear infinite;
#     color:#fff !important;
#     border:none !important;
#     border-radius:16px !important;
#     padding:1.1rem 2rem !important;
#     font-family:'Orbitron',sans-serif !important;
#     font-size:1rem !important; font-weight:700 !important;
#     letter-spacing:2px !important;
#     box-shadow:0 8px 40px rgba(99,102,241,.5);
#     transition:transform .2s, box-shadow .2s;
#     cursor:pointer;
# }
# div.stButton > button:hover {
#     transform:translateY(-4px) scale(1.02);
#     box-shadow:0 16px 60px rgba(99,102,241,.7);
# }

# /* ─── RESULT CARDS ─── */
# @keyframes greenGlow { 0%,100%{box-shadow:0 0 30px rgba(16,185,129,.3)} 50%{box-shadow:0 0 70px rgba(16,185,129,.6)} }
# @keyframes redGlow   { 0%,100%{box-shadow:0 0 30px rgba(239,68,68,.3)}  50%{box-shadow:0 0 70px rgba(239,68,68,.6)}  }

# .res-safe {
#     background:linear-gradient(135deg,rgba(16,185,129,.12),rgba(5,150,105,.06));
#     border:1.5px solid rgba(16,185,129,.45);
#     border-radius:22px; padding:2.2rem; text-align:center;
#     animation: slideUp .5s ease, greenGlow 3s infinite;
# }
# .res-risk {
#     background:linear-gradient(135deg,rgba(239,68,68,.12),rgba(185,28,28,.06));
#     border:1.5px solid rgba(239,68,68,.45);
#     border-radius:22px; padding:2.2rem; text-align:center;
#     animation: slideUp .5s ease, redGlow 3s infinite;
# }
# .res-icon  { font-size:4.5rem; animation:floatSlow 2.5s ease-in-out infinite; display:block; }
# .res-title { font-family:'Orbitron',sans-serif; font-size:1.5rem; font-weight:900;
#              color:#fff; margin:.6rem 0 .4rem; letter-spacing:1px; }
# .res-desc  { color:rgba(255,255,255,.6); font-size:.9rem; }

# /* ─── PROBABILITY RING ─── */
# .ring-wrap { display:flex; justify-content:center; margin:1.2rem 0; }
# .ring-svg circle { transition:stroke-dashoffset 1.2s cubic-bezier(.4,0,.2,1); }

# /* ─── PROGRESS BAR ─── */
# .pb-wrap { background:rgba(255,255,255,.07); border-radius:999px; height:10px;
#            margin:.6rem 0; overflow:hidden; }
# .pb-fill  { height:100%; border-radius:999px;
#             background:linear-gradient(90deg,#10b981,#f59e0b,#ef4444);
#             transition:width 1.2s cubic-bezier(.4,0,.2,1); }

# /* ─── FEATURE IMPORTANCE BARS ─── */
# .fi-item { display:flex; align-items:center; gap:.7rem;
#            padding:.45rem 0; border-bottom:1px solid rgba(255,255,255,.05); }
# .fi-name { color:rgba(255,255,255,.75); font-size:.8rem; width:175px; flex-shrink:0; }
# .fi-bg   { flex:1; background:rgba(255,255,255,.07); border-radius:999px; height:7px; overflow:hidden; }
# .fi-fg   { height:100%; border-radius:999px;
#            background:linear-gradient(90deg,#6366f1,#c084fc,#22d3ee);
#            transition:width 1s ease; }
# .fi-pct  { color:#818cf8; font-size:.78rem; width:42px; text-align:right; flex-shrink:0; }

# /* ─── TIP ITEMS ─── */
# .tip { background:rgba(99,102,241,.07);
#        border-left:3px solid #818cf8;
#        padding:.65rem 1rem; border-radius:0 10px 10px 0;
#        margin:.4rem 0; color:rgba(255,255,255,.78); font-size:.86rem;
#        animation:slideRight .4s ease both; }

# /* ─── METRIC CARDS ─── */
# .met-card {
#     background:rgba(255,255,255,.04);
#     border:1px solid rgba(99,102,241,.25);
#     border-radius:16px; padding:1.1rem 1rem;
#     text-align:center;
#     box-shadow:0 4px 24px rgba(0,0,0,.4);
#     animation:slideUp .6s ease both;
# }
# .met-val   { font-family:'Orbitron',sans-serif; font-size:1.6rem;
#              font-weight:900; color:#818cf8; animation:countUp .6s ease both; }
# .met-label { color:rgba(255,255,255,.5); font-size:.75rem; margin-top:.3rem; letter-spacing:.5px; }

# /* ─── STEP INDICATOR ─── */
# .steps-wrap { display:flex; justify-content:center; gap:1rem; margin-bottom:2rem; }
# .step-item  { display:flex; align-items:center; gap:.4rem; }
# .step-dot   { width:28px; height:28px; border-radius:50%; display:flex;
#               align-items:center; justify-content:center;
#               font-size:.75rem; font-weight:700; font-family:'Orbitron',sans-serif; }
# .step-dot.active  { background:linear-gradient(135deg,#6366f1,#a855f7); color:#fff;
#                     box-shadow:0 0 18px rgba(99,102,241,.6); }
# .step-dot.done    { background:rgba(16,185,129,.3); color:#10b981;
#                     border:1px solid rgba(16,185,129,.5); }
# .step-dot.pending { background:rgba(255,255,255,.06); color:rgba(255,255,255,.3);
#                     border:1px solid rgba(255,255,255,.1); }
# .step-label { font-size:.72rem; color:rgba(255,255,255,.5); letter-spacing:.5px; }
# .step-line  { width:40px; height:1px; background:rgba(255,255,255,.1); }

# /* ─── DIVIDER ─── */
# .neon-divider {
#     height:1px;
#     background:linear-gradient(90deg,transparent,rgba(99,102,241,.5),rgba(168,85,247,.5),transparent);
#     margin:1.8rem 0; border:none;
# }

# /* ─── HIDE STREAMLIT CHROME ─── */
# #MainMenu, footer, header { visibility:hidden; }
# .block-container { padding-top:1.5rem !important; }
# </style>
# """, unsafe_allow_html=True)


# # ══════════════════════════════════════════════════════════════
# #  LOAD MODEL
# # ══════════════════════════════════════════════════════════════
# model_path = Path(__file__).parent / "xgboostmodel.pkl"
# with open(model_path, "rb") as f:
#     return pickle.load(f)

# FEATURES = [
#     "Age","Gender","Years at Company","Job Role","Monthly Income",
#     "Work-Life Balance","Job Satisfaction","Performance Rating",
#     "Number of Promotions","Overtime","Distance from Home",
#     "Education Level","Marital Status","Number of Dependents",
#     "Job Level","Company Size","Company Tenure","Remote Work",
#     "Leadership Opportunities","Innovation Opportunities",
#     "Company Reputation","Employee Recognition",
# ]

# # ══════════════════════════════════════════════════════════════
# #  HERO BANNER
# # ══════════════════════════════════════════════════════════════
# st.markdown("""
# <div class="hero-wrapper">
#   <span class="hero-logo">🔮</span>
#   <div class="hero-title">ATTRITION AI</div>
#   <div class="hero-sub">Next-Generation Employee Retention Intelligence Platform</div>
#   <div class="hero-badge">⚡ POWERED BY XGBOOST · 22 SIGNAL FEATURES · REAL-TIME PREDICTION</div>
# </div>
# """, unsafe_allow_html=True)

# # Step indicators
# st.markdown("""
# <div class="steps-wrap">
#   <div class="step-item">
#     <div class="step-dot active">1</div>
#     <div class="step-label">PROFILE</div>
#   </div>
#   <div class="step-line"></div>
#   <div class="step-item">
#     <div class="step-dot active">2</div>
#     <div class="step-label">WORK</div>
#   </div>
#   <div class="step-line"></div>
#   <div class="step-item">
#     <div class="step-dot active">3</div>
#     <div class="step-label">CULTURE</div>
#   </div>
#   <div class="step-line"></div>
#   <div class="step-item">
#     <div class="step-dot pending">4</div>
#     <div class="step-label">RESULTS</div>
#   </div>
# </div>
# """, unsafe_allow_html=True)

# # ══════════════════════════════════════════════════════════════
# #  INPUT PANELS
# # ══════════════════════════════════════════════════════════════
# col1, col2, col3 = st.columns(3, gap="medium")

# # ── PANEL 1 : Personal ──────────────────────────────────────
# with col1:
#     st.markdown('<div class="g-card">', unsafe_allow_html=True)
#     st.markdown('<div class="s-head">👤  PERSONAL PROFILE</div>', unsafe_allow_html=True)

#     age = st.slider("Age", 18, 65, 30,
#         help="Employee's current age in years")

#     gender = st.selectbox("Gender", ["Male","Female"])

#     marital_status = st.selectbox("Marital Status",
#         ["Single","Married","Divorced"])

#     num_dependents = st.slider("Number of Dependents", 0, 6, 1)

#     education_level = st.selectbox("Education Level", [
#         "High School","Associate Degree",
#         "Bachelor's Degree","Master's Degree","PhD",
#     ])

#     distance_from_home = st.slider("Distance from Home (km)", 1, 100, 15,
#         help="Distance between home and office")

#     st.markdown('</div>', unsafe_allow_html=True)

# # ── PANEL 2 : Work ──────────────────────────────────────────
# with col2:
#     st.markdown('<div class="g-card">', unsafe_allow_html=True)
#     st.markdown('<div class="s-head">💼  WORK PROFILE</div>', unsafe_allow_html=True)

#     job_role = st.selectbox("Job Role", [
#         "Software Engineer","Data Scientist","Manager","Analyst",
#         "HR","Sales Representative","Director","Technician","Consultant",
#     ])

#     job_level = st.selectbox("Job Level",
#         ["Entry","Mid","Senior","Lead","Executive"])

#     monthly_income = st.number_input(
#         "Monthly Income (₹ / $)", 1000, 200000, 50000, step=1000)

#     years_at_company = st.slider("Years at Company", 0, 40, 4)

#     company_tenure   = st.slider("Total Career Tenure (yrs)", 0, 40, 6)

#     number_of_promotions = st.slider("Number of Promotions", 0, 10, 1)

#     overtime = st.selectbox("Works Overtime?", ["No","Yes"])

#     company_size = st.selectbox("Company Size",
#         ["Small","Medium","Large"])

#     st.markdown('</div>', unsafe_allow_html=True)

# # ── PANEL 3 : Culture & Satisfaction ─────────────────────────
# with col3:
#     st.markdown('<div class="g-card">', unsafe_allow_html=True)
#     st.markdown('<div class="s-head">🌟  SATISFACTION & CULTURE</div>', unsafe_allow_html=True)

#     wlb_map  = {1:"😩 Poor",2:"😐 Fair",3:"😊 Good",4:"🤩 Excellent"}
#     sat_map  = {1:"😔 Low",2:"😐 Medium",3:"😊 High",4:"🥳 Very High"}
#     perf_map = {1:"📉 Poor",2:"📊 Below Avg",3:"✅ Meets",4:"🚀 Exceeds"}
#     rep_map  = {1:"💔 Very Poor",2:"👎 Poor",3:"😐 Average",4:"👍 Good",5:"🏆 Excellent"}

#     work_life_balance = st.select_slider(
#         "Work-Life Balance", options=[1,2,3,4], value=3,
#         format_func=lambda x: wlb_map[x])

#     job_satisfaction = st.select_slider(
#         "Job Satisfaction", options=[1,2,3,4], value=3,
#         format_func=lambda x: sat_map[x])

#     performance_rating = st.select_slider(
#         "Performance Rating", options=[1,2,3,4], value=3,
#         format_func=lambda x: perf_map[x])

#     company_reputation = st.select_slider(
#         "Company Reputation", options=[1,2,3,4,5], value=3,
#         format_func=lambda x: rep_map[x])

#     remote_work          = st.selectbox("Remote Work Allowed?",   ["No","Yes"])
#     leadership_opp       = st.selectbox("Leadership Opportunities?", ["No","Yes"])
#     innovation_opp       = st.selectbox("Innovation Opportunities?", ["No","Yes"])
#     employee_recognition = st.selectbox("Employee Recognition?",  ["No","Yes"])

#     st.markdown('</div>', unsafe_allow_html=True)

# # ══════════════════════════════════════════════════════════════
# #  ENCODE
# # ══════════════════════════════════════════════════════════════
# def encode():
#     role_map    = {"Software Engineer":0,"Data Scientist":1,"Manager":2,
#                    "Analyst":3,"HR":4,"Sales Representative":5,
#                    "Director":6,"Technician":7,"Consultant":8}
#     edu_map     = {"High School":0,"Associate Degree":1,
#                    "Bachelor's Degree":2,"Master's Degree":3,"PhD":4}
#     mar_map     = {"Single":0,"Married":1,"Divorced":2}
#     level_map   = {"Entry":1,"Mid":2,"Senior":3,"Lead":4,"Executive":5}
#     size_map    = {"Small":1,"Medium":2,"Large":3}
#     yn          = lambda v: 1 if v == "Yes" else 0

#     return pd.DataFrame([[
#         age, yn(gender if gender=="Male" else "No"),
#         years_at_company, role_map[job_role], monthly_income,
#         work_life_balance, job_satisfaction, performance_rating,
#         number_of_promotions, yn(overtime), distance_from_home,
#         edu_map[education_level], mar_map[marital_status],
#         num_dependents, level_map[job_level], size_map[company_size],
#         company_tenure, yn(remote_work), yn(leadership_opp),
#         yn(innovation_opp), company_reputation, yn(employee_recognition),
#     ]], columns=FEATURES)

# # ══════════════════════════════════════════════════════════════
# #  PREDICT BUTTON
# # ══════════════════════════════════════════════════════════════
# st.markdown('<hr class="neon-divider">', unsafe_allow_html=True)
# _, btn_col, _ = st.columns([1, 2, 1])
# with btn_col:
#     clicked = st.button("🔮  ANALYSE EMPLOYEE · PREDICT RISK", use_container_width=True)

# # ══════════════════════════════════════════════════════════════
# #  RESULTS
# # ══════════════════════════════════════════════════════════════
# if clicked:
#     with st.spinner("🧠  Running XGBoost inference..."):
#         time.sleep(1.1)

#     X       = encode()
#     proba   = model.predict_proba(X)[0]
#     pred    = int(model.predict(X)[0])
#     risk    = proba[1] * 100
#     stay    = proba[0] * 100

#     st.markdown('<hr class="neon-divider">', unsafe_allow_html=True)
#     st.markdown("""
#     <div style='text-align:center;margin-bottom:1.2rem;'>
#       <span style='font-family:Orbitron,sans-serif;font-size:1rem;
#                    color:#818cf8;letter-spacing:2px;'>── PREDICTION RESULTS ──</span>
#     </div>
#     """, unsafe_allow_html=True)

#     r_col, f_col = st.columns([1, 1], gap="large")

#     # ── Verdict card ─────────────────────────────────────────
#     with r_col:
#         if pred == 1:
#             st.markdown(f"""
#             <div class="res-risk">
#               <span class="res-icon">⚠️</span>
#               <div class="res-title">HIGH ATTRITION RISK</div>
#               <div class="res-desc">This employee is likely to leave</div>
#               <div class="pb-wrap" style="margin-top:1.2rem">
#                 <div class="pb-fill" style="width:{risk:.1f}%"></div>
#               </div>
#               <div style="color:rgba(255,255,255,.6);font-size:.85rem;margin-top:.4rem">
#                 Risk Score &nbsp;
#                 <span style="color:#f87171;font-family:Orbitron,sans-serif;
#                              font-size:2rem;font-weight:900">{risk:.1f}%</span>
#               </div>
#             </div>
#             """, unsafe_allow_html=True)
#         else:
#             st.markdown(f"""
#             <div class="res-safe">
#               <span class="res-icon">✅</span>
#               <div class="res-title">LOW ATTRITION RISK</div>
#               <div class="res-desc">This employee is likely to stay</div>
#               <div class="pb-wrap" style="margin-top:1.2rem">
#                 <div class="pb-fill" style="width:{risk:.1f}%"></div>
#               </div>
#               <div style="color:rgba(255,255,255,.6);font-size:.85rem;margin-top:.4rem">
#                 Risk Score &nbsp;
#                 <span style="color:#34d399;font-family:Orbitron,sans-serif;
#                              font-size:2rem;font-weight:900">{risk:.1f}%</span>
#               </div>
#             </div>
#             """, unsafe_allow_html=True)

#         # Probability split
#         st.markdown("<br>", unsafe_allow_html=True)
#         st.markdown('<div class="g-card">', unsafe_allow_html=True)
#         st.markdown('<div class="s-head">📡  PROBABILITY SPLIT</div>', unsafe_allow_html=True)
#         st.markdown(f"""
#         <div style='display:flex;justify-content:space-around;align-items:center;padding:.5rem 0'>
#           <div style='text-align:center'>
#             <div style='font-family:Orbitron,sans-serif;font-size:2rem;
#                         font-weight:900;color:#34d399'>{stay:.1f}%</div>
#             <div style='color:rgba(255,255,255,.5);font-size:.8rem;margin-top:.3rem'>STAYS</div>
#           </div>
#           <div style='width:1px;height:60px;background:rgba(255,255,255,.12)'></div>
#           <div style='text-align:center'>
#             <div style='font-family:Orbitron,sans-serif;font-size:2rem;
#                         font-weight:900;color:#f87171'>{risk:.1f}%</div>
#             <div style='color:rgba(255,255,255,.5);font-size:.8rem;margin-top:.3rem'>LEAVES</div>
#           </div>
#         </div>
#         """, unsafe_allow_html=True)
#         st.markdown('</div>', unsafe_allow_html=True)

#     # ── Feature Importance ────────────────────────────────────
#     with f_col:
#         st.markdown('<div class="g-card" style="height:100%">', unsafe_allow_html=True)
#         st.markdown('<div class="s-head">📊  TOP SIGNAL FEATURES</div>', unsafe_allow_html=True)

#         imp = model.feature_importances_
#         fi  = pd.DataFrame({"Feature":FEATURES,"Imp":imp})
#         fi  = fi.sort_values("Imp", ascending=False).head(12)
#         mx  = fi["Imp"].max()

#         for _, row in fi.iterrows():
#             w = int(row["Imp"]/mx*100)
#             st.markdown(f"""
#             <div class="fi-item">
#               <div class="fi-name">{row['Feature']}</div>
#               <div class="fi-bg"><div class="fi-fg" style="width:{w}%"></div></div>
#               <div class="fi-pct">{row['Imp']:.3f}</div>
#             </div>
#             """, unsafe_allow_html=True)
#         st.markdown('</div>', unsafe_allow_html=True)

#     # ── Metric Strip ──────────────────────────────────────────
#     st.markdown("<br>", unsafe_allow_html=True)
#     m1,m2,m3,m4,m5 = st.columns(5)
#     metrics = [
#         ("RISK SCORE",    f"{risk:.1f}%"),
#         ("RETENTION PROB",f"{stay:.1f}%"),
#         ("MONTHLY INCOME",f"₹{monthly_income:,}"),
#         ("COMPANY YEARS", f"{years_at_company} yrs"),
#         ("PROMOTIONS",    str(number_of_promotions)),
#     ]
#     for col, (label, val) in zip([m1,m2,m3,m4,m5], metrics):
#         with col:
#             st.markdown(f"""
#             <div class="met-card">
#               <div class="met-val">{val}</div>
#               <div class="met-label">{label}</div>
#             </div>
#             """, unsafe_allow_html=True)

#     # ── Recommendations ───────────────────────────────────────
#     st.markdown("<br>", unsafe_allow_html=True)
#     st.markdown('<div class="g-card">', unsafe_allow_html=True)
#     st.markdown('<div class="s-head">💡  AI RETENTION RECOMMENDATIONS</div>', unsafe_allow_html=True)

#     HIGH_TIPS = [
#         "🚀  Offer a structured career ladder — define next promotion timeline clearly.",
#         "💰  Benchmark compensation against market rates; consider a salary review.",
#         "🏠  Introduce hybrid / remote flexibility to reduce commute burden.",
#         "🏆  Launch a recognition programme — spot awards, peer kudos, public praise.",
#         "⚖️   Audit overtime culture; rebalance workloads or add headcount.",
#         "🎯  Involve this employee in high-visibility innovation or leadership projects.",
#         "🤝  Schedule a confidential 1-on-1 stay-interview with their manager.",
#     ]
#     LOW_TIPS = [
#         "✅  Maintain growth momentum — schedule a development roadmap conversation.",
#         "📈  Identify mentorship or leadership-expansion opportunities.",
#         "🔄  Run quarterly pulse surveys to detect early sentiment shifts.",
#         "🎖️   Continue recognition; celebrate milestones to reinforce belonging.",
#     ]

#     tips = HIGH_TIPS if pred == 1 else LOW_TIPS
#     for i, tip in enumerate(tips):
#         st.markdown(
#             f'<div class="tip" style="animation-delay:{i*0.07}s">{tip}</div>',
#             unsafe_allow_html=True,
#         )
#     st.markdown('</div>', unsafe_allow_html=True)

#     # ── Risk level callout ────────────────────────────────────
#     level = ("🟢 LOW","#10b981") if risk < 35 else \
#             ("🟡 MEDIUM","#f59e0b") if risk < 65 else \
#             ("🔴 HIGH","#ef4444")
#     st.markdown(f"""
#     <div style='background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);
#                 border-radius:14px;padding:1rem 1.4rem;margin-top:1rem;
#                 display:flex;align-items:center;gap:1rem;'>
#       <span style='font-family:Orbitron,sans-serif;color:{level[1]};
#                    font-size:1.1rem;font-weight:700'>{level[0]} RISK LEVEL</span>
#       <span style='color:rgba(255,255,255,.5);font-size:.85rem'>
#         Model confidence: <strong style='color:#818cf8'>{max(risk,stay):.1f}%</strong>
#       </span>
#     </div>
#     """, unsafe_allow_html=True)

# # ── Footer ──────────────────────────────────────────────────
# st.markdown("""
# <div style='text-align:center;color:rgba(255,255,255,.25);
#             margin-top:3.5rem;font-size:.78rem;letter-spacing:.5px;'>
#   ATTRITION AI &nbsp;·&nbsp; XGBoost Engine &nbsp;·&nbsp;
#   22 Feature Signals &nbsp;·&nbsp; Built with Streamlit
# </div>
# """, unsafe_allow_html=True)

import streamlit as st
import pickle
import numpy as np
import pandas as pd
import time
import math
from pathlib import Path

# ══════════════════════════════════════════════════════════════
#  PAGE CONFIG
# ══════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="AttritionAI · HR Intelligence",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ══════════════════════════════════════════════════════════════
#  FULL CSS — 3-D cards, neon glow, particle hero, animations
# ══════════════════════════════════════════════════════════════
st.markdown(r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Inter:wght@300;400;500;600;700&display=swap');

/* ─── RESET & BASE ─── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* ─── BACKGROUND ─── */
.stApp {
    background: #050510;
    background-image:
        radial-gradient(ellipse 80% 50% at 20% 10%, rgba(99,102,241,.18) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 90%, rgba(168,85,247,.15) 0%, transparent 60%),
        radial-gradient(ellipse 40% 30% at 50% 50%, rgba(6,182,212,.08) 0%, transparent 70%);
    min-height: 100vh;
}

/* ─── KEYFRAMES ─── */
@keyframes float      { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-14px)} }
@keyframes floatSlow  { 0%,100%{transform:translateY(0) rotate(0deg)} 50%{transform:translateY(-8px) rotate(3deg)} }
@keyframes pulseGlow  { 0%,100%{opacity:.7} 50%{opacity:1} }
@keyframes slideUp    { from{opacity:0;transform:translateY(40px)} to{opacity:1;transform:translateY(0)} }
@keyframes slideRight { from{opacity:0;transform:translateX(-30px)} to{opacity:1;transform:translateX(0)} }
@keyframes neonPulse  {
    0%,100%{ box-shadow: 0 0 10px rgba(99,102,241,.4), 0 0 40px rgba(99,102,241,.15), inset 0 0 20px rgba(99,102,241,.05); }
    50%    { box-shadow: 0 0 25px rgba(168,85,247,.7), 0 0 80px rgba(168,85,247,.25), inset 0 0 30px rgba(168,85,247,.08); }
}
@keyframes scanline {
    0%  { background-position: 0 -100%; }
    100%{ background-position: 0  200%; }
}
@keyframes borderRotate {
    0%   { border-image-source: linear-gradient(0deg,   #6366f1,#a855f7,#06b6d4); }
    25%  { border-image-source: linear-gradient(90deg,  #6366f1,#a855f7,#06b6d4); }
    50%  { border-image-source: linear-gradient(180deg, #6366f1,#a855f7,#06b6d4); }
    75%  { border-image-source: linear-gradient(270deg, #6366f1,#a855f7,#06b6d4); }
    100% { border-image-source: linear-gradient(360deg, #6366f1,#a855f7,#06b6d4); }
}
@keyframes shimmerBtn {
    0%  { background-position: 200% center; }
    100%{ background-position:-200% center; }
}
@keyframes orbit {
    from{ transform:rotate(0deg) translateX(90px) rotate(0deg); }
    to  { transform:rotate(360deg) translateX(90px) rotate(-360deg); }
}
@keyframes countUp { from{opacity:0;transform:scale(.6)} to{opacity:1;transform:scale(1)} }
@keyframes fadeIn  { from{opacity:0} to{opacity:1} }

/* ─── HERO ─── */
.hero-wrapper {
    position: relative;
    background: linear-gradient(135deg,rgba(99,102,241,.12),rgba(168,85,247,.10),rgba(6,182,212,.08));
    border: 1px solid rgba(99,102,241,.35);
    border-radius: 28px;
    padding: 3rem 2rem 2.5rem;
    text-align: center;
    margin-bottom: 2.2rem;
    backdrop-filter: blur(24px);
    overflow: hidden;
    animation: neonPulse 4s ease-in-out infinite;
}
.hero-wrapper::before {
    content:'';
    position:absolute; inset:0;
    background: repeating-linear-gradient(
        transparent 0px, transparent 2px,
        rgba(99,102,241,.03) 2px, rgba(99,102,241,.03) 4px
    );
    pointer-events:none;
    animation: scanline 8s linear infinite;
}
.hero-logo {
    font-size:3.6rem;
    animation: float 3s ease-in-out infinite;
    display:block; margin-bottom:.4rem;
}
.hero-title {
    font-family:'Orbitron',sans-serif;
    font-size:2.6rem; font-weight:900;
    background: linear-gradient(90deg,#818cf8,#c084fc,#22d3ee,#818cf8);
    background-size:300%;
    -webkit-background-clip:text; -webkit-text-fill-color:transparent;
    background-clip:text;
    animation: shimmerBtn 4s linear infinite;
    letter-spacing:2px;
}
.hero-sub {
    color:rgba(255,255,255,.6);
    font-size:1rem; margin-top:.5rem; letter-spacing:.5px;
}
.hero-badge {
    display:inline-block;
    background:rgba(99,102,241,.2);
    border:1px solid rgba(99,102,241,.5);
    border-radius:999px;
    padding:.25rem .8rem;
    font-size:.78rem; color:#818cf8;
    margin-top:.8rem; letter-spacing:.8px;
}

/* ─── GLASS CARD (3-D) ─── */
.g-card {
    background: rgba(255,255,255,.04);
    border: 1px solid rgba(255,255,255,.1);
    border-radius: 22px;
    padding: 1.6rem 1.8rem;
    backdrop-filter: blur(20px);
    margin-bottom: 1.4rem;
    transition: transform .3s cubic-bezier(.34,1.56,.64,1), box-shadow .3s;
    transform: perspective(900px) rotateX(0deg) rotateY(0deg);
    box-shadow: 0 8px 32px rgba(0,0,0,.5), inset 0 1px 0 rgba(255,255,255,.08);
    position: relative; overflow: hidden;
    animation: slideUp .7s ease both;
}
.g-card::after {
    content:'';
    position:absolute; top:0; left:0; right:0; height:1px;
    background: linear-gradient(90deg,transparent,rgba(99,102,241,.6),transparent);
}
.g-card:hover {
    transform: perspective(900px) rotateX(3deg) rotateY(-1.5deg) translateY(-6px);
    box-shadow: 0 24px 64px rgba(99,102,241,.25), 0 8px 32px rgba(0,0,0,.5),
                inset 0 1px 0 rgba(255,255,255,.12);
}

/* ─── SECTION HEADING ─── */
.s-head {
    font-family:'Orbitron',sans-serif;
    font-size:.85rem; font-weight:700; letter-spacing:1.5px;
    background:linear-gradient(90deg,#818cf8,#c084fc);
    -webkit-background-clip:text; -webkit-text-fill-color:transparent;
    background-clip:text;
    margin-bottom:1.1rem;
    padding-bottom:.5rem;
    border-bottom:1px solid rgba(99,102,241,.2);
}

/* ─── WIDGET SKIN ─── */
.stSlider > div > div > div > div { background:linear-gradient(90deg,#6366f1,#a855f7) !important; }
.stSelectbox [data-baseweb="select"] > div,
.stNumberInput input {
    background:rgba(99,102,241,.08) !important;
    border:1px solid rgba(99,102,241,.3) !important;
    border-radius:10px !important;
    color:white !important;
}
label, p, .stMarkdown p { color:rgba(255,255,255,.8) !important; }
.stSelectbox [data-baseweb="select"] svg { color:rgba(255,255,255,.5) !important; }

/* ─── PREDICT BUTTON ─── */
div.stButton > button {
    width:100% !important;
    background: linear-gradient(90deg,#6366f1,#a855f7,#06b6d4,#6366f1);
    background-size:300% auto;
    animation: shimmerBtn 3s linear infinite;
    color:#fff !important;
    border:none !important;
    border-radius:16px !important;
    padding:1.1rem 2rem !important;
    font-family:'Orbitron',sans-serif !important;
    font-size:1rem !important; font-weight:700 !important;
    letter-spacing:2px !important;
    box-shadow:0 8px 40px rgba(99,102,241,.5);
    transition:transform .2s, box-shadow .2s;
    cursor:pointer;
}
div.stButton > button:hover {
    transform:translateY(-4px) scale(1.02);
    box-shadow:0 16px 60px rgba(99,102,241,.7);
}

/* ─── RESULT CARDS ─── */
@keyframes greenGlow { 0%,100%{box-shadow:0 0 30px rgba(16,185,129,.3)} 50%{box-shadow:0 0 70px rgba(16,185,129,.6)} }
@keyframes redGlow   { 0%,100%{box-shadow:0 0 30px rgba(239,68,68,.3)}  50%{box-shadow:0 0 70px rgba(239,68,68,.6)}  }

.res-safe {
    background:linear-gradient(135deg,rgba(16,185,129,.12),rgba(5,150,105,.06));
    border:1.5px solid rgba(16,185,129,.45);
    border-radius:22px; padding:2.2rem; text-align:center;
    animation: slideUp .5s ease, greenGlow 3s infinite;
}
.res-risk {
    background:linear-gradient(135deg,rgba(239,68,68,.12),rgba(185,28,28,.06));
    border:1.5px solid rgba(239,68,68,.45);
    border-radius:22px; padding:2.2rem; text-align:center;
    animation: slideUp .5s ease, redGlow 3s infinite;
}
.res-icon  { font-size:4.5rem; animation:floatSlow 2.5s ease-in-out infinite; display:block; }
.res-title { font-family:'Orbitron',sans-serif; font-size:1.5rem; font-weight:900;
             color:#fff; margin:.6rem 0 .4rem; letter-spacing:1px; }
.res-desc  { color:rgba(255,255,255,.6); font-size:.9rem; }

/* ─── PROBABILITY RING ─── */
.ring-wrap { display:flex; justify-content:center; margin:1.2rem 0; }
.ring-svg circle { transition:stroke-dashoffset 1.2s cubic-bezier(.4,0,.2,1); }

/* ─── PROGRESS BAR ─── */
.pb-wrap { background:rgba(255,255,255,.07); border-radius:999px; height:10px;
           margin:.6rem 0; overflow:hidden; }
.pb-fill  { height:100%; border-radius:999px;
            background:linear-gradient(90deg,#10b981,#f59e0b,#ef4444);
            transition:width 1.2s cubic-bezier(.4,0,.2,1); }

/* ─── FEATURE IMPORTANCE BARS ─── */
.fi-item { display:flex; align-items:center; gap:.7rem;
           padding:.45rem 0; border-bottom:1px solid rgba(255,255,255,.05); }
.fi-name { color:rgba(255,255,255,.75); font-size:.8rem; width:175px; flex-shrink:0; }
.fi-bg   { flex:1; background:rgba(255,255,255,.07); border-radius:999px; height:7px; overflow:hidden; }
.fi-fg   { height:100%; border-radius:999px;
           background:linear-gradient(90deg,#6366f1,#c084fc,#22d3ee);
           transition:width 1s ease; }
.fi-pct  { color:#818cf8; font-size:.78rem; width:42px; text-align:right; flex-shrink:0; }

/* ─── TIP ITEMS ─── */
.tip { background:rgba(99,102,241,.07);
       border-left:3px solid #818cf8;
       padding:.65rem 1rem; border-radius:0 10px 10px 0;
       margin:.4rem 0; color:rgba(255,255,255,.78); font-size:.86rem;
       animation:slideRight .4s ease both; }

/* ─── METRIC CARDS ─── */
.met-card {
    background:rgba(255,255,255,.04);
    border:1px solid rgba(99,102,241,.25);
    border-radius:16px; padding:1.1rem 1rem;
    text-align:center;
    box-shadow:0 4px 24px rgba(0,0,0,.4);
    animation:slideUp .6s ease both;
}
.met-val   { font-family:'Orbitron',sans-serif; font-size:1.6rem;
             font-weight:900; color:#818cf8; animation:countUp .6s ease both; }
.met-label { color:rgba(255,255,255,.5); font-size:.75rem; margin-top:.3rem; letter-spacing:.5px; }

/* ─── STEP INDICATOR ─── */
.steps-wrap { display:flex; justify-content:center; gap:1rem; margin-bottom:2rem; }
.step-item  { display:flex; align-items:center; gap:.4rem; }
.step-dot   { width:28px; height:28px; border-radius:50%; display:flex;
              align-items:center; justify-content:center;
              font-size:.75rem; font-weight:700; font-family:'Orbitron',sans-serif; }
.step-dot.active  { background:linear-gradient(135deg,#6366f1,#a855f7); color:#fff;
                    box-shadow:0 0 18px rgba(99,102,241,.6); }
.step-dot.done    { background:rgba(16,185,129,.3); color:#10b981;
                    border:1px solid rgba(16,185,129,.5); }
.step-dot.pending { background:rgba(255,255,255,.06); color:rgba(255,255,255,.3);
                    border:1px solid rgba(255,255,255,.1); }
.step-label { font-size:.72rem; color:rgba(255,255,255,.5); letter-spacing:.5px; }
.step-line  { width:40px; height:1px; background:rgba(255,255,255,.1); }

/* ─── DIVIDER ─── */
.neon-divider {
    height:1px;
    background:linear-gradient(90deg,transparent,rgba(99,102,241,.5),rgba(168,85,247,.5),transparent);
    margin:1.8rem 0; border:none;
}

/* ─── HIDE STREAMLIT CHROME ─── */
#MainMenu, footer, header { visibility:hidden; }
.block-container { padding-top:1.5rem !important; }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
#  LOAD MODEL
# ══════════════════════════════════════════════════════════════
@st.cache_resource
def load_model():
    model_path = Path(__file__).parent / "xgboostmodel.pkl"
    with open(model_path, "rb") as f:
        return pickle.load(f)

model = load_model()

FEATURES = [
    "Age","Gender","Years at Company","Job Role","Monthly Income",
    "Work-Life Balance","Job Satisfaction","Performance Rating",
    "Number of Promotions","Overtime","Distance from Home",
    "Education Level","Marital Status","Number of Dependents",
    "Job Level","Company Size","Company Tenure","Remote Work",
    "Leadership Opportunities","Innovation Opportunities",
    "Company Reputation","Employee Recognition",
]

# ══════════════════════════════════════════════════════════════
#  HERO BANNER
# ══════════════════════════════════════════════════════════════
st.markdown("""
<div class="hero-wrapper">
  <span class="hero-logo">🔮</span>
  <div class="hero-title">ATTRITION AI</div>
  <div class="hero-sub">Next-Generation Employee Retention Intelligence Platform</div>
  <div class="hero-badge">⚡ POWERED BY XGBOOST · 22 SIGNAL FEATURES · REAL-TIME PREDICTION</div>
</div>
""", unsafe_allow_html=True)

# Step indicators
st.markdown("""
<div class="steps-wrap">
  <div class="step-item">
    <div class="step-dot active">1</div>
    <div class="step-label">PROFILE</div>
  </div>
  <div class="step-line"></div>
  <div class="step-item">
    <div class="step-dot active">2</div>
    <div class="step-label">WORK</div>
  </div>
  <div class="step-line"></div>
  <div class="step-item">
    <div class="step-dot active">3</div>
    <div class="step-label">CULTURE</div>
  </div>
  <div class="step-line"></div>
  <div class="step-item">
    <div class="step-dot pending">4</div>
    <div class="step-label">RESULTS</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
#  INPUT PANELS
# ══════════════════════════════════════════════════════════════
col1, col2, col3 = st.columns(3, gap="medium")

# ── PANEL 1 : Personal ──────────────────────────────────────
with col1:
    st.markdown('<div class="g-card">', unsafe_allow_html=True)
    st.markdown('<div class="s-head">👤  PERSONAL PROFILE</div>', unsafe_allow_html=True)

    age = st.slider("Age", 18, 65, 30,
        help="Employee's current age in years")

    gender = st.selectbox("Gender", ["Male","Female"])

    marital_status = st.selectbox("Marital Status",
        ["Single","Married","Divorced"])

    num_dependents = st.slider("Number of Dependents", 0, 6, 1)

    education_level = st.selectbox("Education Level", [
        "High School","Associate Degree",
        "Bachelor's Degree","Master's Degree","PhD",
    ])

    distance_from_home = st.slider("Distance from Home (km)", 1, 100, 15,
        help="Distance between home and office")

    st.markdown('</div>', unsafe_allow_html=True)

# ── PANEL 2 : Work ──────────────────────────────────────────
with col2:
    st.markdown('<div class="g-card">', unsafe_allow_html=True)
    st.markdown('<div class="s-head">💼  WORK PROFILE</div>', unsafe_allow_html=True)

    job_role = st.selectbox("Job Role", [
        "Software Engineer","Data Scientist","Manager","Analyst",
        "HR","Sales Representative","Director","Technician","Consultant",
    ])

    job_level = st.selectbox("Job Level",
        ["Entry","Mid","Senior","Lead","Executive"])

    monthly_income = st.number_input(
        "Monthly Income (₹ / $)", 1000, 200000, 50000, step=1000)

    years_at_company = st.slider("Years at Company", 0, 40, 4)

    company_tenure   = st.slider("Total Career Tenure (yrs)", 0, 40, 6)

    number_of_promotions = st.slider("Number of Promotions", 0, 10, 1)

    overtime = st.selectbox("Works Overtime?", ["No","Yes"])

    company_size = st.selectbox("Company Size",
        ["Small","Medium","Large"])

    st.markdown('</div>', unsafe_allow_html=True)

# ── PANEL 3 : Culture & Satisfaction ─────────────────────────
with col3:
    st.markdown('<div class="g-card">', unsafe_allow_html=True)
    st.markdown('<div class="s-head">🌟  SATISFACTION & CULTURE</div>', unsafe_allow_html=True)

    wlb_map  = {1:"😩 Poor",2:"😐 Fair",3:"😊 Good",4:"🤩 Excellent"}
    sat_map  = {1:"😔 Low",2:"😐 Medium",3:"😊 High",4:"🥳 Very High"}
    perf_map = {1:"📉 Poor",2:"📊 Below Avg",3:"✅ Meets",4:"🚀 Exceeds"}
    rep_map  = {1:"💔 Very Poor",2:"👎 Poor",3:"😐 Average",4:"👍 Good",5:"🏆 Excellent"}

    work_life_balance = st.select_slider(
        "Work-Life Balance", options=[1,2,3,4], value=3,
        format_func=lambda x: wlb_map[x])

    job_satisfaction = st.select_slider(
        "Job Satisfaction", options=[1,2,3,4], value=3,
        format_func=lambda x: sat_map[x])

    performance_rating = st.select_slider(
        "Performance Rating", options=[1,2,3,4], value=3,
        format_func=lambda x: perf_map[x])

    company_reputation = st.select_slider(
        "Company Reputation", options=[1,2,3,4,5], value=3,
        format_func=lambda x: rep_map[x])

    remote_work          = st.selectbox("Remote Work Allowed?",   ["No","Yes"])
    leadership_opp       = st.selectbox("Leadership Opportunities?", ["No","Yes"])
    innovation_opp       = st.selectbox("Innovation Opportunities?", ["No","Yes"])
    employee_recognition = st.selectbox("Employee Recognition?",  ["No","Yes"])

    st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
#  ENCODE
# ══════════════════════════════════════════════════════════════
def encode():
    role_map    = {"Software Engineer":0,"Data Scientist":1,"Manager":2,
                   "Analyst":3,"HR":4,"Sales Representative":5,
                   "Director":6,"Technician":7,"Consultant":8}
    edu_map     = {"High School":0,"Associate Degree":1,
                   "Bachelor's Degree":2,"Master's Degree":3,"PhD":4}
    mar_map     = {"Single":0,"Married":1,"Divorced":2}
    level_map   = {"Entry":1,"Mid":2,"Senior":3,"Lead":4,"Executive":5}
    size_map    = {"Small":1,"Medium":2,"Large":3}
    yn          = lambda v: 1 if v == "Yes" else 0

    return pd.DataFrame([[
        age, yn(gender if gender=="Male" else "No"),
        years_at_company, role_map[job_role], monthly_income,
        work_life_balance, job_satisfaction, performance_rating,
        number_of_promotions, yn(overtime), distance_from_home,
        edu_map[education_level], mar_map[marital_status],
        num_dependents, level_map[job_level], size_map[company_size],
        company_tenure, yn(remote_work), yn(leadership_opp),
        yn(innovation_opp), company_reputation, yn(employee_recognition),
    ]], columns=FEATURES)

# ══════════════════════════════════════════════════════════════
#  PREDICT BUTTON
# ══════════════════════════════════════════════════════════════
st.markdown('<hr class="neon-divider">', unsafe_allow_html=True)
_, btn_col, _ = st.columns([1, 2, 1])
with btn_col:
    clicked = st.button("🔮  ANALYSE EMPLOYEE · PREDICT RISK", use_container_width=True)

# ══════════════════════════════════════════════════════════════
#  RESULTS
# ══════════════════════════════════════════════════════════════
if clicked:
    with st.spinner("🧠  Running XGBoost inference..."):
        time.sleep(1.1)

    X       = encode()
    proba   = model.predict_proba(X)[0]
    pred    = int(model.predict(X)[0])
    risk    = proba[1] * 100
    stay    = proba[0] * 100

    st.markdown('<hr class="neon-divider">', unsafe_allow_html=True)
    st.markdown("""
    <div style='text-align:center;margin-bottom:1.2rem;'>
      <span style='font-family:Orbitron,sans-serif;font-size:1rem;
                   color:#818cf8;letter-spacing:2px;'>── PREDICTION RESULTS ──</span>
    </div>
    """, unsafe_allow_html=True)

    r_col, f_col = st.columns([1, 1], gap="large")

    # ── Verdict card ─────────────────────────────────────────
    with r_col:
        if pred == 1:
            st.markdown(f"""
            <div class="res-risk">
              <span class="res-icon">⚠️</span>
              <div class="res-title">HIGH ATTRITION RISK</div>
              <div class="res-desc">This employee is likely to leave</div>
              <div class="pb-wrap" style="margin-top:1.2rem">
                <div class="pb-fill" style="width:{risk:.1f}%"></div>
              </div>
              <div style="color:rgba(255,255,255,.6);font-size:.85rem;margin-top:.4rem">
                Risk Score &nbsp;
                <span style="color:#f87171;font-family:Orbitron,sans-serif;
                             font-size:2rem;font-weight:900">{risk:.1f}%</span>
              </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="res-safe">
              <span class="res-icon">✅</span>
              <div class="res-title">LOW ATTRITION RISK</div>
              <div class="res-desc">This employee is likely to stay</div>
              <div class="pb-wrap" style="margin-top:1.2rem">
                <div class="pb-fill" style="width:{risk:.1f}%"></div>
              </div>
              <div style="color:rgba(255,255,255,.6);font-size:.85rem;margin-top:.4rem">
                Risk Score &nbsp;
                <span style="color:#34d399;font-family:Orbitron,sans-serif;
                             font-size:2rem;font-weight:900">{risk:.1f}%</span>
              </div>
            </div>
            """, unsafe_allow_html=True)

        # Probability split
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="g-card">', unsafe_allow_html=True)
        st.markdown('<div class="s-head">📡  PROBABILITY SPLIT</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div style='display:flex;justify-content:space-around;align-items:center;padding:.5rem 0'>
          <div style='text-align:center'>
            <div style='font-family:Orbitron,sans-serif;font-size:2rem;
                        font-weight:900;color:#34d399'>{stay:.1f}%</div>
            <div style='color:rgba(255,255,255,.5);font-size:.8rem;margin-top:.3rem'>STAYS</div>
          </div>
          <div style='width:1px;height:60px;background:rgba(255,255,255,.12)'></div>
          <div style='text-align:center'>
            <div style='font-family:Orbitron,sans-serif;font-size:2rem;
                        font-weight:900;color:#f87171'>{risk:.1f}%</div>
            <div style='color:rgba(255,255,255,.5);font-size:.8rem;margin-top:.3rem'>LEAVES</div>
          </div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Feature Importance ────────────────────────────────────
    with f_col:
        st.markdown('<div class="g-card" style="height:100%">', unsafe_allow_html=True)
        st.markdown('<div class="s-head">📊  TOP SIGNAL FEATURES</div>', unsafe_allow_html=True)

        imp = model.feature_importances_
        fi  = pd.DataFrame({"Feature":FEATURES,"Imp":imp})
        fi  = fi.sort_values("Imp", ascending=False).head(12)
        mx  = fi["Imp"].max()

        for _, row in fi.iterrows():
            w = int(row["Imp"]/mx*100)
            st.markdown(f"""
            <div class="fi-item">
              <div class="fi-name">{row['Feature']}</div>
              <div class="fi-bg"><div class="fi-fg" style="width:{w}%"></div></div>
              <div class="fi-pct">{row['Imp']:.3f}</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Metric Strip ──────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    m1,m2,m3,m4,m5 = st.columns(5)
    metrics = [
        ("RISK SCORE",    f"{risk:.1f}%"),
        ("RETENTION PROB",f"{stay:.1f}%"),
        ("MONTHLY INCOME",f"₹{monthly_income:,}"),
        ("COMPANY YEARS", f"{years_at_company} yrs"),
        ("PROMOTIONS",    str(number_of_promotions)),
    ]
    for col, (label, val) in zip([m1,m2,m3,m4,m5], metrics):
        with col:
            st.markdown(f"""
            <div class="met-card">
              <div class="met-val">{val}</div>
              <div class="met-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    # ── Recommendations ───────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="g-card">', unsafe_allow_html=True)
    st.markdown('<div class="s-head">💡  AI RETENTION RECOMMENDATIONS</div>', unsafe_allow_html=True)

    HIGH_TIPS = [
        "🚀  Offer a structured career ladder — define next promotion timeline clearly.",
        "💰  Benchmark compensation against market rates; consider a salary review.",
        "🏠  Introduce hybrid / remote flexibility to reduce commute burden.",
        "🏆  Launch a recognition programme — spot awards, peer kudos, public praise.",
        "⚖️   Audit overtime culture; rebalance workloads or add headcount.",
        "🎯  Involve this employee in high-visibility innovation or leadership projects.",
        "🤝  Schedule a confidential 1-on-1 stay-interview with their manager.",
    ]
    LOW_TIPS = [
        "✅  Maintain growth momentum — schedule a development roadmap conversation.",
        "📈  Identify mentorship or leadership-expansion opportunities.",
        "🔄  Run quarterly pulse surveys to detect early sentiment shifts.",
        "🎖️   Continue recognition; celebrate milestones to reinforce belonging.",
    ]

    tips = HIGH_TIPS if pred == 1 else LOW_TIPS
    for i, tip in enumerate(tips):
        st.markdown(
            f'<div class="tip" style="animation-delay:{i*0.07}s">{tip}</div>',
            unsafe_allow_html=True,
        )
    st.markdown('</div>', unsafe_allow_html=True)

    # ── Risk level callout ────────────────────────────────────
    level = ("🟢 LOW","#10b981") if risk < 35 else \
            ("🟡 MEDIUM","#f59e0b") if risk < 65 else \
            ("🔴 HIGH","#ef4444")
    st.markdown(f"""
    <div style='background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);
                border-radius:14px;padding:1rem 1.4rem;margin-top:1rem;
                display:flex;align-items:center;gap:1rem;'>
      <span style='font-family:Orbitron,sans-serif;color:{level[1]};
                   font-size:1.1rem;font-weight:700'>{level[0]} RISK LEVEL</span>
      <span style='color:rgba(255,255,255,.5);font-size:.85rem'>
        Model confidence: <strong style='color:#818cf8'>{max(risk,stay):.1f}%</strong>
      </span>
    </div>
    """, unsafe_allow_html=True)

# ── Footer ──────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center;color:rgba(255,255,255,.25);
            margin-top:3.5rem;font-size:.78rem;letter-spacing:.5px;'>
  ATTRITION AI &nbsp;·&nbsp; XGBoost Engine &nbsp;·&nbsp;
  22 Feature Signals &nbsp;·&nbsp; Built with Streamlit
</div>
""", unsafe_allow_html=True)