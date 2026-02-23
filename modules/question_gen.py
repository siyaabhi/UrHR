import random

# --- EXPANDED QUESTION BANK (Ensures we have enough for 13 total questions) ---
QUESTION_BANK = {
    "Data Analyst": [
        "What is the specific difference between the HAVING clause and the WHERE clause in SQL?",
        "Can you explain the difference between bias and variance in machine learning models?",
        "How would you handle missing or corrupted data in a large dataset?",
        "What are the key assumptions required for linear regression?",
        "Can you explain what A/B testing is and when you would use it?",
        "How does K-Means clustering work, and how do you choose K?",
        "What is the difference between an Inner Join and an Outer Join?",
        "How would you visualize a dataset that has more than 5 dimensions?",
        "Explain the difference between a histogram and a bar chart.",
        "What is the Central Limit Theorem and why is it important?",
        "How do you handle outliers in a dataset?",
        "Explain the difference between correlation and causation?",
        "What libraries in Python or R do you prefer for data visualization?",
        "How do you explain technical findings to non-technical stakeholders?",
        "What is the difference between a Primary Key and a Foreign Key?",
        "How do you optimize a slow SQL query?",
        "What is a p-value?",
        "Explain the concept of cross-validation.",
        "What is the difference between supervised and unsupervised learning?",
        "What is a confusion matrix?"
    ],
    "HR Manager": [
        "How would you handle a serious conflict between two senior employees?",
        "What is your strategy for recruiting top talent in a competitive market?",
        "How do you ensure diversity and inclusion in the hiring process?",
        "Can you explain your process for conducting a performance appraisal?",
        "How would you handle the difficult task of firing an underperforming employee?",
        "What strategies do you use to improve employee retention?",
        "How do you handle a situation where an employee reports harassment?",
        "What is your approach to managing remote or hybrid teams?",
        "How do you stay updated with changing labor laws and regulations?",
        "Describe a time you had to implement an unpopular policy.",
        "How do you measure employee satisfaction and engagement?",
        "What role does company culture play in your HR strategy?",
        "How do you handle a counter-offer situation?",
        "What is the difference between exempt and non-exempt employees?",
        "How do you conduct an exit interview?",
        "What is your philosophy on remote work?",
        "How do you handle a toxic employee?",
        "What is the role of HR in change management?"
    ],
    "AI Developer": [
        "What is the fundamental difference between Supervised and Unsupervised learning?",
        "Explain the concept of Overfitting and the methods you use to prevent it.",
        "Can you explain how a Neural Network learns from data?",
        "What is Backpropagation and why is it essential for training models?",
        "What is the difference between a CNN and an RNN?",
        "Explain the architecture of the Transformer model.",
        "What is Transfer Learning and when should it be used?",
        "How do you handle imbalanced datasets in classification problems?",
        "What is the Vanishing Gradient problem and how do you solve it?",
        "Explain the concept of Attention Mechanisms in NLP.",
        "What is the difference between L1 and L2 regularization?",
        "How do you evaluate the performance of a machine learning model?",
        "What are the ethical considerations when building AI systems?",
        "What is the difference between Batch Gradient Descent and Stochastic Gradient Descent?",
        "What is the role of activation functions?",
        "Explain the concept of GANs (Generative Adversarial Networks).",
        "What is the difference between Tokenization and Lemmatization?",
        "How do you handle out-of-vocabulary words in NLP?"
    ],
    "Software Engineer": [
        "Can you explain the core concepts of Object-Oriented Programming (OOP)?",
        "What is the difference between a Process and a Thread?",
        "Could you walk me through the stages of the Software Development Life Cycle (SDLC)?",
        "What is polymorphism and how is it used in programming?",
        "What is the difference between TCP and UDP protocols?",
        "Explain the concept of a RESTful API.",
        "What is Git and how do you handle merge conflicts?",
        "What is the difference between Monolithic and Microservices architecture?",
        "Explain the concept of Dependency Injection.",
        "How do you optimize a slow database query?",
        "What is the importance of Unit Testing and Integration Testing?",
        "Explain the difference between SQL and NoSQL databases.",
        "What is a Deadlock and how can it be prevented?",
        "What is the difference between Abstract Class and Interface?",
        "Explain the concept of Multithreading.",
        "What is a Design Pattern? Give an example.",
        "Explain the CAP theorem.",
        "What is CI/CD?"
    ],
    "Marketing Executive": [
        "Can you list and explain the 4 Ps of Marketing?",
        "What is the difference between SEO and SEM?",
        "How do you measure the Return on Investment (ROI) of a marketing campaign?",
        "What is Content Marketing and how does it drive sales?",
        "Can you explain the concept of Branding and Brand Identity?",
        "How do you define and identify a Target Audience?",
        "What strategies do you use for social media marketing?",
        "Explain the sales funnel and how marketing impacts each stage.",
        "How do you handle negative feedback or a PR crisis?",
        "What is email marketing segmentation and why is it useful?",
        "How do you stay ahead of marketing trends?",
        "What tools do you use for marketing analytics and automation?",
        "What is the difference between B2B and B2C marketing?",
        "How do you create a buyer persona?",
        "What is the role of social media in marketing?",
        "How do you measure brand awareness?",
        "What is a conversion funnel?",
        "Explain the concept of Lead Generation."
    ]
}

