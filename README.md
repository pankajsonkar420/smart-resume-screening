Smart Resume Screening & Job Matching System

An AI-powered resume screening and job matching application built with Python, Streamlit, and Groq. The system analyzes a candidate's resume against a job description, calculates a matching score, identifies matched and missing skills, evaluates experience, and generates an AI-powered recruiter analysis.

🚀 Features

- 📄 Upload and analyze PDF resumes
- 📝 Paste a job description
- 🧠 Extract relevant skills from resumes and job descriptions
- ✅ Identify matched skills
- ❌ Identify missing skills
- 💼 Analyze candidate experience
- 📊 Calculate:
  - Skill Match Score
  - Semantic Match Score
  - Final Candidate Score
- 🤖 Generate AI Recruiter Analysis using Groq
- 📋 Provide:
  - Profile Summary
  - Candidate Strengths
  - Missing Skills
  - Hiring Recommendation
- 🌐 Streamlit-based web interface
- 🔐 Secure API-key handling through environment variables/Streamlit Secrets

🛠️ Tech Stack

- Python
- Streamlit
- Groq API
- PDF text extraction
- Natural Language Processing
- Git & GitHub

📁 Project Structure

smart-resume-screening/
│
├── app.py
├── ai_matcher.py
├── candidate_score.py
├── genai_analyzer.py
├── job_matcher.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md

«".env", "venv/", and Python cache files should not be committed to GitHub.»

⚙️ How It Works

The application follows a simple screening pipeline:

Resume PDF
    ↓
Resume Text Extraction
    ↓
Skill & Experience Analysis
    ↓
Job Description Analysis
    ↓
Skill Matching + Semantic Matching
    ↓
Final Candidate Score
    ↓
Groq AI Recruiter Analysis
    ↓
Hiring Recommendation

📊 Matching Results

The application produces three major scoring metrics:

Skill Match

Measures how many relevant job requirements are supported by the candidate's resume.

Semantic Match

Evaluates the overall similarity between the resume and job description.

Final Score

Combines the matching signals into an overall candidate score out of 100.

The application also displays:

- Matched Skills
- Missing Skills
- Experience
- AI Recruiter Analysis

🤖 AI Recruiter Analysis

The Groq-powered analysis provides:

1. Profile Summary

A concise overview of the candidate's background and relevance to the role.

2. Strengths

Skills, experience, and qualities that support the candidate's application.

3. Missing Skills

Important requirements from the job description that are not sufficiently demonstrated in the resume.

4. Hiring Recommendation

An AI-generated recommendation based on the available resume and job-description evidence.

«AI-generated recommendations should be treated as decision-support information, not as a replacement for human hiring judgment.»

🔑 Environment Variables

For local development, create a ".env" file in the project root:

GROQ_API_KEY=your_groq_api_key

Never commit your actual API key to GitHub.

The ".env" file should be included in ".gitignore".

💻 Local Installation

1. Clone the repository

git clone https://github.com/YOUR_USERNAME/smart-resume-screening.git
cd smart-resume-screening

Replace "YOUR_USERNAME" with your GitHub username.

2. Create a virtual environment

Windows:

python -m venv venv

3. Activate the virtual environment

.\venv\Scripts\Activate.ps1

4. Install dependencies

pip install -r requirements.txt

5. Configure the Groq API key

Create ".env":

GROQ_API_KEY=your_groq_api_key

6. Run the application

python -m streamlit run app.py

The application will open in your browser.

☁️ Streamlit Deployment

The application can be deployed using Streamlit Community Cloud.

General deployment settings:

Repository: YOUR_USERNAME/smart-resume-screening
Branch: main
Main file: app.py

For the deployed application, add the Groq API key through Streamlit's Secrets configuration instead of committing ".env" to the repository.

Example:

GROQ_API_KEY = "your_groq_api_key"

🔐 Security

- Never publish your Groq API key.
- Never commit ".env" to GitHub.
