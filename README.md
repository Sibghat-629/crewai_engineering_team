# EngineeringTeam Crew

Welcome to the EngineeringTeam Crew project, powered by [crewAI](https://crewai.com). This template is designed to help you set up a multi-agent AI system with ease, leveraging the powerful and flexible framework provided by crewAI. Our goal is to enable your agents to collaborate effectively on complex tasks, maximizing their collective intelligence and capabilities.

## Installation

Ensure you have Python >=3.10 <3.13 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:
```bash
crewai install
```
### Customizing

**Add your `OPENAI_API_KEY` into the `.env` file**

- Modify `src/engineering_team/config/agents.yaml` to define your agents
- Modify `src/engineering_team/config/tasks.yaml` to define your tasks
- Modify `src/engineering_team/crew.py` to add your own logic, tools and specific args
- Modify `src/engineering_team/main.py` to add custom inputs for your agents and tasks

## 🚀 New Features: Pro Agent Squad & Web Dashboard

We've upgraded the EngineeringTeam Crew with a more advanced multi-agent system and a professional management dashboard.

### 🤖 The Agent Squad
- **Product Manager**: Refines user requirements into a comprehensive product specification.
- **Architect (Engineering Lead)**: Designs the technical architecture for the backend and frontend.
- **FastAPI Engineer**: Implements a scalable, modern backend using FastAPI.
- **UI Designer**: Creates stunning, professional glassmorphism interfaces (HTML/CSS/JS).
- **QA & Test Engineers**: Ensure code quality, edge-case coverage, and production readiness.
- **Documentation Expert**: Generates professional READMEs and API docs.

### 🌐 Professional Web Dashboard
A modern, FastAPI-powered dashboard is now available to manage your AI squad.
- **Location**: `web/` directory
- **Features**: Glassmorphism UI, real-time agent status tracking, and mission outcome visualization.
- **How to Start**:
  ```bash
  python web/main_app.py
  ```
  Then visit `http://localhost:8000` in your browser.

## Running the Project

To kickstart your crew of AI agents via CLI, run this from the root folder:

```bash
$ crewai run
```

## Understanding Your Crew

The engineering_team Crew is composed of multiple AI agents, each with unique roles, goals, and tools. These agents collaborate on a series of tasks, defined in `config/tasks.yaml`, leveraging their collective skills to achieve complex objectives. The `config/agents.yaml` file outlines the capabilities and configurations of each agent in your crew.

## Support

For support, questions, or feedback regarding the EngineeringTeam Crew or crewAI.
- Visit our [documentation](https://docs.crewai.com)
- Reach out to us through our [GitHub repository](https://github.com/joaomdmoura/crewai)
- [Join our Discord](https://discord.com/invite/X4JWnZnxPb)
- [Chat with our docs](https://chatg.pt/DWjSBZn)

Let's create wonders together with the power and simplicity of crewAI.
