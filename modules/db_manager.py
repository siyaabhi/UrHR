import sqlite3
import random
import string
import os
import pandas as pd  # Make sure to import pandas for the fetch function

DB_FOLDER = "data"
DB_PATH = os.path.join(DB_FOLDER, "database.db")

def init_db():
    if not os.path.exists(DB_FOLDER):
        os.makedirs(DB_FOLDER)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    c.execute('''CREATE TABLE IF NOT EXISTS jobs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    role_title TEXT,
                    description TEXT
                )''')

    # Candidate Table with detailed scores
    c.execute('''CREATE TABLE IF NOT EXISTS candidates (
                    unique_id TEXT PRIMARY KEY,
                    password TEXT,
                    name TEXT,
                    email TEXT,
                    job_role TEXT,
                    ats_score INTEGER,
                    status TEXT,
                    
                    score_confidence INTEGER DEFAULT 0,
                    score_nervousness INTEGER DEFAULT 0,
                    score_eye_tracking INTEGER DEFAULT 0,
                    score_answers INTEGER DEFAULT 0,
                    final_score INTEGER DEFAULT 0
                )''')
    conn.commit()
    conn.close()

def add_job_and_return_id(role, description):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO jobs (role_title, description) VALUES (?, ?)", (role, description))
    job_id = c.lastrowid
    conn.commit()
    conn.close()
    return job_id

def add_candidate(name, email, job_role, ats_score):
    """
    Adds a new candidate or returns EXISTING credentials if they are already in the DB.
    """
    unique_id = "URHR" + ''.join(random.choices(string.digits, k=4))
    password = "pass" + ''.join(random.choices(string.digits + string.ascii_lowercase, k=3))
    
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    # --- FIX STARTS HERE ---
    # 1. Check if email already exists, AND fetch the password
    c.execute("SELECT unique_id, password FROM candidates WHERE email=?", (email,))
    existing = c.fetchone()
    
    if existing:
        conn.close()
        # Return the EXISTING ID and EXISTING Password (instead of "ALREADY_EXISTS")
        return existing[0], existing[1]
    # --- FIX ENDS HERE ---

    c.execute('''INSERT INTO candidates 
                 (unique_id, password, name, email, job_role, ats_score, status) 
                 VALUES (?, ?, ?, ?, ?, ?, ?)''',
              (unique_id, password, name, email, job_role, ats_score, "Shortlisted"))
    conn.commit()
    conn.close()
    return unique_id, password

def check_login(unique_id, password):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM candidates WHERE unique_id=? AND password=?", (unique_id, password))
    user = c.fetchone()
    conn.close()
    
    if user:
        # Check if already completed (Status is at index 6)
        if user[6] == "Completed": 
            return "COMPLETED"
        return user
    return None

def update_scores(unique_id, conf, nerv, eye, ans, final):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''UPDATE candidates 
                 SET score_confidence=?, score_nervousness=?, score_eye_tracking=?, 
                     score_answers=?, final_score=?, status=? 
                 WHERE unique_id=?''',
              (conf, nerv, eye, ans, final, "Completed", unique_id))
    conn.commit()
    conn.close()

def fetch_all_candidates():
    # Returns a Pandas DataFrame for easy handling in Streamlit
    conn = sqlite3.connect(DB_PATH)
    try:
        df = pd.read_sql_query("SELECT * FROM candidates", conn)
    except:
        df = pd.DataFrame() # Return empty DF if table doesn't exist yet
    conn.close()
    
    # Convert DataFrame to a list of dictionaries to match your frontend logic
    return df.to_dict('records')

def delete_candidate(email):
    """Deletes a candidate by EMAIL (matching the frontend button)."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM candidates WHERE email=?", (email,))
    conn.commit()
    conn.close()