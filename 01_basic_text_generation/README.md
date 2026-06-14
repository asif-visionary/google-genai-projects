# Basic Text Generation

A beginner-friendly introduction to Google's Gemini API using the Google GenAI SDK. This project demonstrates how to send a prompt to a Gemini model and generate a text-based response.

The application accepts user input from the command line, sends the prompt to the Gemini model, and displays the generated response.

---

## Overview

Text generation is one of the most fundamental capabilities of Large Language Models (LLMs). This project serves as the foundation for understanding how to interact with Gemini models programmatically using Python.

The workflow is simple:

1. Accept user input.
2. Send the prompt to Gemini.
3. Receive the generated response.
4. Display the result.

---

## Features

* Interactive command-line interface
* Prompt-based text generation
* Simple Gemini API integration
* Beginner-friendly implementation
* Lightweight and easy to extend

---

## Project Structure

```text
01_basic_text_generation/
│
├── basic.py
└── README.md
```

---

## Technologies Used

* Python 3
* Google Gemini API
* Google GenAI SDK

---

## Installation

### Install Dependencies

```bash
pip install google-genai
```

### Configure API Key

Set your Gemini API key as an environment variable.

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

Run the application:

```bash
python basic.py
```

Example:

```text
Enter your prompt: Explain Artificial Intelligence

The response is
-----------------------------
Artificial Intelligence (AI) refers to...
```

---

## Learning Objectives

This project helps you understand:

* How to connect to Gemini models
* Sending prompts programmatically
* Receiving model responses
* Building simple AI-powered applications
* Using the Google GenAI SDK

---

## Future Improvements

Potential enhancements include:

* Streaming responses
* Chat-based interactions
* Prompt templates
* Response formatting
* Error handling and retries
* GUI integration

---

## Disclaimer

This project is intended for educational and learning purposes. API usage may be subject to quotas, rate limits, and billing policies defined by Google.

---

## Author

Mohamed Asif

Cyber Security Enthusiast | Python Developer | Generative AI Learner
