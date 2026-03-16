# 🤖 AI Research Assistant using CrewAI

This repository contains a full end-to-end Generative AI project utilizing **CrewAI** to orchestrate multiple AI agents. It uses Google's Gemini LLM to autonomously research, write, and review content based on a user-provided topic. 

The application is wrapped in a beautiful, easy-to-use **Streamlit** user interface.

## 🚀 Features

*   **Multi-Agent System**: Utilizes 3 distinct AI agents (Researcher, Writer, Reviewer).
*   **Automated Research Pipeline**: Takes a single topic prompt and outputs a highly polished, structured markdown report.
*   **Streamlit Web UI**: Beginner-friendly and interactive web interface.
*   **Powered by Gemini**: Fast and intelligent processing using Google's generative models via Litellm.

## 📁 System Architecture

1.  **Streamlit Interface (`app.py`)**: Captures user input and kicks off the process.
2.  **Agents (`agents.py`)**: Defines the roles, backstories, and LLM configuration for the three AI workers.
3.  **Tasks (`tasks.py`)**: Outlines specific, actionable instructions for each agent.
4.  **Crew (`crew.py`)**: Manages sequential execution of agents and tasks.

## 🛠️ Setup Instructions

### Prerequisites
* Python 3.10+
* A valid Google Gemini API Key.

### 1. Clone the repository
```bash
git clone <your-repository-url>
cd crew-ai-agent
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Add API Key
Create a `.env` file in the root directory and add your Gemini API key:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 4. Run the Application
Start the Streamlit web server:
```bash
streamlit run app.py
```
Open your browser to `http://localhost:8501`.

## 📝 Example
1. Enter a topic: "The Future of Quantum Computing in Healthcare".
2. Click "Generate Report".
3. The crew will sequentially research, draft, and polish an engaging tech blog post, directly presented formatting in Markdown on the screen!

---
*Created as an end-to-end Learning Project for AI Engineering.*
