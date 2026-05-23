import streamlit as st
import time
from crewai import Agent, Task, Crew, Process

# ------------------------------
# Streamlit App Configuration
# ------------------------------
st.set_page_config(page_title="AI Dev Team Mentor", layout="wide")
st.title("💬 Connect to Your AI Dev Agents Team!")
st.caption("🤖 Feature Planner 🧩, Code Reviewer 🔍, UI/UX 🎨, Debugger 🐛 — Mentor will give you the final guidance!")
# ------------------------------
# Initialize CrewAI Agents
# ------------------------------
feature_planner = Agent(
    role="Feature Planner",
    goal="Design and plan web features for a herbal online store using HTML, CSS, and JS.",
    backstory="A skilled web architect experienced in UI/UX, accessibility, and responsive design."
)

code_reviewer = Agent(
    role="Code Reviewer",
    goal="Review and optimize code for performance, security, and scalability.",
    backstory="A senior engineer who ensures clean, efficient, and secure code."
)

uiux_agent = Agent(
    role="UI/UX Agent",
    goal="Provide design guidance, color theory, accessibility, and layout decisions for web pages.",
    backstory="A creative UI/UX designer who explains design rationale with examples."
)

debugger_agent = Agent(
    role="Debugger Agent",
    goal="Identify and explain bugs in code, suggest fixes and best practices.",
    backstory="A detective who turns confusing errors into learning opportunities."
)

mentor_agent = Agent(
    role="Mentor Agent",
    goal="Review all internal agent discussions and provide clear guidance, explanations, and code examples to the user.",
    backstory="A patient web development instructor who explains both the 'how' and 'why' in an understandable way."
)

# ------------------------------
# Chat Memory
# ------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------------------
# Display Chat History
# ------------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ------------------------------
# User Input
# ------------------------------
if user_input := st.chat_input("Ask your AI dev team anything..."):
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # ------------------------------
    # Dynamic Task
    # ------------------------------
    dynamic_task = Task(
        description=user_input,
        expected_output="Mentor provides clear guidance, explanations, and code examples.",
        agent=feature_planner  # initial agent placeholder; hierarchical will handle others
    )

    # ------------------------------
    # Hierarchical Crew: Worker Agents + Mentor
    # ------------------------------
    crew = Crew(
        agents=[feature_planner, code_reviewer, uiux_agent, debugger_agent],  # workers only
        tasks=[dynamic_task],
        process=Process.hierarchical,
        manager_agent=mentor_agent  # mentor supervises and provides final output
    )

    # ------------------------------
    # Thinking Simulation + Response
    # ------------------------------
    with st.chat_message("assistant"):
        thinking_placeholder = st.empty()
        thinking_placeholder.markdown("_Thinking..._")
        time.sleep(1.2)

        try:
            # Run CrewAI hierarchical process
            result = crew.kickoff()
            response_text = str(result.raw) if hasattr(result, "raw") else str(result)

            # Streaming-like typing simulation
            thinking_placeholder.empty()
            display_placeholder = st.empty()
            typed_text = ""
            for token in response_text.split(" "):
                typed_text += token + " "
                display_placeholder.markdown(typed_text + "▌")
                time.sleep(0.01)
            display_placeholder.markdown(response_text)

            st.session_state.messages.append({"role": "assistant", "content": response_text})

            # ------------------------------
            # Extract code block (if any) and allow download
            # ------------------------------
            import re
            code_blocks = re.findall(r"```(?:html|css|js|python)?\n(.*?)```", response_text, flags=re.DOTALL)
            if code_blocks:
                st.subheader("💾 Download Generated Code")
                for i, code in enumerate(code_blocks):
                    st.download_button(
                        label=f"Download Code Snippet {i+1}",
                        data=code,
                        file_name=f"code_snippet_{i+1}.txt",
                        mime="text/plain"
                    )

        except Exception as e:
            thinking_placeholder.markdown(f"⚠️ Error: {str(e)}")

# ------------------------------
# Optional: Upload User Code to Mentor
# ------------------------------
st.markdown("---")
st.subheader("📂 Upload Your Code for Mentor Feedback")
uploaded_file = st.file_uploader("Upload a code file (HTML/CSS/JS/Python)", type=["html","css","js","py"])
if uploaded_file:
    code_content = uploaded_file.read().decode("utf-8")
    st.markdown(f"**Uploaded Code Preview:**\n```text\n{code_content[:500]}...\n```")

    # Run Crew to review uploaded code
    review_task = Task(
        description=f"Review this user-submitted code and provide feedback, optimizations, and best practices:\n{code_content}",
        expected_output="Mentor provides detailed code review with explanations.",
        agent=feature_planner
    )

    crew_review = Crew(
        agents=[code_reviewer, uiux_agent, debugger_agent],
        tasks=[review_task],
        process=Process.hierarchical,
        manager_agent=mentor_agent
    )

    st.subheader("Mentor Feedback")
    try:
        review_result = crew_review.kickoff()
        review_text = str(review_result.raw) if hasattr(review_result, "raw") else str(review_result)
        st.markdown(review_text)
    except Exception as e:
        st.error(f"Error during code review: {e}")
