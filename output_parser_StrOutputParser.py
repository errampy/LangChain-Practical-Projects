"""
Project       : StrOutputParser with ChatPromptTemplate
Description   : Demonstrates the use of StrOutputParser to extract
                plain text from an LLM response.
Author        : Ram
Created Date  : 30-Dec-2026
Last Updated  : 30-Dec-2026

Demonstration:
- Loads API credentials and model configuration from the .env file.
- Initializes the StrOutputParser.
- Creates a dynamic chat prompt using ChatPromptTemplate.
- Captures topic and language from the user.
- Formats the prompt using template.invoke().
- Initializes the ChatOpenAI model.
- Sends the formatted prompt to the LLM.
- Receives the response as an AIMessage object.
- Extracts generated text using response.content.
- Applies StrOutputParser to the AIMessage response.
- Displays the parsed output and verifies its data type.

Note:
Demonstrates standalone StrOutputParser usage and
comparison with direct content extraction.
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()
parser = StrOutputParser()
print('parser ',parser)
print('type of parser', type(parser))
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('MODEL')

llm = ChatOpenAI(model = MODEL, api_key = OPENAI_API_KEY)

template = ChatPromptTemplate.from_messages(
    [
        ('system','you act as engilsh tutor'),
        ('human','what is the {topic} and explain in {language} language? in 2 words')
    ],
)
topic = input('Enter Topic: ')
language = input('Enter Language: ')

prompt = template.invoke(
    {
        'topic':topic,
        'language':language
    }
)

response = llm.invoke(prompt)

print(type(response))
print(response.content)

print('='*30)
# apply Str parcing

output = parser.invoke(response)
print(type(output))
print(output)

"""
Code Explanation:

1. load_dotenv() loads environment variables from the .env file.
2. StrOutputParser() initializes the string output parser.
3. type(parser) identifies the parser object's Python type.
4. os.getenv() retrieves the API key and model name.
5. ChatOpenAI() initializes the LangChain chat model.
6. ChatPromptTemplate.from_messages() creates a reusable
   chat prompt template with system and human messages.
7. input() captures the topic and language from the user.
8. template.invoke() replaces the dynamic placeholders
   and returns a ChatPromptValue.
9. llm.invoke() sends the formatted prompt to the LLM.
10. response stores the generated AIMessage object.
11. response.content extracts the generated text directly.
12. parser.invoke(response) applies StrOutputParser
    and extracts the response as a Python string.
13. type(output) verifies the parsed output data type.
14. print() displays the generated and parsed responses.

Note:
Both response.content and StrOutputParser return a string.
StrOutputParser provides a reusable parsing component
that can later be integrated into LCEL pipelines.
"""