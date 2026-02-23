import streamlit as st

def show_landing_page():
    st.write(""); st.write(""); st.write("") 

    col_text, col_img = st.columns([1.1, 1], gap="large")
    
    with col_text:
        st.markdown("""
        <h1 style='font-size: 4.2rem; line-height: 1.1; margin-bottom: 20px; font-weight: 700; color: #1F2937 !important;'>
            Recruit Smarter with <br><span class='highlight-text'>AI Precision</span>
        </h1>
        <p style='margin-bottom: 40px; font-size: 1.15rem; max-width: 500px; line-height: 1.6; color: #4B5563 !important;'>
            Ur'HR automates your hiring pipeline with AI video interviews, 
            instant candidate scoring, and bias-free screening. 
            Hire the best talent in half the time.
        </p>
        """, unsafe_allow_html=True)
        
        b1, b2 = st.columns(2, gap="small")
        with b1:
            if st.button("Recruiter Login", key="landing_hr", use_container_width=True):
                st.session_state['page'] = 'HR_LOGIN'; st.rerun()
        with b2:
            if st.button("Candidate Login", key="landing_cand", use_container_width=True):
                st.session_state['page'] = 'CANDIDATE_LOGIN'; st.rerun()

    with col_img:
        st.image("https://img.freepik.com/free-vector/job-interview-conversation_74855-7566.jpg?w=900", 
                 use_container_width=True)