# Google GenAI Projects : From Prompt Engineering to Agentic AI

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Gemini](https://img.shields.io/badge/Google-Gemini-orange?style=for-the-badge&logo=google)
![AI](https://img.shields.io/badge/Generative-AI-green?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

> 🚀 A structured learning journey covering Prompt Engineering, Chatbots, Structured Outputs, Search Grounding, Document AI, Multimodal AI, and Agentic AI using Google's Gemini API.

---

## Table of Contents

- [Overview](#overview)
- [Obtaining a Gemini API Key](#obtaining-a-gemini-api-key)
- [Included Projects](#included-projects)
- [Learning Roadmap](#learning-roadmap)
- [Repository Structure](#repository-structure)
- [Technology Stack](#technology-stack)
- [Installation](#installation)
- [Configuration](#configuration)
- [Learning Outcomes](#learning-outcomes)
- [Future Enhancements](#future-enhancements)
- [Disclaimer](#disclaimer)
- [Author](#author)

## Overview

This repository contains a collection of hands-on projects built using Google's Gemini API and the Google GenAI SDK. Each project focuses on a specific Generative AI capability, progressing from basic prompt engineering to advanced agentic workflows.

The goal of this repository is to demonstrate practical implementations of modern AI systems while showcasing concepts such as conversational AI, structured outputs, search grounding, document intelligence, multimodal AI, and AI agents.

## Obtaining a Gemini API Key

To run the projects in this repository, you need a Google Gemini API key.

### Step 1: Visit Google AI Studio

Open:

https://aistudio.google.com/

Sign in with your Google account.

---

### Step 2: Create an API Key

1. Click **Get API Key**
2. Select **Create API Key**
3. Choose an existing Google Cloud project or create a new one
4. Copy the generated API key

Your API key will look similar to:

```text
AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

---

### Step 3: Configure the API Key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

Replace `YOUR_API_KEY` with your actual Gemini API key.

---

### Step 4: Load the API Key in Python

Using environment variables is recommended for security.

Example:

```python
import os
from google import genai

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
```

Alternatively, you can set the environment variable directly.

#### Windows (PowerShell)

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

#### Linux / macOS

```bash
export GEMINI_API_KEY="YOUR_API_KEY"
```

---

### Step 5: Verify the Setup

Run a simple test:

```python
from google import genai

client = genai.Client()

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Hello Gemini!"
)

print(response.text)
```

Expected output:

```text
Hello! How can I assist you today?
```

---

### Security Best Practices

⚠️ Never commit API keys to GitHub repositories.

Add the following to `.gitignore`:

```gitignore
.env
apikey
*.env
```

If you accidentally expose an API key:

1. Delete the key immediately.
2. Generate a new API key.
3. Update your application configuration.

---

### Useful Resources

* Google AI Studio: https://aistudio.google.com/
* Gemini API Documentation: https://ai.google.dev/
* Google GenAI SDK Documentation: https://ai.google.dev/gemini-api/docs

---


## Included Projects

#### 01. Basic Text Generation

A simple introduction to Gemini models that demonstrates prompt-based text generation.

**Concepts Covered**

* Prompt Engineering
* Text Generation
* Model Interaction

---

#### 02. Chatbot Without Memory

A stateless conversational assistant that processes user queries independently.

**Concepts Covered**

* Conversational AI
* Stateless Interactions
* Response Generation

---

#### 03. Chatbot With Memory

A stateful chatbot implementation using Gemini Chat Sessions to maintain conversation history.

**Concepts Covered**

* Chat Sessions
* Context Retention
* Multi-turn Conversations

---

#### 04. Structured Output Generation

Demonstrates how to use Pydantic schemas and Gemini's structured response capabilities to generate consistent JSON outputs.

**Concepts Covered**

* Structured Outputs
* JSON Generation
* Pydantic Models
* Data Validation

---

#### 05. Google Search Grounding

Uses Gemini's Google Search grounding capabilities to retrieve up-to-date information from the web.

**Concepts Covered**

* Grounding
* Web-Augmented Responses
* Information Retrieval

---

#### 06. Document Processing

Processes PDF documents and extracts meaningful information using Gemini's document understanding capabilities.

**Concepts Covered**

* Document AI
* PDF Analysis
* Summarization
* Long Context Processing

---

#### 07. Image Understanding

A multimodal AI application capable of analyzing images and generating detailed descriptions.

**Concepts Covered**

* Computer Vision
* Multimodal AI
* Image Analysis
* Visual Understanding

---

#### 08. AI Agent Planner-Executor

An advanced AI Agent that follows the classic Planner → Executor architecture.

The agent:

* Creates a plan for a given goal
* Breaks tasks into actionable steps
* Executes each step sequentially
* Produces structured outputs

**Concepts Covered**

* Agentic AI
* Planning Systems
* Task Execution
* Structured Reasoning
* Workflow Automation

---

## Learning Roadmap

```text
Basic Text Generation
        ↓
Chatbot Without Memory
        ↓
Chatbot With Memory
        ↓
Structured Outputs
        ↓
Google Search Grounding
        ↓
Document Processing
        ↓
Image Understanding
        ↓
AI Agent (Planner → Executor)
        ↓
Future: Tool Calling + RAG + Multi-Agent Systems
```

## Repository Structure

```text
google-genai-projects/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── 01_basic_text_generation/
├── 02_chatbot_without_memory/
├── 03_chatbot_with_memory/
├── 04_structured_output/
├── 05_google_search_grounding/
├── 06_document_processing/
├── 07_image_understanding/
└── 08_ai_agent_planner_executor/
```

---

## Technology Stack

### Programming Language

* Python 3

### AI Platform

* Google Gemini API
* Google GenAI SDK

### Data Validation

* Pydantic

### Networking & APIs

* HTTPX

### Image Processing

* Pillow (PIL)

### Document Processing

* PDF Handling
* Long Context Processing

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/asif-visionary/google-genai-projects.git
cd google-genai-projects
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

Never commit API keys or sensitive credentials to GitHub.

---

## Learning Outcomes

This repository demonstrates practical experience with:

* Generative AI Applications
* Prompt Engineering
* Conversational AI
* Context Management
* Structured Outputs
* Multimodal AI
* Document Intelligence
* Search Grounding
* Agentic AI Systems
* Workflow Automation

---

## Future Enhancements

Planned additions include:

* Function Calling
* Tool Calling Agents
* Retrieval Augmented Generation (RAG)
* Vector Databases
* Multi-Agent Systems
* Autonomous Workflows
* AI-Powered Research Assistants
* Web Automation Agents

---

## Disclaimer

This repository is intended for educational and research purposes. The projects demonstrate the capabilities of Google's Gemini models and modern Generative AI workflows. Some examples simulate actions and should not be interpreted as performing real-world transactions or autonomous operations.

---

## Author

**Mohamed Asif**

Cyber Security Enthusiast | Python Developer | AI & Security Projects

LinkedIn:
https://www.linkedin.com/in/mohamed-asif-a-852830326/

GitHub:
https://github.com/asif-visionary
