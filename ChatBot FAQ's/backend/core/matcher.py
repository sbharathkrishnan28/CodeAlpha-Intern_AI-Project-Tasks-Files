from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from ddgs import DDGS

class FAQMatcher:
    def __init__(self, nlp_engine, faqs):
        self.nlp_engine = nlp_engine
        self.faqs = faqs
        
        # Extract and preprocess all questions from the dataset
        self.questions = [faq["question"] for faq in self.faqs]
        self.answers = [faq["answer"] for faq in self.faqs]
        
        self.preprocessed_questions = [self.nlp_engine.preprocess_text(q) for q in self.questions]
        
        # Initialize and fit TF-IDF vectorizer
        self.vectorizer = TfidfVectorizer()
        # Compute the TF-IDF matrix for the FAQ dataset
        if self.preprocessed_questions:
            self.tfidf_matrix = self.vectorizer.fit_transform(self.preprocessed_questions)
        else:
            self.tfidf_matrix = None
            
    def get_best_match(self, user_question, threshold=0.1):
        """
        Finds the most similar FAQ using Cosine Similarity.
        Threshold prevents matching completely unrelated questions.
        """
        if self.tfidf_matrix is None:
            return {"answer": "I have no FAQs loaded right now.", "confidence": 0}
            
        # Preprocess the user's question
        processed_user_query = self.nlp_engine.preprocess_text(user_question)
        
        # Transform the user question into the TF-IDF space
        query_vector = self.vectorizer.transform([processed_user_query])
        
        # Calculate cosine similarity between the query and all FAQs
        similarities = cosine_similarity(query_vector, self.tfidf_matrix)[0]
        
        # Find the index of the highest similarity score
        best_match_index = np.argmax(similarities)
        highest_similarity = similarities[best_match_index]
        print(f"Similarity: {highest_similarity}")
        
        if highest_similarity < threshold:
            # Fallback to real-time search using DuckDuckGo
            try:
                with DDGS() as ddgs:
                    # Get the top web result snippet
                    results = list(ddgs.text(user_question, max_results=1))
                
                if results:
                    web_answer = results[0]['body']
                    return {
                        "answer": f"I couldn't find that in our store FAQs, so I checked the web: {web_answer}",
                        "confidence": float(highest_similarity),
                        "matched_question": "Web Search Fallback"
                    }
                else:
                    return {
                        "answer": "I'm sorry, I couldn't find an answer in my FAQs, and I couldn't find general information about it online either.",
                        "confidence": float(highest_similarity),
                        "matched_question": None
                    }
            except Exception as e:
                import traceback
                error_details = traceback.format_exc()
                print(f"Error during DuckDuckGo search: {error_details}")
                return {
                    "answer": f"I'm sorry, my real-time search failed. Error: {str(e)}",
                    "confidence": float(highest_similarity),
                    "matched_question": None
                }
            
        return {
            "answer": self.answers[best_match_index],
            "confidence": float(highest_similarity),
            "matched_question": self.questions[best_match_index]
        }
