"""
Text Preprocessing Module
Uses NLTK for tokenization, stop-word removal, and stemming
"""

import re
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer


class TextPreprocessor:
    """
    Text preprocessing class for NLP operations.
    Handles tokenization, stop-word removal, stemming, and lemmatization.
    """
    
    def __init__(self):
        """Initialize the preprocessor with NLTK components."""
        self.stemmer = PorterStemmer()
        self.lemmatizer = WordNetLemmatizer()
        
        # Get English stopwords
        try:
            self.stop_words = set(stopwords.words('english'))
        except LookupError:
            nltk.download('stopwords', quiet=True)
            self.stop_words = set(stopwords.words('english'))
    
    def clean_text(self, text):
        """
        Clean the input text by removing special characters and extra whitespace.
        
        Args:
            text (str): Raw input text
            
        Returns:
            str: Cleaned text
        """
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters and digits (keep letters and spaces)
        text = re.sub(r'[^a-zA-Z\s]', ' ', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def tokenize(self, text):
        """
        Tokenize text into words.
        
        Args:
            text (str): Input text
            
        Returns:
            list: List of word tokens
        """
        try:
            return word_tokenize(text)
        except LookupError:
            nltk.download('punkt', quiet=True)
            nltk.download('punkt_tab', quiet=True)
            return word_tokenize(text)
    
    def tokenize_sentences(self, text):
        """
        Tokenize text into sentences.
        
        Args:
            text (str): Input text
            
        Returns:
            list: List of sentences
        """
        try:
            return sent_tokenize(text)
        except LookupError:
            nltk.download('punkt', quiet=True)
            nltk.download('punkt_tab', quiet=True)
            return sent_tokenize(text)
    
    def remove_stopwords(self, tokens):
        """
        Remove stop words from token list.
        
        Args:
            tokens (list): List of word tokens
            
        Returns:
            list: Filtered tokens without stop words
        """
        return [token for token in tokens if token.lower() not in self.stop_words]
    
    def stem(self, tokens):
        """
        Apply stemming to tokens using Porter Stemmer.
        
        Args:
            tokens (list): List of word tokens
            
        Returns:
            list: Stemmed tokens
        """
        return [self.stemmer.stem(token) for token in tokens]
    
    def lemmatize(self, tokens):
        """
        Apply lemmatization to tokens.
        
        Args:
            tokens (list): List of word tokens
            
        Returns:
            list: Lemmatized tokens
        """
        try:
            return [self.lemmatizer.lemmatize(token) for token in tokens]
        except LookupError:
            nltk.download('wordnet', quiet=True)
            return [self.lemmatizer.lemmatize(token) for token in tokens]
    
    def preprocess(self, text, use_stemming=True, use_lemmatization=False):
        """
        Complete preprocessing pipeline.
        
        Args:
            text (str): Raw input text
            use_stemming (bool): Whether to apply stemming
            use_lemmatization (bool): Whether to apply lemmatization
            
        Returns:
            dict: Dictionary containing various processed forms of text
        """
        # Clean the text
        cleaned_text = self.clean_text(text)
        
        # Tokenize
        tokens = self.tokenize(cleaned_text)
        
        # Get sentences
        sentences = self.tokenize_sentences(text)
        
        # Remove stopwords
        filtered_tokens = self.remove_stopwords(tokens)
        
        # Apply stemming or lemmatization
        if use_stemming:
            processed_tokens = self.stem(filtered_tokens)
        elif use_lemmatization:
            processed_tokens = self.lemmatize(filtered_tokens)
        else:
            processed_tokens = filtered_tokens
        
        return {
            'original_text': text,
            'cleaned_text': cleaned_text,
            'tokens': tokens,
            'sentences': sentences,
            'filtered_tokens': filtered_tokens,
            'processed_tokens': processed_tokens,
            'token_count': len(tokens),
            'unique_tokens': len(set(tokens)),
            'sentence_count': len(sentences)
        }
    
    def get_ngrams(self, tokens, n=2):
        """
        Generate n-grams from tokens.
        
        Args:
            tokens (list): List of tokens
            n (int): Size of n-grams
            
        Returns:
            list: List of n-gram tuples
        """
        return list(zip(*[tokens[i:] for i in range(n)]))
    
    def get_word_frequency(self, tokens):
        """
        Calculate word frequency distribution.
        
        Args:
            tokens (list): List of tokens
            
        Returns:
            dict: Word frequency dictionary
        """
        freq_dist = {}
        for token in tokens:
            freq_dist[token] = freq_dist.get(token, 0) + 1
        return freq_dist
