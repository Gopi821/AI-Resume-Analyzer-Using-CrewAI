# 📄 AI-Resume-Analyzer-Using-CrewAI

An AI-powered Resume Analyzer that evaluates candidate resumes against job descriptions using **CrewAI, Google Gemini, Python, and Streamlit**.

## 🚀 Project Overview

AI Resume Analyzer helps job seekers understand how well their resumes match specific job opportunities.

Users can upload their PDF resumes, enter a job description, and receive AI-generated insights about their skills, qualifications, and areas for improvement.

## ✨ Features

- 📄 Upload resumes in PDF format.
- 📝 Extract resume text automatically.
- 🤖 AI-powered resume analysis using Google Gemini.
- 🎯 Compare resume skills with job requirements.
- 🔍 Identify matching and missing skills.
- 💡 Generate resume improvement suggestions.
- 🌐 Interactive web interface using Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| CrewAI | AI agent orchestration |
| Google Gemini | Large Language Model |
| Streamlit | Frontend development |
| PyPDF | PDF text extraction |
| Python-dotenv | Environment variable management |

## 📁 Project Structure

```text
AI-Resume-Analyzer/
│
├── agents/
│   ├── __init__.py
│   └── resume_agent.py
│
├── tasks/
│   ├── __init__.py
│   └── resume_task.py
│
├── tools/
│   ├── __init__.py
│   └── pdf_reader.py
│
├── data/
├── outputs/
│
├── app.py
├── main.py
├── crew.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API Key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 6. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 📊 Analysis Results

The application is designed to provide:

- Candidate technical skills
- Education and project details
- Matching skills
- Missing or weak skills
- Job suitability assessment
- Resume improvement recommendations

## 🔮 Future Enhancements

- Resume and job compatibility score.
- Multiple AI agents for detailed analysis.
- ATS-friendly resume evaluation.
- Downloadable PDF analysis reports.
- Support for multiple job descriptions.
- Improved dashboard and visualizations.

## 👨‍💻 Author

**Gopi Reddy**

Aspiring Data Scientist | AI/ML Enthusiast | Generative AI Learner

Interested in Python, Machine Learning, Generative AI, and Agentic AI.

---

⭐ If you find this project useful, consider giving it a star!
