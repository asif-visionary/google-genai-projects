# AI Agent: Planner → Executor

An Agentic AI project built using Google's Gemini API and the Google GenAI SDK. This project implements a simple Planner → Executor architecture that enables an AI agent to break down a goal into actionable steps and execute those steps sequentially.

Unlike traditional prompt-response systems, AI agents can reason about a task, create an execution plan, and perform multiple actions to achieve a desired objective.

This project demonstrates the foundational concepts behind modern AI agents used in autonomous workflows, task automation, research assistants, and intelligent systems.

---

## Overview

Large Language Models are capable of more than simply answering questions.

By combining planning and execution, an AI system can:

* Analyze a goal
* Create an execution strategy
* Break complex tasks into smaller steps
* Execute each step independently
* Produce structured outputs
* Simulate autonomous decision-making

This project demonstrates a basic implementation of an Agentic AI workflow.

---

## Features

* Goal-based task execution
* Automated planning
* Sequential step execution
* Structured JSON outputs
* Pydantic schema validation
* Retry handling and fault tolerance
* Modular agent architecture
* Gemini-powered reasoning

---

## Agent Architecture

The project follows a classic Planner → Executor workflow.

```text id="cc5zk4"
User Goal
    │
    ▼
Planner
    │
    ▼
Task Breakdown
    │
    ▼
Execution Plan
    │
    ▼
Executor
    │
    ▼
Step Results
    │
    ▼
Final Output
```

---

## Workflow Example

Goal:

```text id="lh8uhw"
Book a ticket from London to New York
```

Generated Plan:

```text id="24vz1r"
1. Search available flights
2. Compare flight options
3. Select the best flight
4. Gather passenger information
5. Review booking details
6. Confirm reservation
```

Execution:

```text id="u3f8mv"
Planner
    │
    ▼
Executor
    │
    ▼
Step-by-Step Simulation
```

---

## Project Structure

```text id="76hy9l"
08_ai_agent_planner_executor/
│
├── agent_no_framework.py
└── README.md
```

---

## Technologies Used

### Programming Language

* Python 3

### AI Platform

* Google Gemini API
* Google GenAI SDK

### Data Validation

* Pydantic

### AI Concepts

* Agentic AI
* Task Planning
* Task Execution
* Workflow Automation

### Model

* Gemini 2.5 Flash

---

## Installation

### Install Dependencies

```bash id="nqk4bq"
pip install google-genai pydantic
```

### Configure API Key

**Windows (PowerShell)**

```powershell id="91hpy0"
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

**Linux / macOS**

```bash id="dckxw6"
export GEMINI_API_KEY="YOUR_API_KEY"
```

---

## Usage

Run the agent:

```bash id="rn59c3"
python agent_no_framework.py
```

---

## Example Output

### Goal

```text id="qqceya"
Book a ticket from London to New York
```

### Generated Plan

```text id="vlv4q0"
1. Search available flights
2. Compare prices
3. Select flight
4. Enter traveler information
5. Confirm booking
```

### Execution

```text id="gv56yu"
STEP: Search available flights

Task:
Flight Search

Action:
Searching available routes

Summary:
Multiple flights were identified

Simulation:
British Airways flight available
```

---

## How Planning Works

The Planner receives a goal and creates a sequence of actions.

```text id="v71e6p"
Goal
  │
  ▼
Analyze Objective
  │
  ▼
Generate Plan
  │
  ▼
Return Actionable Steps
```

Example:

```text id="h5p2mj"
Goal:
Research Artificial Intelligence

Plan:
1. Gather information
2. Identify major topics
3. Summarize findings
4. Generate report
```

---

## How Execution Works

Each step is independently processed by the Executor.

```text id="ahvjlwm"
Plan Step
    │
    ▼
Execution Prompt
    │
    ▼
Gemini Model
    │
    ▼
Structured Result
```

The Executor returns:

* Task Name
* Action Performed
* Summary
* Simulated Response

---

## Learning Objectives

This project helps you understand:

* Agentic AI fundamentals
* Planner → Executor architectures
* Goal decomposition
* Task orchestration
* Structured AI outputs
* AI workflow automation
* Error handling and retries

---

## Real-World Applications

The concepts demonstrated in this project are commonly used in:

* AI Research Assistants
* Autonomous Agents
* Customer Service Automation
* Travel Planning Systems
* Productivity Assistants
* Business Process Automation
* Multi-Step Workflow Engines

---

## Future Enhancements

Potential improvements include:

### Tool Calling

```text id="bg7uvg"
Agent
 │
 ├── Search Tool
 ├── Database Tool
 ├── Email Tool
 └── Calculator Tool
```

### Memory System

Allow the agent to remember previous tasks and results.

### Reflection Loop

Enable the agent to evaluate and improve its own outputs.

### Multi-Agent Collaboration

```text id="3s25ju"
Planner Agent
      │
      ▼
Research Agent
      │
      ▼
Writer Agent
      │
      ▼
Reviewer Agent
```

### Retrieval-Augmented Generation (RAG)

Allow the agent to use private documents and knowledge bases.

---

## Challenges & Considerations

When building AI agents, developers should consider:

* API quotas
* Token usage
* Error handling
* Tool reliability
* Planning quality
* Cost optimization
* Execution monitoring

Agent systems are significantly more complex than standard chatbot applications and require careful orchestration.

---

## Disclaimer

This project simulates task execution and does not perform real-world transactions. Any actions described by the agent are generated by the AI model and should be considered demonstrations of agent behavior rather than actual execution.

---

## Author

**Mohamed Asif**

Cyber Security Enthusiast | Python Developer | Generative AI Learner

Building AI Agents, Security Tools, and Intelligent Automation Systems.
