"""
Project       : LangChain Structured Output with Teacher Model
Description   : Demonstrates extracting teacher information
                using Pydantic structured output with multiple
                field types, including a list of strings.
Author        : Ram
Created Date  : 01-Jan-2027
Last Updated  : 01-Jan-2027

Demonstration:
- Loads environment variables from the .env file.
- Defines a Teacher Pydantic model.
- Declares name as a string field.
- Declares exp as an integer field.
- Declares subject as a list of strings.
- Initializes the ChatOpenAI model.
- Configures structured output using the Teacher model.
- Captures teacher information from user input.
- Sends the input to the LLM for structured extraction.
- Receives the response as a Teacher model instance.
- Displays the raw input and structured response.
- Accesses and displays individual teacher attributes.

Note:
Demonstrates extracting structured information from
natural language input using Pydantic and LangChain.
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from pydantic import BaseModel

load_dotenv()

class Teacher(BaseModel):
    name : str
    exp : int
    subject : list[str]

llm = ChatOpenAI(
    model = os.getenv('MODEL'),
    api_key = os.getenv('OPENAI_API_KEY')
)

structured_output = llm.with_structured_output(Teacher)

text = input('Enter Teach Details: ') 

result = structured_output.invoke(text)
print('Raw Text: ',text) # Raw Text:  Faculty name is Ram and he has 6 years of exp in Industry and he handles various subject like python, django, rest api, ai , ml , dl etc.
print(type(result)) # <class '__main__.Teacher'>
print(result) # name='Ram' exp=6 subject=['Python', 'Django', 'REST API', 'AI', 'ML', 'DL']

print('='*10+'Teacher Details'+'='*10)

print('Name: ',result.name) # Name:  Ram
print('Experience: ',result.exp) # Experience:  6
print('Subject: ',result.subject) # Subject:  ['Python', 'Django', 'REST API', 'AI', 'ML', 'DL']

"""
Code Explanation:

1. load_dotenv() loads environment variables from the .env file.
2. Teacher inherits from BaseModel, defining the expected
   structure of the teacher information.
3. name: str defines the teacher's name as a string.
4. exp: int defines the teacher's experience as an integer.
5. subject: list[str] defines a list containing subject names.
6. ChatOpenAI() initializes the LangChain chat model using
   the model name and API key from environment variables.
7. llm.with_structured_output(Teacher) configures the LLM
   to generate output following the Teacher schema.
8. input() captures teacher information from the user.
9. structured_output.invoke(text) sends the input to the LLM
   and extracts the information into the Teacher schema.
10. type(result) identifies the returned object's type.
11. result displays the structured Teacher model instance.
12. result.name accesses the teacher's name.
13. result.exp accesses the teacher's experience.
14. result.subject accesses the list of subjects.
15. print() displays the extracted teacher information.

Note:
Pydantic structured output supports different field types,
including strings, integers and lists.
The LLM extracts information and returns it according
to the defined Pydantic model schema.
"""
