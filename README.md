---
title: AI Resume Analyzer
emoji: 📄
colorFrom: blue
colorTo: indigo
sdk: streamlit
sdk_version: "1.49.0"
app_file: app.py
pinned: false
---


# AI Resume Analyzer

An AI-powered Resume Analyzer built with **Python** and **Streamlit** that evaluates resumes, extracts candidate information, predicts career fields, calculates ATS compatibility with job descriptions, generates resume quality scores, and provides personalized improvement suggestions.

>  Live Demo: *(https://huggingface.co/spaces/sushant72/ai-resume-analyzer)*
>
> GitHub Repository: *(https://github.com/sushant522/AI-Resume-Analyzer)*

---

##  Features

- Upload PDF resumes
- Extract candidate details
  - Name
  - Email
  - Phone Number
  - Resume Pages
-  Extract technical skills automatically
-  Predict candidate's career field
-  ATS Match Score using TF-IDF & Cosine Similarity with Given Job-discription
-  Skill Coverage Analysis
-  Missing Skill Detection
-  Resume Quality Score (0–100)
-  Personalized Resume Improvement Suggestions
-  Interactive Dashboard
-  Store analysis history in SQLite database
-  Admin Dashboard
-  Export user data as CSV

---
# Tech Stack

## Frontend 
- Streamlit

## Backend
- Python

## Database
- SQLite

## Libraries
- pdfplumber
- pandas
- scikit-learn
- plotly
- Pillow
- nltk
- streamlit-tags

---

# Project Structure

```
AI-Resume-Analyzer/
│
--> app.py                 # Main Streamlit Application
--> parser.py              # Resume Parsing
--> ats.py                 # ATS Matching Logic
--> resume_score.py        # Resume Quality Score
--> database.py            # SQLite Database
--> pdf_utils.py           # PDF Preview
--> skills.csv             # Skills Dataset
--> logo.png               # Application Logo
--> requirements.txt
--> README.md
```
---
# How It Works

## Step 1
Upload a PDF Resume.

## Step 2
Paste the Job Description.(Optional)

## Step 3
The application performs:
- Resume Parsing
- Candidate Information Extraction
- Skill Detection
- ATS Matching
- Resume Quality Scoring
- Career Field Prediction
- Missing Skill Detection

## Step 4

Displays:
- Resume Score
- ATS Score
- Skill Coverage
- Missing Skills
- Suggested Skills
- AI Feedback

---
# AI Techniques Used

This project combines Natural Language Processing (NLP) and Information Retrieval techniques.
- TF-IDF Vectorization
- Cosine Similarity
- Regular Expressions
- Keyword Matching
- Rule-Based Resume Scoring
- Skill Extraction
- Career Field Prediction

---

# Resume Analysis Includes
- Candidate Details
- Resume Page Count
- Skill Extraction
- ATS Compatibility
- Resume Quality Score
- Missing Skills
- Recommended Skills
- Career Field Prediction

---
# Database

SQLite is used to store:
- Candidate Name
- Email
- Resume Score
- ATS Analysis Timestamp
- Resume Pages
- Predicted Field
- Candidate Level
- Extracted Skills
- Recommended Skills

---
# Admin Dashboard
Admin users can:
- View Resume Analysis History
- Download CSV Reports
- Visualize Candidate Field Distribution
- Analyze Stored Resume Data


# Screenshots
- Home Page
![Home](home.png)
- Resume Upload
![Upload_resume](upload_resume.png)
- ATS Analysis
![ATS_analysis](ats_analysis.png)
- Resume Score
![Score](score.png)
- Admin Dashboard
![Admin](admin.png)

---
# 🔮 Future Improvements
- DOCX Resume Support
- AI-powered Resume Suggestions using LLMs
- Resume Grammar Analysis
- Multi-language Resume Support
- Cloud Database Integration
- Authentication System

---
# Learning Outcomes
This project helped in learning:
- Python Programming
- Streamlit Development
- SQLite Database
- PDF Parsing
- Natural Language Processing
- TF-IDF
- Cosine Similarity
- Git & GitHub
- Hugging Face Deployment

---

# Developer

**Sushant Kumar**

LinkedIn: *(https://www.linkedin.com/in/sushant-mandal-3988b127a)*
GitHub: *(https://github.com/sushant522)*

---
# 📜 License

This project is developed for educational and portfolio purposes.
Feel free to fork, improve, and learn from it.

---
