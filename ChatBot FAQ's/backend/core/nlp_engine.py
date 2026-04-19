import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords
import string
import os

class NLPEngine:
    def __init__(self):
        # We need to make sure the required NLTK datasets are downloaded.
        # This is safe to call multiple times (it won't re-download if it already exists).
        try:
            nltk.data.find('tokenizers/punkt')
            nltk.data.find('corpora/wordnet')
            nltk.data.find('corpora/stopwords')
            nltk.data.find('tokenizers/punkt_tab')
        except LookupError:
            print("Downloading NLTK requirements...")
            nltk.download('punkt')
            nltk.download('wordnet')
            nltk.download('stopwords')
            nltk.download('punkt_tab')
            
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        
    def preprocess_text(self, text):
        """
        Takes raw text and performs:
        1. Lowercasing
        2. Tokenization
        3. Punctuation removal
        4. Stopword removal
        5. Lemmatization
        """
        # Convert to lowercase
        text = text.lower()
        
        # Tokenize
        tokens = word_tokenize(text)
        
        # Remove punctuation and stopwords, then lemmatize
        cleaned_tokens = [
            self.lemmatizer.lemmatize(word)
            for word in tokens
            if word not in string.punctuation and word not in self.stop_words
        ]
        
        # Join back into a string for TF-IDF vectorizer
        return " ".join(cleaned_tokens)
