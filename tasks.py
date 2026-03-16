from crewai import Task

def create_research_task(agent):
    """Creates a task instructing the agent to research the topic."""
    return Task(
        description=(
            "Conduct a comprehensive analysis of {topic}. "
            "Identify key trends, breakthrough technologies, and potential industry impacts."
        ),
        expected_output='A comprehensive 3-paragraph report on the latest trends and insights.',
        agent=agent,
    )

def create_write_task(agent):
    """Creates a task instructing the agent to write a structured report based on research."""
    return Task(
        description=(
            "Using the insights provided, develop an engaging structured report that highlights the "
            "most significant advancements in {topic}. "
            "The report should be informative yet accessible, catering to a tech-savvy audience. "
            "Make it sound professional, structured with headings, and avoid overly complex jargon."
        ),
        expected_output='A full structured report of at least 4 paragraphs formatted in markdown.',
        agent=agent,
    )

def create_review_task(agent):
    """Creates a task instructing the agent to review and polish the draft."""
    return Task(
        description=(
            "Review the drafted report. "
            "Check for logical flow, clarity, and grammatical correctness. "
            "Ensure the tone aligns with a professional tech blog."
            "Output the final polished version."
        ),
        expected_output='A final, polished version of the structured report in markdown format ready for publication.',
        agent=agent
    )
