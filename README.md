# 🤖 J.A.R.V.I.S. — Personal AI Assistant

**An intelligent productivity and accountability agent powered by Generative AI.**

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Gemini](https://img.shields.io/badge/AI-Google%20Gemini-4285F4)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-FF4B4B)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57)
![Version](https://img.shields.io/badge/Version-1.0-green)

## 📌 Overview

J.A.R.V.I.S. is a personal AI-powered productivity and accountability assistant designed to help users track their daily activities, analyse productivity and make informed decisions about their personal and academic goals.

Unlike a conventional chatbot, JARVIS combines natural language understanding with database operations, persistent activity storage and data visualisation.

This project was developed as a hands-on exploration of Agentic AI, Large Language Models, API integration and Python application development.

## ✨ Key Features

- **AI-Powered Assistant:** Conversational interaction powered by Google's Gemini API.
- **Intelligent Habit Tracking:** Records multiple activities and their durations from natural language inputs.
- **Persistent Storage:** Stores activity records in a local SQLite database.
- **Productivity Dashboard:** Visualises time investment and activity distribution.
- **Personalised Recommendations:** Generates practical productivity suggestions and daily plans.
- **Habit History:** Displays previously recorded activities.
- **Data Export:** Supports downloading habit history as a CSV file.
- **Quick Commands:** Provides convenient access to productivity reports and planning.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core application development |
| Google Gemini API | LLM-powered intelligence |
| Streamlit | Interactive web interface |
| SQLite | Persistent data storage |
| Pandas | Data processing and analysis |
| Python-dotenv | Environment variable management |
| Git & GitHub | Version control |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User Input] --> B[Streamlit Interface]
    B --> C[Python Agent]
    C <--> D[Gemini API]
    C <--> E[SQLite Database]
    E --> F[Data Analysis]
    F --> G[Productivity Dashboard]
    C --> H[AI Response]
    H --> B
```

## 📂 Project Structure

```
Personal-J.A.R.V.I.S/
│
├── app.py              # Streamlit interface
├── agent.py            # AI agent logic
├── database.py         # Database operations
├── requirements.txt    # Project dependencies
├── .gitignore          # Git exclusions
├── README.md           # Project documentation
│
├── .env                # Local API configuration
└── habits.db           # Local activity database
```

The `.env` and database files are excluded from version control to protect sensitive information.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/adhyayan0409-web/Personal-J.A.R.V.I.S.git
cd Personal-J.A.R.V.I.S
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=your_supported_gemini_model
```

Obtain an API key from [Google AI Studio](https://aistudio.google.com/).

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open the application at:

http://localhost:8501

## 💬 Example Interaction

**User:**

> Today I studied Python for 45 minutes, exercised for 30 minutes and read a book for 20 minutes.

**JARVIS:**

Identifies the activities, records their durations and updates the productivity dashboard.

| Activity | Duration |
|---|---:|
| Python | 45 minutes |
| Exercise | 30 minutes |
| Reading | 20 minutes |
| Total | 95 minutes |

Users can subsequently request productivity analysis and personalised plans based on their recorded activities.

## 📸 Application Screenshots

Screenshots of the AI assistant, productivity dashboard and habit history will be added here.

## 🧠 Learning Outcomes

Through this project, I explored:

- Fundamentals of Agentic AI and LLM integration
- API communication and environment variables
- Natural language-driven application workflows
- Database operations and persistent storage
- Interactive frontend development
- Data analysis and visualisation
- Git and GitHub version control

## 🔮 Future Roadmap

- [x] Conversational AI assistant
- [x] Natural language habit tracking
- [x] Persistent database storage
- [x] Interactive productivity dashboard
- [x] Personalised productivity recommendations
- [ ] Daily goals and habit streaks
- [ ] Advanced productivity analytics
- [ ] Long-term personalised memory
- [ ] Voice input and spoken responses
- [ ] Google Calendar integration
- [ ] Computer vision and gesture recognition
- [ ] Autonomous task planning and execution

## 🔐 Security

API credentials are managed through environment variables. Local databases and sensitive configuration files are excluded from the Git repository.

## 👨‍💻 Developer

**Adhyayan Gupta**

Electronics and Communication Engineering  
Manipal Institute of Technology, Manipal

Interested in Artificial Intelligence, Agentic AI, engineering, research and building practical technology solutions.

[GitHub Profile](https://github.com/adhyayan0409-web)

---

**Project initiated as a learning-driven exploration of Agentic AI.**

**Version 1.0 — December 2026**