# Resume Keywords
TECH_KEYWORDS = ["Python", "Java", "SQL", "React", "AWS", "Machine Learning", "Excel", "Tableau", "Power BI", "C++", "Docker", "Kubernetes", "Figma", "Node.js", "Django", "Flask", "Spring Boot", "TensorFlow", "PyTorch"]

def generate_questions(role, resume_text=""):
    """
    Generates 13 questions total:
    - 3 based on Resume Keywords (if found)
    - 10 based on Job Role (Randomly selected)
    """
    
    # --- 1. SMART ROLE MATCHING ---
    # Fixes mismatches like "Marketing Exec" -> "Marketing Executive"
    role_lower = role.lower()
    normalized_role = "Software Engineer" # Default fallback
    
    if "marketing" in role_lower:
        normalized_role = "Marketing Executive"
    elif "data" in role_lower or "analyst" in role_lower:
        normalized_role = "Data Analyst"
    elif "hr" in role_lower or "human" in role_lower:
        normalized_role = "HR Manager"
    elif "ai" in role_lower or "intelligence" in role_lower:
        normalized_role = "AI Developer"
    elif "software" in role_lower or "developer" in role_lower:
        normalized_role = "Software Engineer"

    # Get questions for the corrected role
    role_qs = QUESTION_BANK.get(normalized_role, QUESTION_BANK["Software Engineer"])
    
    # --- 2. RESUME QUESTIONS (Target: 3) ---
    found_keywords = [word for word in TECH_KEYWORDS if word.lower() in resume_text.lower()]
    resume_qs = []
    
    random.shuffle(found_keywords)
    for kw in found_keywords[:3]: 
        resume_qs.append(f"I see you listed **{kw}** on your resume. Can you describe a project where you used it?")
    
    # If not enough keywords, add generic resume questions
    if len(resume_qs) < 3:
        generic_qs = [
            "Walk me through the most challenging project listed on your resume.",
            "What is your biggest professional achievement so far?",
            "Why do you think your background makes you a good fit for this role?",
            "Describe a time you had to learn a new skill quickly.",
            "What are your top 3 strengths as listed in your CV?"
        ]
        # Shuffle generic questions
        random.shuffle(generic_qs)
        # Fill the gap until we have 3
        while len(resume_qs) < 3 and generic_qs:
            resume_qs.append(generic_qs.pop())

    # --- 3. COMBINE (Total: 13) ---
    final_resume_qs = resume_qs[:3] # Exactly 3
    
    # Calculate how many role questions we need (Total 13 - 3 Resume = 10 Role)
    needed = 13 - len(final_resume_qs) 
    
    # Ensure we don't crash if the bank is small (though now it's huge)
    count = min(len(role_qs), needed)
    final_role_qs = random.sample(role_qs, count)
    
    return final_resume_qs + final_role_qs