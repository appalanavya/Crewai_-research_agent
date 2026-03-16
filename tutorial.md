# AI Research Assistant using CrewAI - Step-by-Step Guide

Welcome to the beginner-friendly guide to building an AI Research Assistant using **CrewAI**. This guide covers everything you need to know, from the project explanation to instructions on how to put it on your resume!

---

### 1. Simple explanation of the project
Imagine having a team of AI employees working for you. You give them a topic, and they work together to research it, write a draft, and polish it into a final report. This project does exactly that!
We use three "Agents":
*   **Research Agent**: Scours the internet and knowledge bases for information.
*   **Writer Agent**: Takes the research and turns it into a structured, readable report.
*   **Reviewer Agent**: Checks the report for errors, tone, and clarity, producing the final version.

### 2. Technologies used
*   **Python**: The main programming language.
*   **CrewAI**: A framework for orchestrating role-playing autonomous AI agents.
*   **Google Gemini API**: The underlying brain (Large Language Model) powering our agents.
*   **Streamlit**: A tool to quickly build beautiful web apps for our AI (the user interface).

### 3. System architecture
1.  **User Interface (Streamlit)**: Collects the "topic" from the user.
2.  **CrewAI Engine**: 
    *   Initializes the Large Language Model (Gemini).
    *   Creates 3 Agents (Researcher, Writer, Reviewer).
    *   Assigns 3 Tasks (Researching, Writing, Reviewing).
    *   Executes the tasks sequentially (one after another).
3.  **Output**: Returns the final polished markdown report back to the Streamlit UI.

### 4. Project folder structure
```text
crew_ai_agent/
│
├── .env                  # Hidden file storing your API key
├── requirements.txt      # List of required Python libraries
├── agents.py             # Defines our 3 AI agents
├── tasks.py              # Defines the tasks assigned to the agents
├── crew.py               # Links agents & tasks together and runs them
├── app.py                # Optional: The Streamlit user interface
└── README.md             # Project documentation
```

### 5. Step-by-step environment setup
1.  **Install Python**: Ensure Python 3.10+ is installed on your computer.
2.  **Create a Folder**: Make a folder named `crew_ai_agent`.
3.  **Open Terminal**: Navigate to this folder in your terminal or command prompt.
4.  **Create a Virtual Environment** (Highly Recommended):
    ```bash
    python -m venv venv
    ```
5.  **Activate it**:
    *   Windows: `venv\Scripts\activate`
    *   Mac/Linux: `source venv/bin/activate`

### 6. Required Python libraries and pip install commands
Inside your project folder, create a file named `requirements.txt` with this text:
```text
crewai==0.83.0
streamlit
python-dotenv
litellm
```
Then, run this command in your terminal:
```bash
pip install -r requirements.txt
```

### 7. API key setup for LLM (OpenAI or Gemini)
We will use Google Gemini because it is fast and efficient.
1. Create a file named `.env` in your project folder.
2. Add your Gemini API key like this:
```env
GEMINI_API_KEY=your_actual_api_key_here
```
*(The `python-dotenv` library will automatically load this into your project later).*

### 8. Complete Python code for agents (`agents.py`)
Create `agents.py` and paste this code:
```python
import os
from crewai import Agent, LLM
from dotenv import load_dotenv

load_dotenv() # Loads the API key from .env

# Using Google Gemini model
llm = LLM(model="gemini/gemini-1.5-flash", api_key=os.environ.get("GEMINI_API_KEY"))

def create_research_agent():
    return Agent(
        role='Senior AI Research Analyst',
        goal='Uncover cutting-edge developments in {topic}',
        backstory="You work at a leading tech think tank and identify emerging trends.",
        verbose=True, llm=llm, allow_delegation=False
    )

def create_writer_agent():
    return Agent(
        role='Tech Content Strategist',
        goal='Craft compelling content on {topic}',
        backstory="You are a renowned Content Strategist that simplifies complex concepts.",
        verbose=True, llm=llm, allow_delegation=False
    )

def create_reviewer_agent():
    return Agent(
        role='Senior Content Editor',
        goal='Review and refine the report on {topic} for clarity, accuracy, and tone.',
        backstory="You are a meticulous editor with a sharp eye for detail.",
        verbose=True, llm=llm, allow_delegation=False
    )
```

