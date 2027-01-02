
"""
Project       : Pydantic Structured Output with EmailStr
Description   : Demonstrates extracting structured resume information
                using LangChain, Pydantic and EmailStr validation.
Author        : Ram
Created Date  : 02-Jan-2027
Last Updated  : 02-Jan-2027

Demonstration:
- Loads API credentials and model configuration from the .env file.
- Defines StudentResume using Pydantic BaseModel.
- Defines fields with different data types and validation constraints.
- Uses Literal to restrict the allowed gender values.
- Uses EmailStr to validate email address formats.
- Defines a default email value.
- Initializes the ChatOpenAI model.
- Captures resume information from the user.
- Creates a resume extraction prompt using PromptTemplate.
- Formats the prompt using prompt_template.invoke().
- Configures structured output using with_structured_output().
- Enables include_raw=True to inspect raw and parsed responses.
- Executes the structured-output runnable.
- Displays the raw AIMessage response.
- Displays the parsed StudentResume instance.
- Checks whether a parsing error occurred.

Note:
Demonstrates Pydantic field validation, email validation,
PromptTemplate integration and structured output inspection.
"""

import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field, EmailStr
from typing import Literal
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('MODEL')

class StudentResume(BaseModel):
    name : str = Field(description='name of the student')
    age : int = Field(ge=18,le=50)
    gender : Literal[
        'Male','Female','Other'
    ] = Field(description='select valid gender')
    email : EmailStr = Field(default='noemail@noemail.com',)
    skills : list[str] = Field(description="list of skills of the students")
    location : str
    experience : int
    role : list[str]
    

llm = ChatOpenAI(model=MODEL, api_key = OPENAI_API_KEY)
print('TYPE: ', type(llm)) # TYPE:  <class 'langchain_openai.chat_models.base.ChatOpenAI'>

text = input('Enter you Resuem content: ')

prompt = f"""
You are an expert Resume Information Extraction Assistant.

Your task is to extract student resume information from the user's input.

Rules:
1. Extract the student's name, age, email, skills, location,
   professional experience, and preferred job roles.
2. Extract only information explicitly provided by the user.
3. Do not invent, assume, or generate missing information.
4. If email is not provided, use the default email value defined in the schema.
5. Return skills as a list of strings.
6. Return preferred job roles as a list of strings.
7. Return professional experience as an integer representing years.
8. Follow the provided Pydantic schema for the output structure.
9. Return only the structured resume information without additional explanations.

TEXT

{text}
"""
prompt_template = PromptTemplate.from_template(prompt)
print('TYPE: ',type(prompt_template)) # TYPE:  <class 'langchain_core.prompts.prompt.PromptTemplate'>
print('TEMPLATE: ',prompt_template)
final_prompt = prompt_template.invoke({'text':text})

llm_runnable_sequence = llm.with_structured_output(StudentResume,include_raw=True) # Mainly use for debugging purpose  and output contains raw, parsed and parsing_error in dict
print('TYPE: ', type(llm_runnable_sequence)) # TYPE:  <class 'langchain_core.runnables.base.RunnableSequence'>

# result = llm_runnable_sequence.invoke(prompt_template,include_raw=False) # This is default
result_dict = llm_runnable_sequence.invoke(final_prompt) 

print('TYPE: ',type(result_dict))
print('result_dict: ',result_dict)
print('RAW: ',result_dict.get('raw'))
print('PARSED: ',result_dict.get('parsed'))
print('PARSING_ERROR: ',result_dict.get('parsing_error'))


"""
Code Explanation:

1. load_dotenv() loads environment variables from the .env file.
2. os.getenv() retrieves the API key and model name.
3. StudentResume inherits from BaseModel and defines the
   expected structure of the extracted resume information.
4. Field() provides field descriptions, default values
   and validation constraints.
5. Literal restricts gender to Male, Female or Other.
6. EmailStr validates the email address format.
7. ChatOpenAI() initializes the LangChain chat model.
8. input() captures resume information from the user.
9. PromptTemplate.from_template() creates a reusable prompt template.
10. prompt_template.invoke() formats the prompt and returns
    a StringPromptValue.
11. llm.with_structured_output() configures the LLM to generate
    responses following the StudentResume Pydantic schema.
12. include_raw=True configures the runnable to return a
    dictionary containing raw, parsed and parsing_error.
13. llm_runnable_sequence.invoke() executes the structured-output
    pipeline using the formatted prompt.
14. result_dict stores the returned dictionary.
15. result_dict.get('raw') retrieves the original AIMessage.
16. result_dict.get('parsed') retrieves the parsed StudentResume
    Pydantic model instance.
17. result_dict.get('parsing_error') retrieves the parsing
    exception if one occurs, otherwise returns None.

Note:
EmailStr validates email format but does not verify whether
the email address was actually provided by the user.

include_raw=True is useful for inspecting the original
LLM response and the structured parsing result.
"""
