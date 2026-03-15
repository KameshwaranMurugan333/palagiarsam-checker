# Context-Aware Plagiarism Detection for Paraphrased Content

A web-based plagiarism detection system that analyzes the **meaning and context** of text to detect similarities, including paraphrased content.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)
![NLTK](https://img.shields.io/badge/NLTK-3.8-orange.svg)

---

## 📋 Features

- **Semantic Analysis** - Detects plagiarism based on meaning, not just exact words
- **Multiple Similarity Metrics** - Cosine, Jaccard, Sequence, and Semantic similarity
- **Visual Highlighting** - Color-coded highlighting of plagiarized sections
- **Custom Reference Support** - Compare against built-in or custom reference texts
- **Responsive Design** - Works on desktop and mobile devices

---

## 🛠️ Prerequisites

Before running this project, make sure you have:

- **Python 3.8 or higher** installed
- **pip** (Python package installer)
- **Web browser** (Chrome, Firefox, Edge, etc.)

### Check Python Installation

```bash
python --version
```

If Python is not installed, download it from [python.org](https://www.python.org/downloads/)

---

## 🚀 Installation & Setup

### Step 1: Clone or Download the Project

```bash
# If using Git
git clone <repository-url>
cd plagiarism-detection

# Or simply copy the project folder to your system
```

### Step 2: Open Terminal/Command Prompt

Navigate to the project folder:

```bash
# Windows
cd C:\path\to\plagiarism-detection

# Linux/Mac
cd /path/to/plagiarism-detection
```

### Step 3: Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Flask (Web framework)
- NLTK (Natural Language Processing)
- Werkzeug (WSGI utilities)

### Step 5: Run the Application

```bash
python app.py
```

You should see output like:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### Step 6: Open in Browser

Open your web browser and go to:

```
http://127.0.0.1:5000
```

or

```
http://localhost:5000
```

---

## 📁 Project Structure

```
plagiarism-detection/
│
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── VIVA_PREPARATION.md         # Viva Q&A preparation
│
├── templates/                  # HTML templates
│   ├── index.html             # Main page
│   └── about.html             # About page
│
├── static/                     # Static files
│   ├── css/
│   │   └── style.css          # Stylesheet
│   └── js/
│       └── main.js            # JavaScript
│
└── utils/                      # Utility modules
    ├── __init__.py
    ├── preprocessor.py         # Text preprocessing (NLP)
    └── similarity.py           # Similarity algorithms
```

---

## 🖥️ Usage

### Basic Usage

1. Open the application in your browser
2. Paste or type the text you want to check in the first text area
3. (Optional) Paste a reference text in the second text area
4. Click **"Check for Plagiarism"**
5. View the results with similarity score and highlighted matches

### Understanding Results

| Score | Status | Meaning |
|-------|--------|---------|
| 70-100% | 🔴 High Plagiarism | Significant copied content detected |
| 40-69% | 🟡 Moderate Similarity | Some portions may need review |
| 0-39% | 🟢 Low Similarity | Likely original content |

---

## 🧪 Sample Test Texts

### High Similarity Test
```
Machine learning is a subset of artificial intelligence that enables systems 
to learn and improve from experience without being explicitly programmed. 
It focuses on developing computer programs that can access data and use it 
to learn for themselves.
```

### Moderate Similarity (Paraphrased)
```
ML is a branch of AI that allows computer systems to learn and get better 
through experience, without direct programming. It works on creating 
programs that can access information and learn independently.
```

### Low Similarity (Original)
```
The Taj Mahal is a beautiful white marble monument located in Agra, India. 
It was built by Emperor Shah Jahan in memory of his wife Mumtaz Mahal.
```

---

## 🔧 Troubleshooting

### Issue: "Module not found" error

**Solution:** Make sure you installed dependencies:
```bash
pip install -r requirements.txt
```

### Issue: "NLTK data not found" error

**Solution:** The app downloads NLTK data automatically, but you can manually download:
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
```

### Issue: Port 5000 already in use

**Solution:** Change the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change to 5001
```

### Issue: Application not accessible from other devices

**Solution:** The app runs on `0.0.0.0` by default. Access using your computer's IP:
```
http://YOUR_IP_ADDRESS:5000
```

Find your IP:
```bash
# Windows
ipconfig

# Linux/Mac
ifconfig
```

---

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| Flask | 3.0.0 | Web framework |
| NLTK | 3.8.1 | Natural Language Processing |
| Werkzeug | 3.0.1 | WSGI utilities |

---

## 🔌 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Home page |
| `/check` | POST | Submit text for plagiarism check |
| `/about` | GET | About page |
| `/api/references` | GET | Get list of reference documents |

---

## 💻 Technology Stack

- **Backend:** Python 3, Flask
- **Frontend:** HTML5, CSS3, JavaScript
- **NLP:** NLTK (Natural Language Toolkit)
- **Algorithms:** Cosine Similarity, Jaccard Index, Sequence Matching

---

## 👩‍💻 Project Information

| Field | Details |
|-------|---------|
| **Project** | Context-Aware Plagiarism Detection |
| **Student** | V. Visalakshi |
| **Roll No** | 23105247 |
| **Class** | B.C.A |
| **Guide** | Dr. V. Ragavendra |

---

## 📄 License

This project is created for educational purposes as part of BCA Final Year Project.

---

## 🤝 Support

If you encounter any issues:
1. Check the Troubleshooting section above
2. Ensure all dependencies are installed
3. Verify Python version (3.8+)

---

**Happy Plagiarism Detecting! 🔍**
