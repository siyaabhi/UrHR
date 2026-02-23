import streamlit as st
import modules.db_manager as db

def show_hr_login():
    st.write(""); st.write("")
    
    c1, c2, c3 = st.columns([1, 1, 1])
    with c2:
        st.markdown('<div class="login-container">', unsafe_allow_html=True)
        
        # --- BIG & BOLD RECRUITER HEADER ---
        st.markdown("""
        <div style="text-align: center; margin-bottom: 20px;">
            <span class="material-symbols-outlined" style="font-size: 50px; color: #1E3A8A;">lock</span>
            <h1 style="color: #1E3A8A; font-weight: 900; font-size: 40px; margin: 0;">Recruiter Login</h1>
        </div>
        """, unsafe_allow_html=True)
        
        uid = st.text_input("Username")
        pwd = st.text_input("Password", type="password")
        
        st.write("")
        if st.button("Login", key="login_btn", use_container_width=True):
            if uid == "hr" and pwd == "admin123": 
                st.session_state['page'] = 'HR_DASHBOARD'; st.rerun()
            else: st.error("Access Denied")
        
        st.write("")
        if st.button("⬅ Back", key="back_login", use_container_width=True): st.session_state['page'] = 'LANDING'; st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

def show_candidate_login():
    st.write(""); st.write("")
    c1, c2, c3 = st.columns([1, 1, 1])
    with c2:
        st.markdown('<div class="login-container">', unsafe_allow_html=True)
        
        # --- BIG & BOLD CANDIDATE HEADER ---
        st.markdown("""
        <div style="text-align: center; margin-bottom: 20px;">
            <span class="material-symbols-outlined" style="font-size: 50px; color: #1E3A8A;">person</span>
            <h1 style="color: #1E3A8A; font-weight: 900; font-size: 40px; margin: 0;">Candidate Login</h1>
        </div>
        """, unsafe_allow_html=True)
        
        uid = st.text_input("Exam ID")
        pwd = st.text_input("Password", type="password")
        
        st.write("")
        if st.button("Start Exam", use_container_width=True):
            user = db.check_login(uid, pwd)
            if user == "COMPLETED": st.error("Already submitted.")
            elif user:
                st.session_state.update({'user_id': uid, 'user_name': user[2], 'job_role': user[4], 'page': 'INTERVIEW'})
                st.rerun()
            else: st.error("Invalid Login")
        
        st.write("")
        if st.button("⬅ Back", key="back_cand", use_container_width=True): st.session_state['page'] = 'LANDING'; st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)