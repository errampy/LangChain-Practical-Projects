"""
Project       : JSON-Structured Prompting with ChatPromptTemplate
Description   : Demonstrates how to instruct an LLM to generate
                JSON-formatted responses using ChatPromptTemplate.
Author        : Ram
Created Date  : 30-Dec-2026
Last Updated  : 30-Dec-2026

Demonstration:
- Loads API credentials and model configuration from the .env file.
- Initializes the ChatOpenAI model.
- Creates a chat prompt using ChatPromptTemplate.
- Defines the assistant's role using SystemMessage.
- Instructs the LLM to return JSON with specified fields.
- Provides the question using HumanMessage.
- Formats the chat prompt using template.invoke().
- Sends the formatted prompt to the LLM.
- Receives the generated response as an AIMessage object.
- Extracts the JSON-formatted text using response.content.

Note:
Demonstrates JSON-structured prompting through system instructions.
The generated JSON is returned as a Python string.
This program does not perform JSON parsing or schema validation.
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('MODEL')

llm = ChatOpenAI(
    model = MODEL,
    api_key = OPENAI_API_KEY
)

template = ChatPromptTemplate.from_messages(
    [
        SystemMessage("""
        You are a Senior LangChain Developer.

        Return only a valid JSON object with the following fields:
        - topic_name
        - short_description
        - detail_description

        Do not include Markdown code fences or additional explanations.
        """),
        HumanMessage("What is JSON-structured prompting?")
    ]

)

prompt = template.invoke({})

print('prompt ', prompt)

response = llm.invoke(prompt)

print('=============Output=============')
print(response.content)


'''

=============Output=============
{
  "topic_name": "JSON-Structured Prompts",
  "short_description": "A JSON-structured prompt organizes instructions and input data into clearly named fields so an AI model can interpret them consistently.",
  "detail_description": "A JSON-structured prompt is a prompt represented as a JSON object, often with fields such as \"role\", \"instructions\", \"context\", and \"input\". This makes prompts easier to validate, reuse, and build into applications. For example: {\"role\":\"You are a helpful assistant.\",\"instructions\":\"Summarize the text in one sentence.\",\"input\":\"...\"}. JSON formatting can clarify the prompt's components, but it does not by itself guarantee that the model's response will also be valid JSON; that must be requested or enforced separately."
}

'''

"""
Code Explanation:

1. load_dotenv() loads environment variables from the .env file.

2. os.getenv() retrieves the API key and model name.

3. ChatOpenAI() initializes the LangChain chat model.

4. ChatPromptTemplate.from_messages() creates a reusable
   chat prompt template using system and human messages.

5. SystemMessage() defines the assistant's role and instructs
   the LLM to return a JSON-formatted response.

6. The system message specifies three expected JSON fields:
   topic_name, short_description and detail_description.

7. HumanMessage() provides the actual question to the LLM.

8. template.invoke({}) formats the chat prompt and returns
   a ChatPromptValue containing the formatted messages.

9. llm.invoke(prompt) sends the formatted prompt to the LLM.

10. response stores the generated AIMessage object.

11. response.content extracts the generated JSON-formatted
    response as a Python string.

Note:
The LLM is instructed to generate JSON-formatted text.
However, this program does not validate the JSON structure
or convert the response into a Python dictionary.
"""