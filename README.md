# 🤖 AI Mock Interview Platform

An AI-powered mock interview platform that helps users prepare for technical interviews through personalized AI-generated questions, intelligent answer evaluation, resume analysis, and detailed performance reports.

Built using **Python, Flask, SQLite, and Google Gemini API**, the platform provides a complete interview experience with user authentication, interview history, and downloadable reports.

---

## 🚀 Features

* 🔐 Secure User Authentication (Register/Login)
* 📄 Resume Upload and Parsing (PDF)
* 🤖 AI-Based Resume Analysis
* 💡 Personalized Interview Question Generation
* 📝 Interactive Interview Interface
* ✅ AI-Powered Answer Evaluation
* 📊 Detailed Feedback and Performance Scoring
* 📈 User Dashboard with Interview Statistics
* 🏆 Best Score, Average Score & Total Interviews
* 🕒 Recent Interview History
* 📄 PDF Report Generation
* 💾 SQLite Database Integration
* 🔒 Environment Variable Support (.env)

---

## 🛠️ Tech Stack

**Backend**

* Python
* Flask

**Frontend**

* HTML5
* CSS3
* JavaScript

**Database**

* SQLite

**Artificial Intelligence**

* Google Gemini API

**Libraries**

* python-dotenv
* PyPDF2 / PDF parser
* ReportLab (PDF Reports)

---

## 📂 Project Structure

```text
AI-Mock-Interview/
│
├── app.py
├── auth.py
├── auth_utils.py
├── database.py
├── pdf_report.py
├── templates/
├── uploads/
├── reports/
├── utils/
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone <repository-url>
cd AI-Mock-Interview
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure environment variables

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

### Run the application

```bash
python app.py
```

---

## 🎯 Workflow

1. Register/Login
2. Upload Resume
3. Resume Analysis
4. AI Generates Interview Questions
5. User Answers Questions
6. AI Evaluates Responses
7. Dashboard & Performance Analysis
8. Download PDF Report

---

## 📸 Screenshots

> Add screenshots here after deployment.

* Home Page
* Login Page
* Dashboard
* Interview Page
* Performance Report
* PDF Report

---

## 🚀 Future Improvements

* Voice-Based Interview
* Webcam Interview
* Email Report
* Multi-language Support
* AI Follow-up Questions
* Cloud Database
* Admin Dashboard

---

## 👨‍💻 Author

**Suhani Mewada**

If you found this project useful, consider giving it a ⭐ on GitHub.
