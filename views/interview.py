import streamlit as st
import os
import time
from streamlit_webrtc import webrtc_streamer, WebRtcMode
from pypdf import PdfReader # Ensure pypdf is installed: pip install pypdf

# --- IMPORTS ---
try:
    import modules.db_manager as db
    import modules.question_gen as qgen
    import modules.audio_transcriber as audio_tool
    import modules.answer_scoring as scoring_tool
    import modules.face_analysis as face_app
except ImportError as e:
    st.error(f"Error loading modules: {e}")

# ==============================================================================
# 1. CSS FOR BLUE BUTTONS & FULL SCREEN UI
# ==============================================================================
def inject_interview_css():
    st.markdown("""
    <style>
        /* FORCE WHITE TEXT ON BLUE BUTTONS */
        div.stButton > button {
            background-color: #1E3A8A !important;
            color: #FFFFFF !important;  /* WHITE TEXT */
            border: none !important;
            border-radius: 8px !important;
            font-weight: 700 !important;
            padding: 0.8rem 1rem !important;
            width: 100%;
            transition: all 0.2s ease;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        div.stButton > button:hover {
            background-color: #172554 !important;
            transform: scale(1.02);
            color: #FFFFFF !important;
        }
        div.stButton > button p {
            color: #FFFFFF !important; /* Force inner text white */
            font-size: 16px !important;
        }
        
        /* PROCTORING BADGE */
        .proctor-badge {
            background-color: #DBEAFE; color: #1E3A8A;
            padding: 8px 16px; border-radius: 20px;
            font-weight: 700; display: inline-flex; align-items: center; gap: 8px;
            border: 1px solid #1E3A8A;
        }
        .recording-dot {
            height: 10px; width: 10px; background-color: #EF4444; 
            border-radius: 50%; display: inline-block;
            animation: pulse 1.5s infinite;
        }
        @keyframes pulse { 0% {opacity: 1;} 50% {opacity: 0.5;} 100% {opacity: 1;} }

        /* CENTER CONTENT */
        .centered-content {
            display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;
            height: 60vh;
        }
    </style>
    """, unsafe_allow_html=True)

# Helper to extract text from PDF
def get_resume_text(candidate_name):
    resume_dir = "data/resumes"
    if not os.path.exists(resume_dir): return ""
    
    # Find file starting with candidate name
    try:
        files = [f for f in os.listdir(resume_dir) if f.lower().startswith(candidate_name.split()[0].lower())]
        if files:
            files.sort(key=lambda x: os.path.getmtime(os.path.join(resume_dir, x)), reverse=True)
            file_path = os.path.join(resume_dir, files[0])
            
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
            return text
    except:
        return ""
    return ""

# ==============================================================================
# 2. INTERVIEW PAGE LOGIC
# ==============================================================================
def show_interview_room():
    inject_interview_css()

    # --- HEADER ---
    c_head1, c_head2 = st.columns([3, 1])
    with c_head1: 
        st.markdown(f"### 👤 {st.session_state.get('user_name', 'Candidate')} | {st.session_state.get('job_role', 'Role')}")
    with c_head2: 
        st.markdown('<div class="proctor-badge"><span class="recording-dot"></span> Live Proctoring Active</div>', unsafe_allow_html=True)

    # --- LOAD QUESTIONS (ONCE) ---
    if 'questions' not in st.session_state:
        role = st.session_state.get('job_role', 'Software Engineer')
        name = st.session_state.get('user_name', '')
        
        # Get Resume Text
        resume_txt = get_resume_text(name)
        
        # Generate 8 Mixed Questions
        st.session_state['questions'] = qgen.generate_questions(role, resume_txt)
        st.session_state['q_idx'] = 0
        st.session_state['scores'] = {'ans': []} # Reset scores
    
    questions = st.session_state['questions']
    q_idx = st.session_state['q_idx']

    # --- INTERVIEW FLOW ---
    if q_idx < len(questions):
        q_text = questions[q_idx]
        
        col_video, col_q = st.columns([1, 1.2], gap="large")
        
        # 1. WEBCAM
        with col_video:
            webrtc_streamer(
                key="face_analysis", 
                mode=WebRtcMode.SENDRECV,
                video_processor_factory=face_app.FaceEmotionProcessor,
                media_stream_constraints={"video": True, "audio": False},
                async_processing=True
            )

        # 2. QUESTION AREA
        with col_q:
            st.markdown(f"**Question {q_idx + 1} of {len(questions)}:**")
            st.markdown(f"<h3 style='color: #1E3A8A; margin-top:0;'>{q_text}</h3>", unsafe_allow_html=True)
            
            c_audio, c_mic = st.columns(2)
            
            with c_audio:
                if st.button("Read Question", icon="🔊"): 
                    audio_tool.speak_text(q_text)
            
            with c_mic:
                if st.button("Record Answer", icon="🎤"):
                    with st.spinner("Listening..."):
                        text = audio_tool.listen_audio()
                        if text:
                            # Update session state, page reruns to show text
                            st.session_state[f'ans_{q_idx}'] = text 
                            st.rerun()
                        else:
                            st.warning("No audio detected.")

            # TRANSCRIPT BOX (Key includes q_idx so it auto-clears on next question)
            ans_text = st.text_area(
                "Your Answer:", 
                key=f"ans_{q_idx}",  # This KEY forces a fresh box for every question
                height=150
            )

            # SUBMIT BUTTON
            if st.button("Submit & Next Question", icon="✅"):
                if ans_text:
                    # Score
                    score = scoring_tool.score_answer(q_text, ans_text)
                    st.session_state['scores']['ans'].append(score)
                    
                    # Move Next
                    st.session_state['q_idx'] += 1
                    st.rerun()
                else:
                    st.warning("Please provide an answer.")

    # --- EXAM COMPLETED SCREEN (Updated UI) ---
    else:
        st.write(""); st.write("")
        
        # Calculate Final Results
        face_scores = face_app.get_current_scores()
        ans_scores = st.session_state.get('scores', {}).get('ans', [])
        avg_ans = int(sum(ans_scores) / len(ans_scores)) if ans_scores else 0
        final_score = int((avg_ans + face_scores.get('confidence', 0)) / 2)
        
        # CENTERING CONTAINER
        st.markdown("""
        <div class="centered-content">
            <h1 style="color: #1E3A8A; font-size: 50px; margin-bottom: 10px;">Exam Completed</h1>
            <h3 style="color: #4B5563; font-weight: 500;">Thank you for your time.</h3>
            <p style="color: #6B7280; font-size: 18px; margin-top: 20px; max-width: 600px;">
                Your interview has been successfully recorded and analyzed. <br>
                Hiring decisions are awaiting review and results will be mailed to you shortly.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        c1, c2, c3 = st.columns([1, 1, 1])
        with c2:
            # SAVE & LOGOUT
            if st.button("Submit Results & Logout", type="primary"):
                db.update_scores(
                    st.session_state.get('user_id'), 
                    face_scores.get('confidence', 0), 
                    face_scores.get('nervousness', 0), 
                    face_scores.get('eye_movement', 0), 
                    avg_ans, 
                    final_score
                )
                st.session_state.clear()
                st.session_state['page'] = 'LANDING'
                st.rerun()