import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.core.nlp_engine import NLPEngine

def test_nlp_preprocessing():
    nlp = NLPEngine()
    
    raw_text = "What is the Return policy???"
    processed_text = nlp.preprocess_text(raw_text)
    
    # "what", "is", "the" are stopwords
    # "Return" -> "return"
    # "policy???" -> "policy" (punctuation stripped)
    assert "return" in processed_text
    assert "policy" in processed_text
    print("NLP Preprocessing Test Passed: ", processed_text)

if __name__ == "__main__":
    test_nlp_preprocessing()
