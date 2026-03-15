"""
Context-Aware Plagiarism Detection for Paraphrased Content
Flask Backend Application
"""

from flask import Flask, render_template, request, jsonify
from utils.preprocessor import TextPreprocessor
from utils.similarity import SimilarityAnalyzer
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'plagiarism-detection-secret-key'

# Initialize NLP components
preprocessor = TextPreprocessor()
analyzer = SimilarityAnalyzer()

# Sample reference documents for comparison
REFERENCE_DOCUMENTS = [
    {
        "id": 1,
        "title": "Introduction to Machine Learning",
        "content": """Machine learning is a subset of artificial intelligence that enables systems 
        to learn and improve from experience without being explicitly programmed. It focuses on 
        developing computer programs that can access data and use it to learn for themselves. 
        The process begins with observations or data, such as examples, direct experience, or 
        instruction, to look for patterns in data and make better decisions in the future."""
    },
    {
        "id": 2,
        "title": "Climate Change Overview",
        "content": """Climate change refers to long-term shifts in temperatures and weather patterns. 
        These shifts may be natural, but since the 1800s, human activities have been the main driver 
        of climate change, primarily due to burning fossil fuels like coal, oil and gas. Burning 
        fossil fuels generates greenhouse gas emissions that act like a blanket wrapped around the 
        Earth, trapping the sun's heat and raising temperatures."""
    },
    {
        "id": 3,
        "title": "Python Programming Basics",
        "content": """Python is a high-level, interpreted programming language known for its simplicity 
        and readability. It supports multiple programming paradigms, including procedural, 
        object-oriented, and functional programming. Python's design philosophy emphasizes code 
        readability with its notable use of significant whitespace. Its language constructs and 
        object-oriented approach aim to help programmers write clear, logical code."""
    },
    {
        "id": 4,
        "title": "World War II History",
        "content": """World War II was a global conflict that lasted from 1939 to 1945. It involved 
        the vast majority of the world's countries forming two opposing military alliances: the 
        Allies and the Axis powers. It was the deadliest conflict in human history, marked by 
        significant events including the Holocaust and the use of nuclear weapons in warfare."""
    },
    {
        "id": 5,
        "title": "Renewable Energy Sources",
        "content": """Renewable energy comes from sources that are naturally replenished on a human 
        timescale. These include sunlight, wind, rain, tides, waves, and geothermal heat. Renewable 
        energy often provides energy in four important areas: electricity generation, air and water 
        heating or cooling, transportation, and rural energy services."""
    }
]


@app.route('/')
def index():
    """Render the main page with text input form."""
    return render_template('index.html')


@app.route('/check', methods=['POST'])
def check_plagiarism():
    """
    Check the submitted text for plagiarism against reference documents.
    Returns similarity scores and highlighted matches.
    """
    try:
        # Get input text from form
        input_text = request.form.get('text', '').strip()
        custom_reference = request.form.get('reference_text', '').strip()
        
        if not input_text:
            return jsonify({
                'success': False,
                'error': 'Please enter text to check for plagiarism.'
            })
        
        # Preprocess input text
        processed_input = preprocessor.preprocess(input_text)
        
        # Build reference list (include custom reference if provided)
        references = REFERENCE_DOCUMENTS.copy()
        if custom_reference:
            references.append({
                "id": len(references) + 1,
                "title": "Custom Reference Text",
                "content": custom_reference
            })
        
        # Analyze similarity with each reference document
        results = []
        max_similarity = 0
        most_similar_doc = None
        
        for ref_doc in references:
            processed_ref = preprocessor.preprocess(ref_doc['content'])
            
            # Calculate different similarity metrics
            similarity_data = analyzer.analyze(
                input_text, 
                ref_doc['content'],
                processed_input,
                processed_ref
            )
            
            result = {
                'doc_id': ref_doc['id'],
                'doc_title': ref_doc['title'],
                'similarity_score': similarity_data['overall_score'],
                'cosine_similarity': similarity_data['cosine_similarity'],
                'semantic_similarity': similarity_data['semantic_similarity'],
                'matched_phrases': similarity_data['matched_phrases'],
                'highlighted_text': similarity_data['highlighted_text']
            }
            results.append(result)
            
            if similarity_data['overall_score'] > max_similarity:
                max_similarity = similarity_data['overall_score']
                most_similar_doc = result
        
        # Sort results by similarity score
        results.sort(key=lambda x: x['similarity_score'], reverse=True)
        
        # Determine plagiarism status
        if max_similarity >= 70:
            status = 'High Plagiarism Detected'
            status_class = 'danger'
        elif max_similarity >= 40:
            status = 'Moderate Similarity Found'
            status_class = 'warning'
        else:
            status = 'Low Similarity - Likely Original'
            status_class = 'success'
        
        return jsonify({
            'success': True,
            'overall_score': round(max_similarity, 2),
            'status': status,
            'status_class': status_class,
            'results': results,
            'input_text': input_text,
            'most_similar': most_similar_doc
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'An error occurred: {str(e)}'
        })


@app.route('/about')
def about():
    """Render the about page."""
    return render_template('about.html')


@app.route('/api/references')
def get_references():
    """Return list of reference documents."""
    return jsonify({
        'success': True,
        'references': [{'id': doc['id'], 'title': doc['title']} for doc in REFERENCE_DOCUMENTS]
    })


if __name__ == '__main__':
    # Download required NLTK data
    import nltk
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    nltk.download('wordnet', quiet=True)
    nltk.download('averaged_perceptron_tagger', quiet=True)
    nltk.download('punkt_tab', quiet=True)
    
    # Run the Flask application
    app.run(debug=True, host='0.0.0.0', port=5000)
