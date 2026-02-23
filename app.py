import streamlit as st
import os
import modules.db_manager as db
from utils import inject_custom_css, inject_js, render_navbar

# Import Page Views
from views.landing import show_landing_page
from views.company_info import show_company_page, show_how_it_works
from views.help_center import show_help_center
from views.auth import show_hr_login, show_candidate_login
from views.hr_dashboard import show_hr_dashboard
from views.interview import show_interview_room

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Ur'HR | AI Recruitment", 
    layout="wide", 
    page_icon="static/favicon_icon.png" if os.path.exists("static/favicon_icon.png") else "👔",
    initial_sidebar_state="expanded"
)

# --- 2. INITIALIZATION ---
db.init_db()
if not os.path.exists("data/resumes"): os.makedirs("data/resumes")

# --- 3. SESSION STATE ---
if 'page' not in st.session_state: st.session_state['page'] = 'LANDING'
if 'q_idx' not in st.session_state: st.session_state['q_idx'] = 0
if 'scores' not in st.session_state: st.session_state['scores'] = {'ans': []}
if 'hr_active_tab' not in st.session_state: st.session_state['hr_active_tab'] = 'dashboard'

# --- 4. STYLES & ASSETS ---
inject_custom_css()
inject_js()

# --- 5. RENDER NAVBAR ---
if st.session_state['page'] not in ['INTERVIEW', 'HR_DASHBOARD']:
    render_navbar()

# --- 6. ROUTER ---
if st.session_state['page'] == 'LANDING':
    # --- CSS TO FILL SCREEN (Vertical Center) ---
    st.markdown("""
    <style>
        /* Target the main page container only for this view */
        .block-container {
            min-height: 85vh !important;       /* Force full height */
            display: flex !important;
            flex-direction: column !important;
            justify-content: center !important; /* Center Vertically */
            padding-bottom: 5rem !important;    /* Adjust visual balance */
        }
    </style>
    """, unsafe_allow_html=True)
    
    show_landing_page()

elif st.session_state['page'] == 'COMPANY':
    show_company_page()

elif st.session_state['page'] == 'HOW_IT_WORKS':
    show_how_it_works()

elif st.session_state['page'] == 'HELP_CENTER':
    show_help_center()

elif st.session_state['page'] == 'HR_LOGIN':
    show_hr_login()

elif st.session_state['page'] == 'HR_DASHBOARD':
    show_hr_dashboard()

elif st.session_state['page'] == 'CANDIDATE_LOGIN':
    show_candidate_login()

elif st.session_state['page'] == 'INTERVIEW':
    show_interview_room()