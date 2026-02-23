# Ur'HR: AI-Powered Bot HR for Candidate Interviewing

Ur'HR is an automated recruitment platform designed to streamline the preliminary screening phase through Artificial Intelligence. 
By utilizing Natural Language Processing (NLP) and Computer Vision, the system provides an objective, bias-free assessment of candidates' technical skills and behavioral traits.

## Features

- Automated Resume Parsing (ATS): Extracts technical stacks from PDF resumes and calculates an initial compatibility score.
- AI Video Interviewing: A specialized Bot HR interacts with candidates to capture verbal and visual data.
- Behavioral Analytics: Real-time tracking of confidence levels, eye contact, and nervousness during the interview.
- Recruiter Dashboard: Interface for HR administrators to manage job roles and view performance reports.
- Secure Data Management: Uses SQLite database to store candidate and job information.

## Tech Stack

- Frontend: Streamlit  
- Backend: Python 3.x  
- Database: SQLite  
- AI Libraries: OpenCV, NLTK / SpaCy, Pandas  

## Database Schema

The project uses two main tables:

**jobs**
- role_title
- description

**candidates**
- personal information
- ats_score
- score_confidence
- score_eye_tracking
- other behavioral metrics

## Future Enhancements

- Multi-language support for global candidates  
- Advanced sentiment analysis for deeper emotional evaluation  
- Predictive analytics for long-term candidate performance  

---

