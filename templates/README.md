# 🎯 AI Mock Interview Platform

An AI-powered mock interview platform built with Flask and Google Gemini that helps users practice technical interviews by analyzing resumes, generating interview questions, evaluating answers, and providing detailed feedback.

## 🚀 Features

* 📄 Resume Upload (PDF)
* 🤖 AI-generated interview questions using Google Gemini
* 📝 AI-based answer evaluation
* 📊 Technical, Communication & Problem Solving scores
* 📈 Dashboard with interview statistics
* 📜 Interview history
* 📄 Downloadable PDF interview report
* 💾 SQLite database integration

## 🛠️ Tech Stack

* Python
* Flask
* Google Gemini API
* SQLite
* HTML
* CSS
* Bootstrap
* ReportLab
* PyPDF2

## 📂 Project Structure

```
AI-Mock-Interview/
│── app.py
│── database.py
│── pdf_report.py
│── requirements.txt
│── README.md
│── templates/
│── utils/
│── uploads/
│── reports/
```

## ⚙️ Installation

```bash
git clone https://github.com/suhani-mewada/AI-Mock-Interview-Platform.git

cd AI-Mock-Interview-Platform

pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
GEMINI_API_KEY=YOUR_API_KEY
```

Run the application:

```bash
python app.py
```

Open:

```
http://127.0.0.1:5000
```

## 📌 Future Enhancements

* User Authentication
* Voice-based Interview
* Webcam Interview
* AI Resume Suggestions
* Leaderboard
* Cloud Database

## 👩‍💻 Author

**Sona Mewada**

Frontend & Backend Developer

Made with ❤️ using Flask and Google Gemini.
