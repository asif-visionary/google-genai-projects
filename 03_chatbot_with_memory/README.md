# Chatbot With Memory

A stateful conversational AI chatbot built using Google's Gemini API and the Google GenAI SDK. Unlike traditional stateless chatbots, this implementation maintains conversation history throughout the session, enabling more natural and context-aware interactions.

By leveraging Gemini Chat Sessions, the chatbot remembers previous messages, understands references to earlier topics, and provides responses that are consistent with the ongoing conversation.

---

## Overview

This project demonstrates how modern conversational AI systems maintain context across multiple interactions.

The chatbot:

* Accepts user messages from the terminal
* Stores conversation history automatically
* Maintains context throughout the session
* Generates context-aware responses
* Displays the complete conversation history when the session ends

This creates a more human-like conversational experience compared to stateless chatbots.

---

## Features

* Interactive command-line chatbot
* Persistent conversation memory
* Context-aware responses
* Automatic chat history management
* Multi-turn conversations
* Session-based interaction model

---

## How It Works

```text
User Message
      │
      ▼
Chat Session
      │
      ▼
Conversation History
      │
      ▼
Gemini Model
      │
      ▼
Context-Aware Response
```

Unlike stateless systems, every new message is evaluated alongside previous interactions stored within the chat session.

---

## Project Structure

```text
03_chatbot_with_memory/
│
├── chatmain.py
└── README.md
```

---

## Technologies Used

### Programming Language

* Python 3

### AI Platform

* Google Gemini API
* Google GenAI SDK

### Model

* Gemini 2.5 Flash

---

## Installation

### Install Dependencies

```bash
pip install google-genai
```

### Configure API Key

**Windows (PowerShell)**

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

**Linux / macOS**

```bash
export GEMINI_API_KEY="YOUR_API_KEY"
```

---

## Usage

Run the chatbot:

```bash
python chatmain.py
```

Example Conversation:

```text
User : My name is Mohamed Asif.

Statbot :
Nice to meet you, Mohamed Asif!

User : What is my name?

Statbot :
Your name is Mohamed Asif.
```

The chatbot successfully remembers information from previous messages because the conversation history is preserved within the active chat session.

To end the conversation:

```text
endchat
```

After ending the session, the application displays the entire chat history.

---

## Chat History Example

```text
role - user
My name is Mohamed Asif

role - model
Nice to meet you, Mohamed Asif!

role - user
What is my name?

role - model
Your name is Mohamed Asif.
```

---

## Learning Objectives

This project helps you understand:

* Stateful chatbot architecture
* Conversation memory management
* Context-aware AI responses
* Gemini Chat Sessions
* Multi-turn dialogue systems
* Session persistence concepts

---

## Stateless vs Stateful Chatbots

### Stateless Chatbot

* No memory
* Each request is independent
* Simpler architecture
* Lower resource usage

### Stateful Chatbot (This Project)

* Maintains conversation history
* Understands context
* Supports follow-up questions
* Provides more natural interactions

---

## Real-World Applications

The concepts demonstrated in this project are commonly used in:

* AI Customer Support Systems
* Virtual Assistants
* Helpdesk Automation
* Educational Tutors
* Productivity Assistants
* Personal AI Companions

---

## Future Enhancements

Potential improvements include:

* Persistent storage using databases
* Long-term memory management
* User authentication
* Conversation export
* Voice-based interaction
* Web-based chat interface
* Multi-user support

---

## Disclaimer

This project is intended for educational and research purposes. Conversation history is maintained only during the active session and is not permanently stored.

---

## Author

**Mohamed Asif**

Cyber Security Enthusiast | Python Developer | Generative AI Learner
