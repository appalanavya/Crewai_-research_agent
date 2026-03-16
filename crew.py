from crewai import Crew, Process
from agents import create_research_agent, create_writer_agent, create_reviewer_agent
from tasks import create_research_task, create_write_task, create_review_task

def run_research_crew(topic: str) -> str:
    """
    Sets up and runs the CrewAI process for the given topic.
    Returns the final output as a string.
    """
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
        process=Process.sequential,  # Tasks will be executed one after another sequentially
        verbose=True
    )

    # 4. Kickoff the process with the user's topic
    result = project_crew.kickoff(inputs={'topic': topic})
    
    # Return the final result
    return str(result)

if __name__ == "__main__":
    print("--- Welcome to the AI Research Assistant ---")
    topic_input = input("Enter a research topic to generate a report: ")
    if topic_input.strip():
        print(f"\nAgents are working on: {topic_input}...\n")
        report_output = run_research_crew(topic_input)
        print("\n--- Final Research Report ---\n")
        print(report_output)
    else:
        print("No topic entered. Exiting.")
