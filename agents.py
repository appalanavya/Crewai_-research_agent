import os
from crewai import Agent, LLM
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Setup the LLM to use Google Gemini
# Using the gemini-2.5-flash model for speed and efficiency
llm = LLM(
    model="gemini/gemini-2.5-flash", 
    api_key=os.environ.get("GOOGLE_API_KEY")
)

def create_research_agent():
    """Creates an agent responsible for gathering information."""
    return Agent(
        role='Senior AI Research Analyst',
        goal='Uncover cutting-edge developments in {topic}',
        backstory=(
            "You work at a leading tech think tank. "
            "Your expertise lies in identifying emerging trends. "
            "You have a knack for dissecting complex data and presenting actionable insights."
        ),
        verbose=True,
        llm=llm,
        allow_delegation=False
    )

def create_writer_agent():
    """Creates an agent responsible for writing the initial draft."""
    return Agent(
        role='Tech Content Strategist',
        goal='Craft compelling content on {topic}',
        backstory=(
            "You are a renowned Content Strategist, known for your insightful and engaging articles. "
            "You transform complex concepts into compelling narratives."
        ),
        verbose=True,
        llm=llm,
        allow_delegation=False
    )

def create_reviewer_agent():
    """Creates an agent responsible for polishing the drafted report."""
    return Agent(
        role='Senior Content Editor',
        goal='Review and refine the report on {topic} for clarity, accuracy, and tone.',
        backstory=(
            "You are a meticulous editor with a sharp eye for detail. "
            "You ensure that all content is high-quality, professional, and easy to understand."
        ),
        verbose=True,
        llm=llm,
        allow_delegation=False
    )
