"""
Project       : Dynamic ChatPromptTemplate with LLM
Description   : Demonstrates dynamic prompt generation using
                LangChain ChatPromptTemplate and ChatOpenAI.
Author        : Ram
Created Date  : 29-Dec-2026
Last Updated  : 29-Dec-2026

Demonstration:
- Creates a chat prompt template using ChatPromptTemplate.from_messages().
- Defines the assistant's role using a system message.
- Defines a human message with a dynamic {topic} variable.
- Captures the topic from the user at runtime.
- Formats the chat prompt using chat_prompt_template.invoke().
- Initializes the ChatOpenAI model.
- Sends the formatted prompt to the LLM.
- Extracts and displays the AI-generated response.

Note:
Demonstrates dynamic chat prompt formatting and
communication with an LLM using LangChain.
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('MODEL')

chat_prompt_template = ChatPromptTemplate.from_messages(
    [
        ('system','you can act as Senior Engineer'),
        ('human','What is {topic} and How to learn it?')
    ]
)
topic = input('Enter Topic: ')
prompt = chat_prompt_template.invoke(
    {'topic': topic}
)

llm = ChatOpenAI(
    model = MODEL,
    api_key = OPENAI_API_KEY
)

response = llm.invoke(prompt)
print(response.content)

"""
Code Explanation:

1. load_dotenv() loads environment variables from the .env file.
2. os.getenv() retrieves the API key and model name.
3. ChatPromptTemplate.from_messages() creates a reusable chat prompt template.
4. The system message defines the assistant's role and behaviour.
5. The human message contains the dynamic {topic} placeholder.
6. input() captures the topic from the user.
7. chat_prompt_template.invoke() replaces the placeholder with the user input.
8. The result is a ChatPromptValue containing the formatted chat messages.
9. ChatOpenAI() initializes the LangChain chat model.
10. llm.invoke() sends the formatted chat prompt to the LLM.
11. response.content extracts the AI-generated response.

Note:
ChatPromptTemplate handles chat prompt construction and formatting,
while ChatOpenAI handles communication with the LLM.
"""