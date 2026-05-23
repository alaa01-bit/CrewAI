# 🤖 AI Dev Team Mentor — CrewAI Interactive Playground

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/frontend-Streamlit-FF4B4B.svg)](https://streamlit.io/)
[![CrewAI](https://img.shields.io/badge/orchestrator-CrewAI-000000.svg)](https://github.com/joaomgcouto/crewai)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**AI Dev Team Mentor** is a premium, interactive multi-agent web application and command-line system designed to guide and mentor developers. It orchestrates a specialized team of autonomous AI agents using **CrewAI** and wraps them in a stunning, modern **Streamlit** user interface.

Whether you are designing a web interface from scratch, seeking optimization tips, debugging complex issues, or looking for a comprehensive code review, this AI Mentor team works together collaboratively to deliver state-of-the-art software engineering insights.

---

## 🌟 Key Features

*   💬 **Collaborative Dev Chat (Hierarchical Process)**: Engage in real-time dialog with a fully-supervised AI development crew. Your query is assigned to a manager agent who orchestrates specialized workers behind the scenes to formulate the best response.
*   📂 **Interactive Code Review & Feedback**: Upload local files (`.html`, `.css`, `.js`, `.py`) directly through the Streamlit interface to get instantaneous, in-depth architectural and optimization analysis from the AI crew.
*   💾 **Instant Code Downloads**: Automatically extracts generated code blocks (HTML, CSS, JS, Python) and provides a clean download button to export snippets directly to your local files.
*   ⚙️ **Dual Operation Modes**:
    *   **Web App Application (`app.py`)**: Uses Streamlit and a dynamic, hierarchical CrewAI model with five specialized agents.
    *   **Standalone CLI Script (`crew.py`)**: A lightweight sequential crew that performs local feature planning and code review with output saved directly to disk.

---

## 🏗️ Core Architecture & Agent Topology

The application leverages a **Hierarchical Process** where a dedicated manager supervises a group of individual specialized worker agents. This mirrors a real-world software engineering team structure, where a technical lead compiles and refines the deliverables of their engineers.

```mermaid
graph TD
    User([User]) <--> |Interact / Upload Code| Streamlit[Streamlit Web UI]
    Streamlit <--> |User Query / Uploaded Code| Mentor[Mentor Agent <br>Manager / Supervisor]
    
    subgraph Worker Crew
        Mentor <--> Planner[Feature Planner]
        Mentor <--> Reviewer[Code Reviewer]
        Mentor <--> UIUX[UI/UX Agent]
        Mentor <--> Debugger[Debugger Agent]
    end

    Planner -.-> |Plan layouts & features| Mentor
    Reviewer -.-> |Verify & optimize code| Mentor
    UIUX -.-> |Design & accessibility reviews| Mentor
    Debugger -.-> |Analyze & fix errors| Mentor
```

### 👥 The AI Crew

| Agent Name | Role | Goal | Core Focus / Backstory |
| :--- | :--- | :--- | :--- |
| **Mentor Agent** | Manager / Supervisor | Review all discussions and provide clear guidance with code examples. | A patient instructor explaining the *how* and *why* in web development. |
| **Feature Planner** | Feature Planner | Design and plan layouts and components using HTML, CSS, and JS. | A seasoned front-end web architect focused on usability and layout design. |
| **Code Reviewer** | Code Reviewer | Review and optimize code for performance, security, and scalability. | A senior engineer with deep production expertise in code health. |
| **UI/UX Agent** | UI/UX Designer | Provide design guidelines, color theory, accessibility, and layouts. | A creative designer who explains design rationale with concrete examples. |
| **Debugger Agent** | Debugger Agent | Identify and explain bugs, suggest fixes and industry best practices. | A meticulous detective who turns cryptic errors into learning opportunities. |

---

## 📂 Project Directory Structure

```text
my_software_dev_track/
├── src/
│   └── my_software_dev_track/
│       ├── app.py             # Streamlit Interactive Web Application
│       ├── crew.py            # Standalone CLI CrewAI script
│       ├── config/            # Crew configuration files (optional extension)
│       └── tools/             # Custom agent tools (optional extension)
├── tests/                     # Unit and integration tests (optional extension)
├── knowledge/                 # Custom knowledge bases for agent context
├── generated_images/          # Saved UI design and image assets
├── .env                       # Environment variables (API keys, tracing options)
├── .gitignore                 # Excludes local files from git tracking
├── requirements.txt           # Python application dependencies
└── README.md                  # Project documentation (this file)
```

---

## 🚀 Getting Started

### 📋 Prerequisites

*   **Python**: Version `3.10` or higher.
*   **API Credentials**: An LLM provider API key (e.g. OpenAI, Anthropic, or local models supported by LiteLLM) configured in your environment.

### 🔧 Installation

1.  **Clone the Repository**:
    ```bash
    git clone git@github.com:alaa01-bit/CrewAI.git
    cd CrewAI
    ```

2.  **Create a Virtual Environment**:
    ```bash
    python -m venv .venv
    # On Windows:
    .venv\Scripts\activate
    # On macOS/Linux:
    source .venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables**:
    Create a `.env` file in the root directory and specify your API key and other configurations:
    ```env
    # Add your LLM configuration
    OPENAI_API_KEY=your_openai_api_key_here
    
    # Enable CrewAI Langtrace tracing (Optional)
    CREWAI_TRACING_ENABLED=true
    ```

---

## 🖥️ Usage

### 1. Running the Streamlit Web Application (Recommended)

To launch the beautiful interactive interface and chat directly with your AI Mentor:

```bash
streamlit run src/my_software_dev_track/app.py
```

*   **Interactive Chat**: Ask questions such as *"How do I design a gorgeous responsive hero section for a wellness site?"* or *"How do I implement event delegation in JS?"*
*   **Upload & Review**: Drag and drop your local HTML/CSS/JS files into the feedback sidebar and watch the team review your code.
*   **Download Snippets**: Use the dynamically generated download buttons to save recommendations straight to your project directory.

### 2. Running the Standalone CLI Crew

To run a fast sequential flow that generates plans and code review reports directly inside your terminal:

```bash
python src/my_software_dev_track/crew.py
```

*   This runs a simplified crew containing the **Feature Planner** and the **Code Reviewer** sequentially.
*   The results will output straight to the console and can be easily directed to local logs or files.

---

## 📊 Sample Code Review Output

Here is an example structure of a comprehensive report generated by the **Code Reviewer** during execution:

*   **Strengths identified**: Clear HTML semantics, responsive viewport awareness, consistent brand-aligned styling, and interactive layouts.
*   **Suggested Improvements**:
    1.  *Semantic HTML*: Encourages wrapping nested components in `<article>` instead of generalized `<div>`s.
    2.  *Accessibility*: Standardizing descriptive `alt` tags and providing `aria-label` attributes.
    3.  *Performance*: Utilizing next-gen image formats like `.webp` and implementing image lazy loading.
    4.  *JavaScript Optimization*: Recommending ES6 modular imports and implementing performance-oriented event delegation.
    5.  *Security*: Standardizing Content Security Policies (CSP) and input sanitization to block Cross-Site Scripting (XSS).

---

## 🤝 Contributing

Contributions make the open-source community an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See `.gitignore` and LICENSE files for more details.
