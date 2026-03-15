# BCA Final Year Project - Viva Preparation Guide
## Context-Aware Plagiarism Detection for Paraphrased Content

**Student:** V. Visalakshi  
**Roll No:** 23105247  
**Class:** B.C.A  
**Project Guide:** Dr. V. Ragavendra  

---

## 📚 Table of Contents
1. [Basic Project Questions](#1-basic-project-questions)
2. [Python Programming Questions](#2-python-programming-questions)
3. [Flask Framework Questions](#3-flask-framework-questions)
4. [NLP & NLTK Questions](#4-nlp--nltk-questions)
5. [Algorithm & Logic Questions](#5-algorithm--logic-questions)
6. [Database & Storage Questions](#6-database--storage-questions)
7. [Frontend Questions (HTML/CSS/JS)](#7-frontend-questions-htmlcssjs)
8. [Module-wise Questions](#8-module-wise-questions)
9. [Technical Deep Dive Questions](#9-technical-deep-dive-questions)
10. [Comparison & Future Scope](#10-comparison--future-scope)
11. [Practical Demonstration Tips](#11-practical-demonstration-tips)

---

## 1. Basic Project Questions

### Q1: What is the title of your project?
**Answer:** Context-Aware Plagiarism Detection for Paraphrased Content

### Q2: What is plagiarism?
**Answer:** Plagiarism is the act of using someone else's work, ideas, or content without giving proper credit or acknowledgment. It is considered unethical in academic and professional settings.

### Q3: What is the main objective of your project?
**Answer:** The main objective is to detect plagiarism by analyzing the **meaning and context** of text, not just exact word matching. This helps identify paraphrased content that traditional plagiarism tools might miss.

### Q4: What problem does your project solve?
**Answer:** Traditional plagiarism detection tools only find exact word matches. If someone rewrites (paraphrases) the content, they fail to detect it. My project uses NLP (Natural Language Processing) to understand the meaning of text and detect similarities even when words are changed.

### Q5: Who are the target users of this application?
**Answer:** 
- Students - to check assignments before submission
- Teachers/Professors - to verify student work originality
- Content Writers/Bloggers - to ensure content is original
- Educational Institutions - to maintain academic integrity

### Q6: What are the software requirements?
**Answer:**
- Operating System: Windows or Linux
- Frontend: HTML, CSS, JavaScript
- Backend: Python with Flask Framework
- Libraries: NLTK (Natural Language Toolkit)
- Browser: Google Chrome or any modern browser
- IDE: VS Code or PyCharm

### Q7: What are the hardware requirements?
**Answer:**
- Processor: Intel i3 or higher
- RAM: Minimum 4 GB
- Storage: 500 GB HDD or SSD
- Internet Connection: Required for testing

### Q8: What makes your project different from existing tools like Turnitin?
**Answer:** 
- Turnitin compares against a massive database of documents online
- My project focuses on **semantic similarity** (meaning-based comparison)
- It can detect paraphrased content using NLP techniques
- It's a lightweight, offline-capable solution
- It's open-source and customizable

---

## 2. Python Programming Questions

### Q9: What is Python?
**Answer:** Python is a high-level, interpreted programming language known for its simplicity and readability. It supports multiple programming paradigms including procedural, object-oriented, and functional programming.

### Q10: Why did you choose Python for this project?
**Answer:** 
- Python has excellent libraries for NLP (like NLTK)
- Easy to learn and write clean code
- Flask framework makes web development simple
- Large community support and documentation
- Cross-platform compatibility

### Q11: What is a Python function? Give an example from your project.
**Answer:** A function is a reusable block of code that performs a specific task.

**Example from my project:**
```python
def clean_text(self, text):
    # Convert to lowercase
    text = text.lower()
    # Remove special characters
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)
    return text
```
This function cleans the input text by converting to lowercase and removing special characters.

### Q12: What is a Python class? Give an example from your project.
**Answer:** A class is a blueprint for creating objects. It contains attributes (variables) and methods (functions).

**Example from my project:**
```python
class TextPreprocessor:
    def __init__(self):
        self.stemmer = PorterStemmer()
        self.lemmatizer = WordNetLemmatizer()
    
    def tokenize(self, text):
        return word_tokenize(text)
```

### Q13: What is `__init__` method?
**Answer:** `__init__` is a special method in Python called the **constructor**. It is automatically called when a new object is created from a class. It initializes the object's attributes.

### Q14: What is `self` in Python?
**Answer:** `self` refers to the current instance of the class. It is used to access variables and methods within the class. It must be the first parameter of any method in a class.

### Q15: What is a Python dictionary? Where did you use it?
**Answer:** A dictionary is a collection of key-value pairs enclosed in curly braces `{}`.

**Example from my project:**
```python
return {
    'original_text': text,
    'cleaned_text': cleaned_text,
    'tokens': tokens,
    'token_count': len(tokens)
}
```

### Q16: What is a Python list? Where did you use it?
**Answer:** A list is an ordered collection of items enclosed in square brackets `[]`.

**Example:**
```python
tokens = ['machine', 'learning', 'is', 'artificial', 'intelligence']
```

### Q17: What are Python modules and packages?
**Answer:** 
- **Module:** A single Python file containing functions and classes (e.g., `preprocessor.py`)
- **Package:** A collection of modules in a folder with `__init__.py` file (e.g., `utils/` folder)

### Q18: What is the purpose of `import` statement?
**Answer:** The `import` statement is used to include external modules or libraries in your code.

**Examples from my project:**
```python
from flask import Flask, render_template, request
import nltk
from nltk.tokenize import word_tokenize
```

### Q19: What is `pip`?
**Answer:** `pip` is Python's package installer. It is used to install external libraries.

**Example:**
```bash
pip install flask nltk
```

### Q20: What is `requirements.txt`?
**Answer:** It's a file that lists all the Python packages needed for the project. It helps others install the same dependencies.

**My requirements.txt contains:**
```
Flask==3.0.0
nltk==3.8.1
Werkzeug==3.0.1
```

---

## 3. Flask Framework Questions

### Q21: What is Flask?
**Answer:** Flask is a lightweight web framework for Python. It is used to build web applications. It is called a "micro-framework" because it doesn't require particular tools or libraries.

### Q22: Why did you choose Flask over Django?
**Answer:**
- Flask is lightweight and simple for small projects
- Easier to learn and implement
- Less boilerplate code
- More flexibility in project structure
- Django is better for large, complex applications

### Q23: What is a route in Flask?
**Answer:** A route is a URL pattern that maps to a specific function. When a user visits that URL, the function is executed.

**Example from my project:**
```python
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check_plagiarism():
    # Process plagiarism check
    return jsonify(results)
```

### Q24: What is `@app.route` decorator?
**Answer:** It's a decorator that tells Flask which URL should trigger which function. The `@` symbol indicates it's a decorator.

### Q25: What are HTTP methods? Which ones did you use?
**Answer:** HTTP methods define the type of request:
- **GET:** Retrieve data (I used for loading pages)
- **POST:** Send data to server (I used for submitting text to check)

**Example:**
```python
@app.route('/check', methods=['POST'])
```

### Q26: What is `render_template()`?
**Answer:** It's a Flask function that renders HTML templates. It takes the template filename and optional variables to pass to the template.

**Example:**
```python
return render_template('index.html')
```

### Q27: What is `jsonify()`?
**Answer:** It's a Flask function that converts Python dictionaries to JSON format for API responses.

**Example:**
```python
return jsonify({
    'success': True,
    'similarity_score': 75.5
})
```

### Q28: What is the `templates` folder used for?
**Answer:** Flask looks for HTML files in the `templates` folder by default. All HTML templates should be placed here.

### Q29: What is the `static` folder used for?
**Answer:** The `static` folder contains static files like CSS, JavaScript, and images that don't change dynamically.

### Q30: How does Flask handle form data?
**Answer:** Flask uses `request.form` to access form data submitted via POST method.

**Example:**
```python
input_text = request.form.get('text', '')
```

---

## 4. NLP & NLTK Questions

### Q31: What is NLP?
**Answer:** NLP stands for **Natural Language Processing**. It is a branch of Artificial Intelligence that helps computers understand, interpret, and manipulate human language.

### Q32: What is NLTK?
**Answer:** NLTK stands for **Natural Language Toolkit**. It is a Python library for working with human language data. It provides tools for tokenization, stemming, lemmatization, and more.

### Q33: What is Tokenization?
**Answer:** Tokenization is the process of breaking text into smaller units called **tokens** (usually words).

**Example:**
- Input: "Machine learning is AI"
- Output: ['Machine', 'learning', 'is', 'AI']

**Code:**
```python
from nltk.tokenize import word_tokenize
tokens = word_tokenize("Machine learning is AI")
```

### Q34: What is Sentence Tokenization?
**Answer:** It's the process of breaking text into sentences.

**Example:**
- Input: "Hello world. How are you?"
- Output: ['Hello world.', 'How are you?']

### Q35: What are Stop Words?
**Answer:** Stop words are common words that don't carry significant meaning, like "is", "the", "a", "an", "in", etc. We remove them to focus on meaningful words.

**Example:**
- Before: ['machine', 'learning', 'is', 'a', 'subset', 'of', 'AI']
- After: ['machine', 'learning', 'subset', 'AI']

**Code:**
```python
from nltk.corpus import stopwords
stop_words = set(stopwords.words('english'))
filtered = [word for word in tokens if word not in stop_words]
```

### Q36: What is Stemming?
**Answer:** Stemming reduces words to their root form by removing suffixes. It may not always produce real words.

**Examples:**
- "running" → "run"
- "studies" → "studi"
- "playing" → "play"

**Code:**
```python
from nltk.stem import PorterStemmer
stemmer = PorterStemmer()
stemmer.stem("running")  # Output: "run"
```

### Q37: What is the Porter Stemmer?
**Answer:** Porter Stemmer is a widely used stemming algorithm developed by Martin Porter. It removes common word endings like "ing", "ed", "ly", etc.

### Q38: What is Lemmatization?
**Answer:** Lemmatization reduces words to their dictionary form (lemma). Unlike stemming, it always produces valid words.

**Examples:**
- "running" → "run"
- "better" → "good"
- "studies" → "study"

**Code:**
```python
from nltk.stem import WordNetLemmatizer
lemmatizer = WordNetLemmatizer()
lemmatizer.lemmatize("running", pos='v')  # Output: "run"
```

### Q39: What is the difference between Stemming and Lemmatization?
**Answer:**
| Stemming | Lemmatization |
|----------|---------------|
| Faster | Slower |
| May produce non-words | Always produces valid words |
| Rule-based (removes suffixes) | Dictionary-based |
| Example: "studies" → "studi" | Example: "studies" → "study" |

### Q40: Why do we need text preprocessing?
**Answer:**
- To clean and normalize the text
- To remove noise (special characters, numbers)
- To reduce vocabulary size
- To improve comparison accuracy
- To focus on meaningful content

---

## 5. Algorithm & Logic Questions

### Q41: What is Cosine Similarity?
**Answer:** Cosine similarity measures the cosine of the angle between two vectors. It determines how similar two texts are based on word frequency.

**Formula:** 
```
Cosine Similarity = (A · B) / (||A|| × ||B||)
```

**Range:** 0 to 1 (0 = no similarity, 1 = identical)

**Example from my code:**
```python
def cosine_similarity(self, text1_tokens, text2_tokens):
    vec1 = Counter(text1_tokens)
    vec2 = Counter(text2_tokens)
    
    dot_product = sum(vec1[word] * vec2[word] for word in vec1 if word in vec2)
    magnitude1 = sqrt(sum(val**2 for val in vec1.values()))
    magnitude2 = sqrt(sum(val**2 for val in vec2.values()))
    
    return dot_product / (magnitude1 * magnitude2)
```

### Q42: What is Jaccard Similarity?
**Answer:** Jaccard similarity measures similarity between two sets by dividing the intersection by the union.

**Formula:**
```
Jaccard = |A ∩ B| / |A ∪ B|
```

**Example:**
- Text1 tokens: {machine, learning, ai}
- Text2 tokens: {machine, intelligence, computer}
- Intersection: {machine} = 1
- Union: {machine, learning, ai, intelligence, computer} = 5
- Jaccard = 1/5 = 0.20 (20%)

### Q43: What is Sequence Matching?
**Answer:** Sequence matching finds the longest contiguous matching subsequence between two texts. It's useful for detecting copied phrases.

**Code:**
```python
from difflib import SequenceMatcher
matcher = SequenceMatcher(None, text1, text2)
similarity = matcher.ratio()  # Returns 0 to 1
```

### Q44: What are N-grams?
**Answer:** N-grams are contiguous sequences of N items from text.

**Examples for "machine learning is great":**
- Unigrams (1-gram): ['machine', 'learning', 'is', 'great']
- Bigrams (2-gram): ['machine learning', 'learning is', 'is great']
- Trigrams (3-gram): ['machine learning is', 'learning is great']

### Q45: How does your system calculate the overall similarity score?
**Answer:** I use a **weighted average** of multiple metrics:

```python
overall_score = (
    cosine_similarity * 0.25 +      # 25% weight
    jaccard_similarity * 0.15 +     # 15% weight
    sequence_similarity * 0.25 +    # 25% weight
    semantic_similarity * 0.35      # 35% weight
)
```

Semantic similarity has the highest weight because it captures meaning-based comparison.

### Q46: What is Semantic Similarity?
**Answer:** Semantic similarity measures how similar two texts are in **meaning**, not just words. For example:
- "car" and "automobile" are semantically similar
- "happy" and "joyful" are semantically similar

My system combines processed tokens (stemmed words) and n-gram analysis to capture semantic similarity.

### Q47: How do you detect paraphrased content?
**Answer:**
1. **Preprocessing:** Remove stop words and apply stemming to get root words
2. **Semantic Analysis:** Compare the meaning using processed tokens
3. **Multiple Metrics:** Use various similarity measures
4. **Weighted Scoring:** Combine all metrics with appropriate weights

This approach catches cases where words are changed but meaning remains same.

### Q48: How do you highlight plagiarized content?
**Answer:** I compare each sentence of input with reference sentences:
- **High similarity (>60%):** Highlighted in RED
- **Moderate similarity (36-60%):** Highlighted in YELLOW
- **Low similarity (<36%):** Highlighted in GREEN (original)

```python
if similarity >= 0.6:
    return f'<span class="highlight-high">{sentence}</span>'
elif similarity >= 0.36:
    return f'<span class="highlight-medium">{sentence}</span>'
else:
    return f'<span class="highlight-low">{sentence}</span>'
```

---

## 6. Database & Storage Questions

### Q49: Does your project use a database?
**Answer:** No, my project doesn't use an external database. The reference documents are stored in Python lists within the application. This makes it lightweight and easy to deploy.

### Q50: How are reference documents stored?
**Answer:** Reference documents are stored as a list of dictionaries in `app.py`:

```python
REFERENCE_DOCUMENTS = [
    {
        "id": 1,
        "title": "Introduction to Machine Learning",
        "content": "Machine learning is a subset..."
    },
    # More documents...
]
```

### Q51: Can users add their own reference documents?
**Answer:** Yes, users can paste custom reference text in the "Custom Reference Text" field. The system will compare against both built-in references and the custom text.

### Q52: If you were to add a database, which one would you choose?
**Answer:** For this project, I would choose:
- **SQLite:** For simple, file-based storage
- **MongoDB:** For storing large text documents (NoSQL)
- **PostgreSQL:** For production-level deployment

---

## 7. Frontend Questions (HTML/CSS/JS)

### Q53: What is HTML?
**Answer:** HTML (HyperText Markup Language) is the standard markup language for creating web pages. It defines the structure and content of a webpage.

### Q54: What is CSS?
**Answer:** CSS (Cascading Style Sheets) is used to style and layout web pages. It controls colors, fonts, spacing, and positioning.

### Q55: What is JavaScript?
**Answer:** JavaScript is a programming language that makes web pages interactive. It runs in the browser and handles user actions like button clicks.

### Q56: How does the frontend communicate with the backend?
**Answer:** Using **AJAX (Asynchronous JavaScript and XML)** with the Fetch API:

```javascript
const response = await fetch('/check', {
    method: 'POST',
    body: formData
});
const data = await response.json();
```

This sends form data to Flask without refreshing the page.

### Q57: What is JSON?
**Answer:** JSON (JavaScript Object Notation) is a lightweight data format for exchanging data between frontend and backend.

**Example:**
```json
{
    "success": true,
    "similarity_score": 75.5,
    "status": "High Plagiarism Detected"
}
```

### Q58: What CSS features did you use?
**Answer:**
- **Flexbox:** For layout and alignment
- **CSS Grid:** For responsive card layouts
- **CSS Variables:** For consistent colors
- **Transitions:** For smooth animations
- **Media Queries:** For responsive design

### Q59: How did you make the site responsive?
**Answer:** Using CSS media queries:

```css
@media (max-width: 768px) {
    .score-card {
        flex-direction: column;
    }
}
```

This changes layout for smaller screens.

### Q60: How does the circular progress bar work?
**Answer:** Using SVG (Scalable Vector Graphics) with `stroke-dasharray` and `stroke-dashoffset`:

```javascript
const circumference = 2 * Math.PI * 45;  // Circle circumference
const offset = circumference - (score / 100) * circumference;
scoreProgress.style.strokeDashoffset = offset;
```

---

## 8. Module-wise Questions

### Q61: Explain the User Interface Module.
**Answer:** 
- Provides HTML form for text input
- Has two text areas: one for input text, one for optional reference
- Displays results with similarity score and highlighting
- Built with HTML, CSS, and JavaScript
- Responsive design for all devices

### Q62: Explain the Text Preprocessing Module.
**Answer:** Located in `utils/preprocessor.py`, it:
1. **Cleans text:** Removes special characters, converts to lowercase
2. **Tokenizes:** Breaks text into words
3. **Removes stop words:** Filters out common words
4. **Stems/Lemmatizes:** Reduces words to root form

### Q63: Explain the Feature Extraction Module.
**Answer:** Part of `utils/similarity.py`, it:
1. Creates word frequency vectors
2. Generates n-grams for phrase matching
3. Extracts meaningful features for comparison
4. Prepares data for similarity calculation

### Q64: Explain the Similarity Detection Module.
**Answer:** Located in `utils/similarity.py`, it:
1. Calculates multiple similarity metrics
2. Combines scores with weighted average
3. Identifies matching phrases
4. Generates highlighted output

---

## 9. Technical Deep Dive Questions

### Q65: Walk through the complete flow when a user submits text.
**Answer:**

1. **User submits text** → JavaScript captures form data
2. **AJAX request** → Sends POST request to `/check` endpoint
3. **Flask receives request** → Extracts text from form
4. **Preprocessing:**
   - Clean text (lowercase, remove special chars)
   - Tokenize (split into words)
   - Remove stop words
   - Apply stemming
5. **Similarity Analysis:**
   - Compare with each reference document
   - Calculate cosine, Jaccard, sequence similarity
   - Compute weighted overall score
6. **Generate Results:**
   - Find matching phrases
   - Create highlighted text
   - Determine plagiarism status
7. **Return JSON response** → Frontend displays results

### Q66: What is the `try-except` block used for?
**Answer:** It handles errors gracefully without crashing the application.

```python
try:
    # Code that might cause error
    result = process_text(input_text)
except Exception as e:
    # Handle the error
    return jsonify({'error': str(e)})
```

### Q67: What is Regular Expression (regex)?
**Answer:** Regex is a pattern-matching syntax for text processing.

**Example from my code:**
```python
import re
# Remove all non-alphabetic characters
text = re.sub(r'[^a-zA-Z\s]', ' ', text)
```
- `[^a-zA-Z\s]` means "anything that is NOT a letter or space"

### Q68: What is the `Counter` class?
**Answer:** Counter is a Python class that counts occurrences of items in a list.

```python
from collections import Counter
words = ['apple', 'banana', 'apple', 'cherry', 'apple']
count = Counter(words)
# Output: Counter({'apple': 3, 'banana': 1, 'cherry': 1})
```

### Q69: What is `request.form.get()`?
**Answer:** It safely retrieves form data with a default value if key doesn't exist.

```python
# If 'text' doesn't exist, returns empty string
input_text = request.form.get('text', '')
```

### Q70: What does `if __name__ == '__main__':` mean?
**Answer:** This checks if the script is run directly (not imported). Code inside only runs when you execute `python app.py` directly.

```python
if __name__ == '__main__':
    app.run(debug=True)  # Only runs when script is executed directly
```

---

## 10. Comparison & Future Scope

### Q71: Compare your project with Turnitin.
**Answer:**

| Feature | My Project | Turnitin |
|---------|-----------|----------|
| Cost | Free/Open Source | Paid subscription |
| Database | Small local references | Massive online database |
| Paraphrase Detection | Yes (NLP-based) | Limited |
| Internet Required | No (offline capable) | Yes |
| Customization | Fully customizable | Limited |
| Scale | Small to medium | Enterprise level |

### Q72: What are the limitations of your project?
**Answer:**
1. Limited reference document database
2. No connection to online sources/internet
3. May not detect highly creative paraphrasing
4. No support for images or PDFs
5. Single language support (English only)

### Q73: What improvements can be made in the future?
**Answer:**
1. **Add database:** Store more reference documents
2. **Web scraping:** Compare against online sources
3. **Machine Learning:** Use ML models for better semantic analysis
4. **Multi-language support:** Detect plagiarism in Tamil, Hindi, etc.
5. **File upload:** Support PDF, DOCX file uploads
6. **User accounts:** Save history of checks
7. **API integration:** Connect with Google Scholar, academic databases
8. **Advanced NLP:** Use Word2Vec, BERT for better semantic understanding

### Q74: How would you implement Machine Learning in this project?
**Answer:**
- Use **Word2Vec** or **BERT** embeddings for semantic similarity
- Train a classifier to detect plagiarism patterns
- Use **Sentence Transformers** for better sentence-level comparison
- Implement document clustering for large-scale comparison

### Q75: Can this project be deployed online?
**Answer:** Yes, it can be deployed on:
- **Heroku:** Free tier available
- **PythonAnywhere:** Good for Python apps
- **AWS/Azure/GCP:** For production use
- **Render:** Easy deployment

---

## 11. Practical Demonstration Tips

### Before the Viva:

1. **Test the application** multiple times
2. **Prepare sample texts** for demonstration
3. **Know the file structure** and purpose of each file
4. **Practice explaining** the flow diagram
5. **Be ready to show code** and explain specific parts

### Sample Demo Texts:

**High Similarity (copy this to show high plagiarism):**
```
Machine learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed. It focuses on developing computer programs that can access data and use it to learn for themselves.
```

**Paraphrased (to show semantic detection):**
```
ML is a branch of AI that allows computer systems to learn and get better through experience, without direct programming. It works on creating programs that can access information and learn independently.
```

**Original (to show low similarity):**
```
The Taj Mahal is a beautiful white marble monument located in Agra, India. It was built by Emperor Shah Jahan in memory of his wife Mumtaz Mahal and is considered one of the Seven Wonders of the World.
```

### During the Viva:

1. **Start with project overview** - explain the problem and solution
2. **Show live demo** - demonstrate with sample texts
3. **Explain the technology stack** - Python, Flask, NLTK
4. **Walk through the code flow** - preprocessing to results
5. **Discuss future improvements** - shows understanding

### Common Follow-up Questions:

- "Show me where you implemented [feature]"
- "Explain this function"
- "What happens if user enters empty text?"
- "How do you handle errors?"
- "Can you add [new feature]?"

---

## Quick Reference Card

### Key Technologies:
- **Python** - Backend programming
- **Flask** - Web framework
- **NLTK** - NLP library
- **HTML/CSS/JS** - Frontend

### Key NLP Concepts:
- **Tokenization** - Breaking text into words
- **Stop words** - Common words removed
- **Stemming** - Reducing to root form
- **Lemmatization** - Dictionary form

### Key Algorithms:
- **Cosine Similarity** - Vector-based comparison
- **Jaccard Similarity** - Set-based comparison
- **Sequence Matching** - Phrase detection
- **Semantic Similarity** - Meaning-based comparison

### Important Files:
- `app.py` - Main Flask application
- `utils/preprocessor.py` - Text preprocessing
- `utils/similarity.py` - Similarity algorithms
- `templates/` - HTML files
- `static/` - CSS and JavaScript

---

## All the Best for Your Viva! 🎓

**Tips:**
- Stay confident
- If you don't know something, say "I will learn about it"
- Focus on what you implemented
- Show enthusiasm for the project

---

*Prepared for BCA Final Year Project Viva - Tamil Nadu, India*