### 9. CrewAI agent configuration
Notice how we gave each agent a **Role**, **Goal**, and **Backstory**.
*   **Role**: Defines *who* the agent is (e.g., "Senior Content Editor").
*   **Goal**: Defines *what* they are trying to achieve (e.g., "Review and refine the report").
*   **Backstory**: Gives the LLM context on *how* to behave and the tone to use.
*   **allow_delegation=False**: Prevents agents from passing tasks to each other, keeping our simple sequential pipeline intact.

### 10. Task definitions for each agent (`tasks.py`)
Create `tasks.py` and assign a task to each agent:
```python
from crewai import Task

def create_research_task(agent):
    return Task(
        description="Conduct a comprehensive analysis of {topic}.",
        expected_output='A 3-paragraph report on the latest trends.',
        agent=agent
    )

def create_write_task(agent):
    return Task(
        description="Develop an engaging structured report about {topic}.",
        expected_output='A full structured report formatted in markdown.',
        agent=agent
    )

def create_review_task(agent):
    return Task(
        description="Review the drafted report for logical flow and clarity.",
        expected_output='A final, polished version of the structured report.',
        agent=agent
    )
```

### 11. Crew setup code (`crew.py`)
Create `crew.py` to bundle agents and tasks:
```python
from crewai import Crew, Process
from agents import create_research_agent, create_writer_agent, create_reviewer_agent
from tasks import create_research_task, create_write_task, create_review_task

def run_research_crew(topic: str) -> str:
    # 1. Initialize Agents
    researcher = create_research_agent()
    writer = create_writer_agent()
    reviewer = create_reviewer_agent()

    # 2. Initialize Tasks
    research_task = create_research_task(researcher)
    write_task = create_write_task(writer)
    review_task = create_review_task(reviewer)

    # 3. Form the Crew
    project_crew = Crew(
        agents=[researcher, writer, reviewer],
        tasks=[research_task, write_task, review_task],
        process=Process.sequential,  # Run tasks one by one
        verbose=True
    )

    result = project_crew.kickoff(inputs={'topic': topic})
    return str(result)
```

### 12. Example input and output
*   **Input (Topic):** "The impact of AI in agriculture"
*   **Output (Report excerpt):** 
    > ### The AI Revolution in Agriculture
    > Artificial Intelligence is transforming modern farming...
    > **Key Trends:** Predictable crop yields, automated drone harvesting...
    > *(A fully formatted 4-paragraph markdown report)*

### 13. Instructions to run the project locally
If you want to run it without the Streamlit UI, you can add this block to the bottom of `crew.py` and run `python crew.py`:
```python
if __name__ == "__main__":
    topic = input("Enter a topic: ")
    print(run_research_crew(topic))
```

### 14. Optional Streamlit interface for user input
Create an `app.py` file to give your app a nice frontend web page:
```python
import streamlit as st
from crew import run_research_crew

st.title("🤖 AI Research Assistant")
topic = st.text_input("Enter a Research Topic:")

if st.button("Generate Report"):
    with st.spinner("Processing..."):
        result = run_research_crew(topic)
        st.success("Success!")
        st.markdown(result)
```
To run the web app, type this in your terminal:
```bash
streamlit run app.py
```

### 15. Example GitHub README file
*(I have created a `README.md` file in the project folder for exactly this! Please refer to the `README.md` file for an excellent, ready-to-copy GitHub repository front page).*

### 16. Resume project description (2–3 lines)
**AI Multi-Agent Research Assistant (Python, CrewAI, Gemini, Streamlit)**
*   Engineered a role-playing multi-agent AI framework to autonomously research, synthesize, and polish complex topics.
*   Integrated Google's Gemini LLM to execute structured, sequential tasks via CrewAI, returning comprehensive markdown reports.
*   Developed a user-friendly web interface using Streamlit to facilitate interactive AI deployments.
