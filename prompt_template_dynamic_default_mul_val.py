"""
Project       : Prompt Template - Partial Variables
Description   : Demonstrates two approaches to supplying default
                values in LangChain PromptTemplate.
Author        : Ram
Created Date  : 28-Dec-2026
Last Updated  : 28-Dec-2026

Demonstration:
- Creates a prompt template using PromptTemplate.from_template().
- Demonstrates supplying default values using Python techniques.
- Uses Python's or operator to handle empty user inputs.
- Demonstrates LangChain's partial_variables feature.
- Captures dynamic input from the user.
- Formats the prompt using prompt_template.invoke().
- Converts the formatted prompt into a string using to_string().

Note:
Demonstrates the difference between handling default values
using Python and LangChain's partial_variables.
No LLM API call is made.
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.prompts import PromptTemplate

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('MODEL')



way = input("Enter python or langchain : ")

if way.lower() == 'python':
    ## WAY - 1 (BY USING PYTHON TECHNIQUE SUPPORT)
    prompt_template = PromptTemplate.from_template(
        "Explain the {topic} at {level} level",
    )

    # by using python itselt

    topic = input("Enter topic: ") or 'Python'
    level = input('Enter Level: ') or "Medium"



    final_prompt = prompt_template.invoke(
        {
            'topic':topic,
            'level':level
        }
    )

    print('final_prompt ',final_prompt.to_string())
elif way.lower() == 'langchain':
    ## WAY - 2 (BY USING LANGCHAIN SUPPORT)

    prompt_template = PromptTemplate.from_template(
        "Explain the {topic} at {level} level",
        partial_variables = {
            'topic':'Python',
            'level': 'Medium'
        }
    )

    # by using python itselt

    topic = input("Enter topic: ")



    final_prompt = prompt_template.invoke(
        {
            'topic':topic,
        }
    )

    print('final_prompt ',final_prompt.to_string())
else:
    print('FAILED, you would have enter correct value eighter ')
    print('python or langchain')

"""
Code Explanation:

1. load_dotenv() loads environment variables from the .env file.
2. os.getenv() retrieves the API key and model name.
3. input() captures the user's choice between Python and LangChain approaches.
4. PromptTemplate.from_template() creates a reusable prompt template.
5. In the Python approach:
   - input() captures topic and level from the user.
   - The or operator provides default values when inputs are empty.
   - invoke() supplies both variables to the prompt template.
6. In the LangChain approach:
   - partial_variables defines default values directly in the template.
   - input() captures the dynamic topic from the user.
   - invoke() supplies the remaining required variable.
7. to_string() converts the formatted prompt into a plain string.
8. The else block handles invalid user selections.

Note:
Python handles default values in the first approach,
whereas LangChain's partial_variables handles predefined
values in the second approach.
"""