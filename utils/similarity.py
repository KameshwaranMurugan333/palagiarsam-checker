"""
Similarity Analysis Module
Implements various similarity metrics for plagiarism detection
"""

import re
import math
from collections import Counter
from difflib import SequenceMatcher


class SimilarityAnalyzer:
    """
    Analyzes similarity between texts using multiple metrics.
    Combines cosine similarity, Jaccard similarity, and semantic analysis.
    """
    
    def __init__(self):
        """Initialize the similarity analyzer."""
        pass
    
    def cosine_similarity(self, text1_tokens, text2_tokens):
        """
        Calculate cosine similarity between two token lists.
        
        Args:
            text1_tokens (list): Tokens from first text
            text2_tokens (list): Tokens from second text
            
        Returns:
            float: Cosine similarity score (0-100)
        """
        # Create word frequency vectors
        vec1 = Counter(text1_tokens)
        vec2 = Counter(text2_tokens)
        
        # Get all unique words
        all_words = set(vec1.keys()) | set(vec2.keys())
        
        # Calculate dot product
        dot_product = sum(vec1.get(word, 0) * vec2.get(word, 0) for word in all_words)
        
        # Calculate magnitudes
        magnitude1 = math.sqrt(sum(val ** 2 for val in vec1.values()))
        magnitude2 = math.sqrt(sum(val ** 2 for val in vec2.values()))
        
        # Calculate cosine similarity
        if magnitude1 == 0 or magnitude2 == 0:
            return 0.0
        
        similarity = (dot_product / (magnitude1 * magnitude2)) * 100
        return round(similarity, 2)
    
    def jaccard_similarity(self, text1_tokens, text2_tokens):
        """
        Calculate Jaccard similarity between two token sets.
        
        Args:
            text1_tokens (list): Tokens from first text
            text2_tokens (list): Tokens from second text
            
        Returns:
            float: Jaccard similarity score (0-100)
        """
        set1 = set(text1_tokens)
        set2 = set(text2_tokens)
        
        intersection = len(set1 & set2)
        union = len(set1 | set2)
        
        if union == 0:
            return 0.0
        
        similarity = (intersection / union) * 100
        return round(similarity, 2)
    
    def sequence_similarity(self, text1, text2):
        """
        Calculate sequence similarity using SequenceMatcher.
        Good for detecting paraphrased content.
        
        Args:
            text1 (str): First text
            text2 (str): Second text
            
        Returns:
            float: Sequence similarity score (0-100)
        """
        matcher = SequenceMatcher(None, text1.lower(), text2.lower())
        similarity = matcher.ratio() * 100
        return round(similarity, 2)
    
    def ngram_similarity(self, tokens1, tokens2, n=3):
        """
        Calculate n-gram based similarity.
        
        Args:
            tokens1 (list): Tokens from first text
            tokens2 (list): Tokens from second text
            n (int): Size of n-grams
            
        Returns:
            float: N-gram similarity score (0-100)
        """
        def get_ngrams(tokens, n):
            return set(tuple(tokens[i:i+n]) for i in range(len(tokens) - n + 1))
        
        if len(tokens1) < n or len(tokens2) < n:
            return 0.0
        
        ngrams1 = get_ngrams(tokens1, n)
        ngrams2 = get_ngrams(tokens2, n)
        
        if not ngrams1 or not ngrams2:
            return 0.0
        
        intersection = len(ngrams1 & ngrams2)
        union = len(ngrams1 | ngrams2)
        
        similarity = (intersection / union) * 100 if union > 0 else 0.0
        return round(similarity, 2)
    
    def semantic_similarity(self, processed1, processed2):
        """
        Calculate semantic similarity based on processed text features.
        Uses a combination of metrics to capture meaning similarity.
        
        Args:
            processed1 (dict): Preprocessed data for first text
            processed2 (dict): Preprocessed data for second text
            
        Returns:
            float: Semantic similarity score (0-100)
        """
        # Compare stemmed/processed tokens for semantic matching
        tokens1 = processed1.get('processed_tokens', [])
        tokens2 = processed2.get('processed_tokens', [])
        
        # Jaccard on processed tokens (captures meaning similarity)
        jaccard = self.jaccard_similarity(tokens1, tokens2)
        
        # N-gram similarity on filtered tokens
        filtered1 = processed1.get('filtered_tokens', [])
        filtered2 = processed2.get('filtered_tokens', [])
        ngram_sim = self.ngram_similarity(filtered1, filtered2, 2)
        
        # Weighted combination
        semantic_score = (jaccard * 0.6) + (ngram_sim * 0.4)
        return round(semantic_score, 2)
    
    def find_matching_phrases(self, text1, text2, min_length=4):
        """
        Find matching phrases between two texts.
        
        Args:
            text1 (str): First text
            text2 (str): Second text
            min_length (int): Minimum phrase length to consider
            
        Returns:
            list: List of matching phrases
        """
        matches = []
        matcher = SequenceMatcher(None, text1.lower(), text2.lower())
        
        for match in matcher.get_matching_blocks():
            if match.size >= min_length:
                phrase = text1[match.a:match.a + match.size].strip()
                if phrase and len(phrase.split()) >= 2:  # At least 2 words
                    matches.append({
                        'phrase': phrase,
                        'length': match.size,
                        'position_text1': match.a,
                        'position_text2': match.b
                    })
        
        return matches
    
    def highlight_similarities(self, input_text, reference_text, threshold=0.6):
        """
        Generate highlighted version of input text showing similarities.
        
        Args:
            input_text (str): Text to check
            reference_text (str): Reference text to compare against
            threshold (float): Similarity threshold for highlighting
            
        Returns:
            str: HTML string with highlighted similar portions
        """
        # Split into sentences for comparison
        input_sentences = re.split(r'[.!?]+', input_text)
        ref_sentences = re.split(r'[.!?]+', reference_text)
        
        highlighted_parts = []
        
        for sent in input_sentences:
            sent = sent.strip()
            if not sent:
                continue
            
            max_sim = 0
            for ref_sent in ref_sentences:
                ref_sent = ref_sent.strip()
                if not ref_sent:
                    continue
                sim = SequenceMatcher(None, sent.lower(), ref_sent.lower()).ratio()
                max_sim = max(max_sim, sim)
            
            if max_sim >= threshold:
                # High similarity - mark as plagiarized
                highlighted_parts.append(f'<span class="highlight-high">{sent}</span>')
            elif max_sim >= threshold * 0.6:
                # Moderate similarity - mark as suspicious
                highlighted_parts.append(f'<span class="highlight-medium">{sent}</span>')
            else:
                # Low similarity - likely original
                highlighted_parts.append(f'<span class="highlight-low">{sent}</span>')
        
        return '. '.join(highlighted_parts) + '.' if highlighted_parts else input_text
    
    def analyze(self, text1, text2, processed1, processed2):
        """
        Perform complete similarity analysis.
        
        Args:
            text1 (str): First text (input)
            text2 (str): Second text (reference)
            processed1 (dict): Preprocessed data for first text
            processed2 (dict): Preprocessed data for second text
            
        Returns:
            dict: Complete analysis results
        """
        # Get tokens
        tokens1 = processed1.get('filtered_tokens', [])
        tokens2 = processed2.get('filtered_tokens', [])
        
        # Calculate various similarity metrics
        cosine_sim = self.cosine_similarity(tokens1, tokens2)
        jaccard_sim = self.jaccard_similarity(tokens1, tokens2)
        sequence_sim = self.sequence_similarity(text1, text2)
        semantic_sim = self.semantic_similarity(processed1, processed2)
        
        # Calculate overall score (weighted average)
        overall_score = (
            cosine_sim * 0.25 +
            jaccard_sim * 0.15 +
            sequence_sim * 0.25 +
            semantic_sim * 0.35
        )
        
        # Find matching phrases
        matching_phrases = self.find_matching_phrases(text1, text2)
        
        # Generate highlighted text
        highlighted_text = self.highlight_similarities(text1, text2)
        
        return {
            'overall_score': round(overall_score, 2),
            'cosine_similarity': cosine_sim,
            'jaccard_similarity': jaccard_sim,
            'sequence_similarity': sequence_sim,
            'semantic_similarity': semantic_sim,
            'matched_phrases': matching_phrases[:10],  # Top 10 matches
            'highlighted_text': highlighted_text
        }
