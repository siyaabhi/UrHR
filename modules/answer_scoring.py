import spacy

# Load spaCy model (with fallback)
try:
    nlp = spacy.load("en_core_web_sm")
except:
    try:
        import en_core_web_sm
        nlp = en_core_web_sm.load()
    except:
        nlp = None

def score_answer(question, answer_text):
    """
    Scoring Logic:
    1. Checks if answer is relevant (length).
    2. Checks for technical keywords (Nouns/Verbs).
    3. Returns a score between 0 and 100.
    """
    if not answer_text or not nlp: 
        return 0
    
    doc = nlp(answer_text)
    
    # 1. Length Score (longer answers usually have more depth)
    length_score = min(50, len(doc) * 1.5)
    
    # 2. Keyword/Substance Score (Nouns, Verbs, Adjectives)
    meaningful_words = [t for t in doc if t.pos_ in ["NOUN", "VERB", "ADJ"]]
    keyword_score = min(50, len(meaningful_words) * 3)
    
    total_score = int(length_score + keyword_score)
    
    # Cap at 95 (nobody is perfect!)
    return min(95, total_score)

def calculate_final_score(scores_dict):
    """Averages the scores from the session."""
    if not scores_dict or 'ans' not in scores_dict or not scores_dict['ans']:
        return 0
    return int(sum(scores_dict['ans']) / len(scores_dict['ans']))