from crewai import Agent, Task, Crew, Process

# ---- Agents ----
feature_planner = Agent(
    name="Feature Planner",
    role="Plans website features",
    goal="Design feature ideas for a herbal online store web app",
    backstory=(
        "A seasoned front-end architect with experience in e-commerce design "
        "and UI optimization. Loves creating clean, intuitive layouts that "
        "make natural products shine online."
    )
)

code_reviewer = Agent(
    name="Code Reviewer",
    role="Reviews front-end and back-end code",
    goal="Ensure the web app code is clean, responsive, and efficient",
    backstory=(
        "A meticulous software engineer with a decade of experience reviewing "
        "production code for large-scale web platforms. Passionate about "
        "maintainability, security, and performance."
    )
)

# ---- Tasks ----
plan_feature_task = Task(
    description="Plan the layout and components for the herbal online store (HTML, CSS, JS).",
    expected_output="A feature list with structure, styling, and JS interactions.",
    agent=feature_planner
)

review_code_task = Task(
    description="Review generated website code and provide suggestions for improvement.",
    expected_output="A code review report with recommendations.",
    agent=code_reviewer
)

# ---- Crew ----
software_dev_crew = Crew(
    name="SoftwareDevCrew",
    agents=[feature_planner, code_reviewer],
    tasks=[plan_feature_task, review_code_task],
    process=Process.sequential,
)

# ---- Run ----
if __name__ == "__main__":
    result = software_dev_crew.kickoff()  # <-- Use kickoff(), not run()
    print("\n=== CrewAI Result ===\n")
    print(result)