# AI Handwriting Verification System

A Flask-based web application for verifying handwriting authenticity using AI and machine learning techniques.

## Project Structure

```
AI_HANDWRITING_VERIFICATION/
├── app.py                     # Flask Application
├── config.py                  # Configuration
├── requirements.txt           # Project Dependencies
├── database/
│   ├── db.py
│   └── schema.sql
├── uploads/
│   ├── reference/
│   └── assignments/
├── temp/
├── models/
│   ├── handwriting_model.py
│   └── scorer.py
├── ai/
│   ├── pdf_converter.py
│   ├── preprocess.py
│   ├── feature_extractor.py
│   ├── handwriting_compare.py
│   ├── fraud_detector.py
│   └── report_generator.py
├── routes/
│   ├── upload_reference.py
│   ├── upload_assignment.py
│   └── verify.py
├── templates/
│   ├── index.html
│   └── result.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
└── README.md
```

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Initialize the database:
```bash
python database/db.py
```

3. Run the application:
```bash
python app.py
```

## Features

- Upload reference handwriting samples
- Upload assignment handwriting for verification
- AI-powered handwriting comparison
- Fraud detection
- Detailed verification reports

## Technology Stack

- Flask (Web Framework)
- Python (Backend)
- Machine Learning (Verification)
- SQLite/SQL (Database)
