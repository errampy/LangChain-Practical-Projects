"""
Project       : Basic Prompt Template
Description   : Demonstrates how to create and use LangChain PromptTemplate.
Author        : Ram
Created Date  : 28-Dec-2026
Last Updated  : 28-Dec-2026

Demonstration:
- Creates a prompt template using PromptTemplate.from_template().
- Identifies dynamic input variables using input_variables.
- Supplies values using invoke().
- Retrieves the formatted prompt using result.text.
- Examines the returned StringPromptValue object.

Note:
No LLM API call is made. This program only formats prompts.
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage
from langchain_core.prompts import PromptTemplate

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

print('='*30+'Create Prompt Template'+'='*30)
prompt_template = PromptTemplate.from_template(
    "Explain {topic} in simple english"
)
print(type(prompt_template)) # <class 'langchain_core.prompts.prompt.PromptTemplate'>
print(prompt_template) # input_variables=['topic'] input_types={} partial_variables={} template='Explain {topic} in simple english'
print(prompt_template.input_variables) # ['topic']

print('='*30+'Set Prompt Template Value'+'='*30)

result = prompt_template.invoke(
    {
        'topic':'Python'
    }
)
print('result ', result)# result  text='Explain Python in simple english'
print(result.text) # Explain Python in simple english
print(type(result)) # <class 'langchain_core.prompt_values.StringPromptValue'>


"""
Code Explanation:
1. PromptTemplate.from_template() creates a prompt template.
2. {topic} acts as a dynamic placeholder.
3. input_variables identifies the required input variables.
4. invoke() supplies values to the template.
5. StringPromptValue is the object returned by invoke().
6. result.text extracts the formatted prompt as a string.

Note: This program only formats the prompt. It does not invoke an LLM.
"""