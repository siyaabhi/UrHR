import streamlit as st
import os
from utils import get_img_as_base64

# --- IMPORT YOUR NEW MODULES ---
from views.hr_screening import show_screening_module, show_results_section
from views.hr_decisions import show_decisions_module

# ==============================================================================
# 1. SIDEBAR LOGIC (Navigation)
# ==============================================================================
def render_hr_sidebar_internal():
    with st.sidebar:
        # LOGO AREA
        logo_html = ""
        if os.path.exists("logo.png"):
            img_b64 = get_img_as_base64("logo.png")
            if img_b64: logo_html = f'<img src="data:image/png;base64,{img_b64}" width="50" style="border-radius: 8px;">'
        
        st.markdown(f"""
        <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 30px; padding-left: 5px;">
            {logo_html}
            <div>
                <span style="font-weight: 800; font-size: 24px; color: #FFFFFF;">Ur'HR</span><br>
                <span style="font-size: 13px; color: #DBEAFE;">HR Panel</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('<p style="color: #BFDBFE; font-size: 0.85rem; font-weight: 700; letter-spacing: 1px; margin-bottom: 15px; padding-left: 5px;">MENU</p>', unsafe_allow_html=True)
        
        # NAVIGATION BUTTONS
        if st.button("HR Dashboard"): 
            st.session_state['hr_active_tab'] = 'dashboard'
            st.rerun()
            
        if st.button("Resume Screening"): 
            st.session_state['hr_active_tab'] = 'screening'
            st.rerun()
            
        if st.button("Hiring Decisions"): 
            st.session_state['hr_active_tab'] = 'decisions'
            st.rerun()
            
        st.write("") # Spacer
        
        # LOGOUT
        if st.button("Logout"): 
            st.session_state.clear()
            st.session_state['page'] = 'LANDING'
            st.rerun()

# ==============================================================================
# 2. DASHBOARD ROUTER (Switching Pages)
# ==============================================================================
def show_hr_dashboard():
    # 1. Render Sidebar
    render_hr_sidebar_internal()

    # 2. Get Current Tab (Default to 'dashboard')
    active_tab = st.session_state.get('hr_active_tab', 'dashboard')

    # --- VIEW 1: DASHBOARD HOME ---
    if active_tab == 'dashboard':
        st.markdown("## Hello, Recruiter")
        st.markdown("Here is an overview of your active hiring pipelines.")
        st.markdown("### Active Job Openings")
        
        jobs = [
            {"icon": "analytics", "title": "Data Analyst", "count": "12 Candidates"},
            {"icon": "groups", "title": "HR Manager", "count": "5 Candidates"},
            {"icon": "smart_toy", "title": "AI Developer", "count": "18 Candidates"},
            {"icon": "terminal", "title": "Software Engineer", "count": "24 Candidates"},
            {"icon": "trending_up", "title": "Marketing Exec", "count": "8 Candidates"},
        ]

        # Display Cards
        cols = st.columns(3, gap="medium")
        for i, job in enumerate(jobs):
            col = cols[i % 3]
            with col:
                st.markdown(f"""
                <div class="job-box">
                    <span class="material-symbols-outlined">{job['icon']}</span>
                    <div class="job-title">{job['title']}</div>
                    <div class="job-count">{job['count']}</div>
                </div>
                """, unsafe_allow_html=True)
                st.write("") 

    # --- VIEW 2: RESUME SCREENING ---
    elif active_tab == 'screening':
        show_screening_module()
        show_results_section()

    # --- VIEW 3: HIRING DECISIONS ---
    elif active_tab == 'decisions':
        show_decisions_module()