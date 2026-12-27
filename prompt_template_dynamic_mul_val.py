
"""
Project       : Dynamic Prompt Template - Multiple Variables
Description   : Demonstrates dynamic prompt generation using multiple
                input variables with LangChain PromptTemplate.
Author        : Ram
Created Date  : 28-Dec-2026
Last Updated  : 28-Dec-2026

Demonstration:
- Creates a prompt template with three dynamic variables.
- Captures topic, language, and number of points from the user.
- Formats the prompt using prompt_template.invoke().
- Passes the formatted prompt to ChatOpenAI.
- Generates a response in the requested language and number of points.
- Displays the AI-generated response.

Note:
Demonstrates handling multiple dynamic input variables
and integrating PromptTemplate with an LLM.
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
prompt_template = PromptTemplate.from_template("Explain about {topic} in {language} language just in {point} points")
query = input('Enter Topic: ')
language = input('Enter Language: ')
point = input('Enter No. of Point: ')

template_result = prompt_template.invoke(
    {
        'topic': query,
        'point': point,
        'language': language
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
5. {topic}, {language}, and {point} are dynamic placeholders.
6. input() captures the topic, language, and number of points from the user.
7. prompt_template.invoke() replaces all placeholders with user-provided values.
8. The result is a StringPromptValue containing the formatted prompt.
9. llm.invoke() sends the formatted prompt to the LLM.
10. response.content extracts the AI-generated response.

Note:
PromptTemplate handles multiple dynamic input variables,
while ChatOpenAI communicates with the LLM to generate the response.
"""