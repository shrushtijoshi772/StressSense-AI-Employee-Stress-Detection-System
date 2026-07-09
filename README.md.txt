# 🧠 StressSense AI: Employee Stress Detection System

## 📖 Project Overview

StressSense AI is a Machine Learning-based web application designed to detect employee stress levels from text messages. The system analyzes employee input, predicts the stress level using a trained Machine Learning model, and provides an AI-generated analysis report, recommendations, and stress visualization to help organizations monitor employee well-being.

---

## 🎯 Objectives

* Detect employee stress using Machine Learning.
* Classify stress levels as **Low**, **Medium**, or **High**.
* Provide AI-based recommendations.
* Display stress analytics through interactive charts.
* Maintain prediction records using SQLite.

---

## ✨ Features

* Splash Screen
* User Login Page
* Employee Dashboard
* Employee Information Form
* AI Stress Prediction
* AI Analysis Report
* AI Recommendation
* Stress Visualization Chart
* SQLite Database Integration
* Responsive User Interface

---

## 🛠️ Technologies Used

### Frontend

* HTML5
* CSS3
* Bootstrap 5
* JavaScript

### Backend

* Python
* Flask
* Flask-CORS

### Machine Learning

* Scikit-learn
* TF-IDF Vectorizer
* Logistic Regression

### Database

* SQLite

---

## 📂 Project Structure

```text
StressSense-AI/
│
├── backend/
├── database/
├── dataset/
├── model/
├── static/
├── templates/
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

1. Clone the repository.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Run the Flask application:

```bash
python backend/app.py
```

4. Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 🤖 How It Works

1. User enters an employee message.
2. The message is processed using a TF-IDF Vectorizer.
3. A Logistic Regression model predicts the stress level.
4. The system generates:

   * Stress Level
   * Stress Score
   * Confidence
   * Mood
   * Risk Level
   * AI Summary
   * AI Recommendation
5. Results are displayed with a stress visualization chart.

---

## 📈 Future Enhancements

* Prediction History
* PDF Report Generation
* Email Notifications
* Admin Dashboard
* Real-time Employee Monitoring
* Cloud Deployment

---

## 👩‍💻 Developer

**Shrushti Joshi**

---

## 📜 License

This project is developed for educational and internship purposes.
