<p align="center">
  <img src="assets/banner.svg" width="100%" alt="Digital Mental Health Banner"/>
</p>

<h1 align="center">
  🧠 Digital Mental Health and Psychological Support System
</h1>

<p align="center">
  <b>AI-Powered Mental Wellness & Psychological Support Platform</b>
</p>
# 🧠 Digital Mental Health and Psychological Support System

<p align="center">
  <b>An AI-powered platform for mental wellness, emotional monitoring, and psychological support.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/React-JavaScript-blue?logo=react" />
  <img src="https://img.shields.io/badge/Flask-Backend-black?logo=flask" />
  <img src="https://img.shields.io/badge/MySQL-Database-orange?logo=mysql" />
  <img src="https://img.shields.io/badge/AI-Machine%20Learning-purple" />
  <img src="https://img.shields.io/badge/LLM-Ollama-white?logo=ollama" />
</p>

---

## 📌 Overview

The **Digital Mental Health and Psychological Support System** is an AI-powered web application designed to support individuals in monitoring their emotional well-being and accessing psychological support through intelligent technologies.

The platform integrates Artificial Intelligence, Machine Learning, Deep Learning, facial emotion analysis, and Large Language Models (LLMs) to provide a more interactive and personalized mental wellness experience.

It aims to make mental health support more accessible by combining mood tracking, AI-powered conversational assistance, emotional analysis, and wellness resources in a single platform.

## 🎯 Objectives

- Promote awareness of mental health and emotional well-being.
- Enable users to monitor their moods and emotional patterns.
- Provide AI-powered conversational support.
- Analyze facial expressions to identify potential emotional indicators.
- Offer accessible mental wellness resources.
- Integrate intelligent technologies into a unified psychological support platform.

## ✨ Key Features

### 1. 😊 Mood Tracker
- Allows users to record their daily moods.
- Helps monitor emotional patterns over time.
- Provides insights into mood variations.
- Encourages self-awareness and emotional reflection.

### 2. 🤖 AI-Powered Support Chat
- Interactive conversational support using Large Language Models.
- Integrates locally running LLMs through Ollama.
- Provides supportive responses to user queries.
- Designed to create an accessible and engaging support experience.

### 3. 🧠 Facial Emotion Analysis
- Uses DeepFace for facial analysis.
- Analyzes facial expressions to identify possible emotional indicators.
- Integrates AI-based emotion recognition into the platform.

### 4. 🌿 Wellness Resources
- Provides mental health awareness resources.
- Offers information related to stress management and emotional well-being.
- Encourages healthy lifestyle habits.

### 5. 🔐 User Authentication
- Provides user account management.
- Supports secure access to platform features.
- Uses backend and database integration for user-related information.

### 6. 🎙️ Intelligent Recognition
- Incorporates voice and fingerprint recognition capabilities as part of the system's intelligent interaction and authentication features.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Frontend | React.js, JavaScript, HTML, CSS |
| Backend | Python, Flask |
| Database | MySQL |
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Deep Learning | TensorFlow |
| Facial Analysis | DeepFace |
| Large Language Models | Ollama |
| AI Integration | LLM-based conversational support |
| Development Tools | VS Code, Git, GitHub |

---

## 🏗️ System Architecture

The system follows a client-server architecture.

```text
             USER
               |
               ▼
        React Frontend
               |
               ▼
         Flask Backend
               |
       ┌───────┼────────┐
       |       |        |
       ▼       ▼        ▼
     MySQL   AI/ML     Ollama
    Database Models     LLM
               |
        ┌──────┴──────┐
        |             |
        ▼             ▼
    DeepFace     TensorFlow
        |
        ▼
  Emotion Analysis
        |
        ▼
  User Support & Insights
```

## 📂 Project Structure

```text
Digital-Mental-Health-System/
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── components/
│   └── package.json
│
├── backend/
│   ├── app.py
│   ├── routes/
│   ├── models/
│   ├── database/
│   └── requirements.txt
│
├── AI_Models/
│   ├── emotion_detection/
│   ├── deepface/
│   └── chatbot/
│
├── database/
│   └── schema.sql
│
├── resources/
│
├── README.md
└── .gitignore
```

*Note: The directory structure above is a suggested representation. Adjust it according to your actual repository.*

---

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Digital-Mental-Health-System.git
```

### 2. Navigate to the Project Directory

```bash
cd Digital-Mental-Health-System
```

### 3. Backend Setup

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r backend/requirements.txt
```

Start the Flask backend using your configured application entry point.

```bash
python backend/app.py
```

### 4. Frontend Setup

Navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the React application:

```bash
npm start
```

### 5. Database Configuration

- Install and configure MySQL.
- Create the project database.
- Import the database schema.
- Configure database credentials in the backend environment variables.

### 6. Ollama Setup

Install Ollama and download a compatible language model.

```bash
ollama pull llama3
```

Start the Ollama service:

```bash
ollama serve
```

Make sure the backend is configured to communicate with the local Ollama server.

---

## 🔬 AI/ML Implementation

The project combines multiple intelligent technologies:

| AI Component | Purpose |
|---|---|
| DeepFace | Facial expression and emotion analysis |
| TensorFlow | Deep learning integration |
| Large Language Models | Conversational psychological support |
| Ollama | Local LLM execution |
| Machine Learning | Intelligent data processing and analysis |

---

## 🌟 Future Enhancements

- Advanced emotion recognition and analysis.
- Personalized wellness recommendations.
- Improved conversational intelligence.
- Real-time emotional pattern visualization.
- Multilingual psychological support.
- Enhanced data security and privacy mechanisms.
- Integration with professional mental health services.

---

## 🔒 Privacy and Responsible AI

Mental health information is sensitive. This project is designed as a supportive technology platform, not a diagnostic or treatment system.

- User information should be handled securely.
- Sensitive data should not be exposed publicly.
- AI-generated responses should not replace professional psychological care.
- Facial emotion predictions should not be treated as clinically reliable measurements of a person's mental state.

**Disclaimer:** This application is intended for mental wellness awareness and supportive interaction. It is not a substitute for professional medical advice, diagnosis, or treatment.

---

## 👩‍💻 Project Contributors

This project was developed collaboratively as an academic group project.

**Contributions include:**
- Frontend Development
- Backend Development
- AI/ML Model Integration
- Database Management
- System Integration

---

## 💡 Project Vision

Our vision is to leverage Artificial Intelligence to make mental wellness support more accessible, interactive, and technology-driven.

By combining AI-powered conversations, emotion analysis, and mood monitoring, we aim to create a digital environment that encourages emotional awareness and supports individuals in their mental wellness
