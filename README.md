# AI Study Assistant

> A lightweight AI-powered learning assistant that helps students understand difficult concepts through clear explanations, analogies, and real-world examples.

AI Study Assistant is built to make learning more interactive. Instead of simply returning a definition, it adapts the explanation according to the user's preferred learning style.

**Built with Python, Google Gemini API, and Gradio.**

---

## Preview

<p align="center">
  <img src="assets/app-preview.png" alt="AI Study Assistant Preview" width="850">
</p>

---

## Why AI Study Assistant?

Finding information is easy. **Understanding it is often the difficult part.**

Students can search for a definition of a concept and still struggle to understand what it actually means.

AI Study Assistant takes a different approach:

> **Don't just give the student an answer. Help the student understand it.**

The application uses Gemini to generate explanations that can be adapted to different learning preferences.

---

## Features

### Two Learning Styles

#### Friendly

Designed for beginners who want concepts explained in a simple and relatable way.

* Simple language
* Real-world examples
* Easy-to-understand analogies
* Encouraging explanations

#### Academic

Designed for students who prefer a more structured and detailed explanation.

* Formal terminology
* Structured explanations
* Detailed conceptual breakdown
* More academic presentation

### AI-Powered Explanations

Questions are processed dynamically through the **Google Gemini API** rather than using a predefined collection of answers.

This allows the assistant to explain a wide range of technical and academic topics.

### Simple Web Interface

The application uses **Gradio** to provide a browser-based interface without requiring a separate frontend application.

### Secure API Configuration

The Gemini API key is accessed through an environment variable instead of being hard-coded into the application.

---

## How It Works

The application follows a simple request flow:

```text
User Question
      │
      ▼
Select Personality
      │
      ▼
System Instruction + Question
      │
      ▼
Google Gemini API
      │
      ▼
AI Generated Explanation
      │
      ▼
Gradio Interface
```

### Workflow

<p align="center">
  <img src="assets/workflow.png" alt="AI Study Assistant Workflow" width="1000">
</p>

The selected personality is converted into a system instruction and sent to Gemini along with the user's question.

This allows the same question to produce different styles of explanations.

---

## Technology Stack

| Technology            | Purpose                   |
| --------------------- | ------------------------- |
| **Python**            | Application logic         |
| **Google Gemini API** | AI-generated explanations |
| **Google GenAI SDK**  | Gemini API integration    |
| **Gradio**            | Web interface             |
| **Git**               | Version control           |
| **GitHub**            | Source code hosting       |

---

## Project Structure

```text
AI-Study-Assistant/
│
├── assets/
│   ├── app-preview.png
│   └── workflow.png
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

# Getting Started

## Prerequisites

Before running the project, make sure you have:

* **Python 3.10 or later**
* A **Google Gemini API key**
* Git *(optional if you download the repository manually)*

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/veeralpha9/AI-Study-Assistant.git
cd AI-Study-Assistant
```

### 2. Create a Virtual Environment

Creating a virtual environment is recommended to keep project dependencies isolated.

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Gemini API

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

**Never commit your `.env` file or expose your API key publicly.**

The repository includes `.env.example` as a reference for the required environment variable.

---

## Run the Application

Start the application with:

```bash
python app.py
```

After starting, Gradio will provide a local URL in the terminal.

Open that URL in your browser to access the Study Assistant.

---

# Example

## User Question

```text
Explain Generative AI in simple terms.
```

### Friendly Mode

The assistant focuses on:

* Simple explanations
* Everyday analogies
* Relatable examples
* Beginner-friendly language

### Academic Mode

The assistant focuses on:

* Structured explanations
* Formal terminology
* Deeper conceptual understanding
* Academic presentation

The same question can therefore produce a different learning experience depending on the selected personality.

---

# Design Approach

The project intentionally keeps the architecture simple:

```text
Question
   ↓
Personality Selection
   ↓
Prompt Construction
   ↓
Gemini API
   ↓
Generated Explanation
   ↓
Gradio UI
```

The goal is to keep the application easy to understand while demonstrating how a generative AI model can be integrated into a practical learning tool.

---

# What I Learned

Building this project helped me gain practical experience with:

* Integrating a generative AI API with Python
* Working with the Google GenAI SDK
* Using system instructions to control AI responses
* Designing different AI personalities
* Building an interactive interface with Gradio
* Managing API credentials through environment variables
* Using Git and GitHub for project version control
* Documenting a project for public use

---

# Current Limitations

The current version is intentionally lightweight.

At the moment, the application:

* Does not maintain conversation history
* Does not remember previous questions
* Does not provide personalized long-term learning progress
* Depends on the capabilities and availability of the selected Gemini model

---

# Roadmap

Future versions may include:

* [ ] Conversation history
* [ ] Context-aware follow-up questions
* [ ] PDF and document-based learning
* [ ] AI-generated quizzes
* [ ] Voice input
* [ ] Learning progress tracking
* [ ] Personalized study recommendations
* [ ] Multi-language support

---

# Security

The Gemini API key should **never** be:

* Hard-coded inside `app.py`
* Committed to Git
* Added to the public repository
* Shared publicly

The application expects the API key to be provided through:

```text
GEMINI_API_KEY
```

If an API key is accidentally exposed, revoke it immediately and generate a new one.

---

# Future Vision

AI Study Assistant can eventually evolve from a simple question-answering tool into a more complete **AI learning companion**.

The long-term goal is to move beyond answering questions and help students with the complete learning process — from understanding a concept to practicing it, testing their knowledge, and tracking their progress.

---

# Author

## Kanha Ram Gurjar

**AI / Data Science Enthusiast**

Building projects around **Artificial Intelligence, Generative AI, and Data Science.**

---

## License

This project is licensed under the **MIT License**.
