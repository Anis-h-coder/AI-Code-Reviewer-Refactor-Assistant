# 🚀 AI Code Reviewer & Refactor Assistant

An AI-powered Python code analysis and refactoring platform built using Streamlit, static analysis, security scanning, and LLM-based transformation.

This tool analyzes Python code, calculates a quality score, detects bugs, performs intelligent refactoring, validates syntax, and visually compares changes.

---

## 🔥 Features

### 📊 Code Health Dashboard

* Static analysis using Python AST
* Maintainability calculation
* Average complexity detection
* Security issue scanning
* Before vs After score comparison

### 🐞 AI Bug Detection

* Logical issue detection
* Redundant code identification
* Code smell reporting
* Suggested improvements

### 🤖 AI Refactor Engine

* Intelligent code restructuring
* Naming improvements
* Complexity reduction
* Syntax validation
* Automatic syntax auto-fix (if invalid)
* Code formatting using Black

### 🧠 AI Explanation

* Detailed explanation of refactoring decisions
* Improvement summary

### 🔄 Side-by-Side Comparison

* Original vs Refactored code view

### 🎨 Colored Diff Viewer

* Green = Added lines
* Red = Removed lines
* Styled difference blocks

### 🔐 Authentication

* Login system
* Session-based access
* Scan history tracking

### 📈 Scan Analytics

* Total scans
* Average score improvement
* Recent scan history

---

## 🛠️ Tech Stack

* Python
* Streamlit
* AST (Static Analysis)
* Custom Security Scanner
* LLM Integration (Ollama / phi3)
* Black Formatter
* difflib
* Streamlit session_state

---

## 📂 Project Structure

```
AI-Code-Reviewer/
│
├── app.py
├── auth.py
├── formatter.py
├── requirements.txt
│
├── core/
│   ├── static_analyzer.py
│   ├── security_scanner.py
│   ├── scoring_engine.py
    ├── diff_engine.py
│
├── services/
│   └── llm_service.py
│
├── assets/
│   └── styles.css
│
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```
git clone https://github.com/Anis-h-coder/AI-Code-Reviewer-Refactor-Assistant
cd AI-Code-Reviewer-Refactor-Assistant
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the application

```
streamlit run app.py
```

---

## 🔐 Default Login

Username: admin
Password: admin123

---

## 📊 Scoring Logic

Score is calculated based on:

* Code complexity
* Maintainability
* Security issue count
* Overall code quality metrics

Refactored code is automatically re-analyzed to compare improvement.

---


## 📜 License

MIT License

