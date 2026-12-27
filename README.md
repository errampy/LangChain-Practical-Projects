
# LangChain Practical Projects

Hands-on projects and implementations using LangChain and Python to understand LLM application development and Agentic AI.

## Topics Covered

- LLM Integration with OpenAI
- LangChain Chat Models
- Conversation Messaging
- Stateless Communication
- Stateful Communication
- Conversation History
- Prompt Engineering
- Travel Assistant (Stateful Chatbot)

## Tech Stack

- Python
- LangChain
- LangChain OpenAI
- OpenAI API
- python-dotenv

## Project Structure

```text
LangChain-Practical-Projects/
│
├── stateless_comm.py
├── stateful_comm.py
├── stateful_travel_assistant.py
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Setup Instructions

1. Clone the repository.

2. Create a virtual environment:

   python -m venv ai_venv

3. Activate the environment:

   Windows:
   ai_venv\Scripts\activate

4. Install dependencies:

   pip install -r requirements.txt

5. Create a `.env` file and configure your credentials:

   OPENAI_API_KEY=your_api_key
   MODEL=your_supported_model_id

6. Run the Python programs:

   python stateless_comm.py

## Learning Objective

To understand LangChain fundamentals and progressively build LLM-powered applications, AI agents, and multi-agent systems.

## Author

Ram
