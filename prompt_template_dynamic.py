"""
Project       : Dynamic Prompt Template
Description   : Demonstrates dynamic prompt generation using
                LangChain PromptTemplate and ChatOpenAI.
Author        : Ram
Created Date  : 28-Dec-2026
Last Updated  : 28-Dec-2026

Demonstration:
- Creates a prompt template with a dynamic {topic} variable.
- Captures user input at runtime.
- Formats the prompt using prompt_template.invoke().
- Sends the formatted prompt to ChatOpenAI.
- Displays the AI-generated response.

Note:
This program demonstrates dynamic prompt generation
and LLM integration using LangChain.
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.prompts import PromptTemplate

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('MODEL')

llm = ChatOpenAI(
    model = MODEL,
    api_key = OPENAI_API_KEY,

)

# system_message = SystemMessage(content='you act as Senior Python Developer and you are responsible to answer the related to Python Topics only')
prompt_template = PromptTemplate.from_template("Explain about {topic} just in 5 points")
query = input('Enter Topic: ')

template_result = prompt_template.invoke(
    {
        'topic': query,
    }
)
print(template_result)

response = llm.invoke(template_result)

print('Details: ',response.content)

"""
Code Explanation:

1. load_dotenv() loads environment variables from the .env file.
2. os.getenv() retrieves the API key and model name.
3. ChatOpenAI() initializes the LangChain chat model.
4. PromptTemplate.from_template() creates a reusable prompt template.
5. {topic} acts as a dynamic placeholder in the template.
6. input() captures the topic from the user.
7. prompt_template.invoke() replaces the placeholder with the user input.
8. The result is a StringPromptValue containing the formatted prompt.
9. llm.invoke() sends the formatted prompt to the LLM.
10. response.content extracts the AI-generated response.

Note: PromptTemplate handles prompt formatting, while ChatOpenAI
handles communication with the LLM.
"""