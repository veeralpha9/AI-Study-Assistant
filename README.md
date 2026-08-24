AI Study Assistant

AI Study Assistant is a lightweight learning companion designed to make difficult technical and academic concepts easier to understand.

Instead of simply returning a short definition, the application uses an AI model to explain a topic according to the user's preferred learning style. Users can choose between a friendly explanation with simple examples or a more structured academic explanation.

The application is built with Python, Google's Gemini API, and Gradio.

What the Project Does

A user enters a question such as:

What is Generative AI?

and selects a response style.

The application then:

Takes the user's question.
Applies the selected personality and learning style.
Sends the request to the Gemini API.
Generates an explanation.
Displays the response through a simple web interface.

This makes the application useful for students who want to understand a topic rather than just look up its definition.

Features
Two Learning Styles

Friendly

Designed for beginners. Responses focus on simple language, relatable analogies, encouragement, and real-world examples.

Academic

Designed for students who prefer a more structured explanation. Responses use formal terminology and organize the concept in a more detailed way.

AI-Powered Explanations

The application uses Google's Gemini API to generate explanations dynamically instead of relying on a predefined collection of answers.

Simple Web Interface

The interface is built with Gradio, allowing the application to run locally without building a separate frontend.

Environment-Based API Configuration

The Gemini API key is loaded through an environment variable rather than being stored directly in the source code.

Technology Stack
Technology	Purpose
Python	Application logic
Google Gemini API	AI-generated explanations
Google GenAI SDK	Gemini API integration
Gradio	Web interface
Git & GitHub	Version control and project hosting
Project Structure
AI-Study-Assistant/
│
├── app.py              # Main application
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
├── .gitignore          # Files excluded from Git
└── README.md           # Project documentation
Getting Started
Prerequisites

Before running the project, make sure you have:

Python 3.10 or later
A Google Gemini API key
Git (optional, if cloning the repository)
Clone the Repository
git clone https://github.com/veeralpha9/AI-Study-Assistant.git
cd AI-Study-Assistant
Install Dependencies

Create a virtual environment if desired:

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

Then install the required packages:

pip install -r requirements.txt
Configure the Gemini API

Create a .env file in the project root:

GEMINI_API_KEY=your_api_key_here

Do not commit this file to GitHub. The .env file should remain private.

Run the Application
python app.py

After the application starts, Gradio will provide a local URL in the terminal. Open that URL in your browser to use the Study Assistant.

How the Application Works

The application follows a simple request flow:

User
 │
 │  Question + Personality
 ▼
Gradio Interface
 │
 ▼
study_assistant()
 │
 │  System instruction + Question
 ▼
Google Gemini API
 │
 │  Generated response
 ▼
Gradio Interface
 │
 ▼
User

The selected personality is converted into a system instruction before the request is sent to Gemini. This allows the same application to produce different styles of explanations without changing the underlying application logic.

Example
Input
Explain Machine Learning in simple terms.
Friendly Mode

The assistant focuses on an easy-to-understand explanation, using analogies and everyday examples where appropriate.

Academic Mode

The assistant provides a more structured explanation using formal terminology and relevant concepts.

Why I Built This

Many students can find technical definitions online but still struggle to understand the underlying concept.

I built this project as a practical experiment in using generative AI to create a more interactive learning experience.

The main idea is simple:

Don't just give the student an answer. Help the student understand it.

Current Limitations

This is an early version of the project. It currently does not maintain conversation history or remember previous questions.

The quality of an explanation also depends on the underlying Gemini model and the question provided by the user.

Future Improvements

Planned improvements include:

Conversation history
Follow-up questions and contextual learning
PDF and document-based learning
Automatic quiz generation
Voice-based interaction
Learning progress tracking
Personalized study recommendations
Multiple language support
Security

The Gemini API key is handled through an environment variable.

Never place an API key directly inside app.py, commit .env to Git, or publish the key in a public repository.

If an API key is accidentally exposed, revoke it immediately and generate a new one.

Author

Kanha Ram Gurjar

GitHub: @veeralpha9

If you find the project useful or have suggestions for improvement, feel free to explore the repository and contribute.

## Preview

![AI Study Assistant](assets/app-preview.png)

## Architecture

![Application Workflow](assets/workflow.png)