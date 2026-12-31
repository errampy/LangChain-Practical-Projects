"""
Project       : LangChain Structured Output with Pydantic
Description   : Demonstrates generating structured LLM responses
                using a Pydantic model and inspecting the result.
Author        : Ram
Created Date  : 01-Jan-2027
Last Updated  : 01-Jan-2027

Demonstration:
- Loads API credentials and model configuration from the .env file.
- Defines a Student Pydantic model with name, age and course fields.
- Initializes the ChatOpenAI model.
- Configures structured output using with_structured_output().
- Sends an unstructured natural language input to the LLM.
- Receives the response as a Student Pydantic model instance.
- Inspects the returned object's type.
- Accesses individual Student model attributes.
- Converts the Pydantic model into a Python dictionary.
- Converts the Pydantic model into a JSON string.
- Verifies the data types of the serialized outputs.

Note:
Demonstrates Pydantic-based structured output generation
and serialization in LangChain.
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from pydantic import BaseModel

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('MODEL')

class Student(BaseModel):
    name : str
    age : str
    course : str


llm = ChatOpenAI(
    model = MODEL,
    api_key = OPENAI_API_KEY
)

structured_output = llm.with_structured_output(Student)
result = structured_output.invoke('Ram is good boy and his age is 22 and learning langchain')
print(type(result)) # <class '__main__.Student'>
print(result) # name='Ram' age='22' course='LangChain'
print(result.name) # Ram
print(result.age) # 22
print(result.course) # LangChain
print(result.model_dump()) # {'name': 'Ram', 'age': '22', 'course': 'LangChain'}
print(type(result.model_dump())) # <class 'dict'>
print(result.model_dump_json()) # {"name":"Ram","age":"22","course":"LangChain"}
print(type(result.model_dump_json())) # <class 'str'>

"""
Code Explanation:

1. load_dotenv() loads environment variables from the .env file.
2. os.getenv() retrieves the API key and model name.
3. Student inherits from BaseModel, defining the expected
   structure of the LLM response.
4. name, age and course define the expected Student fields.
5. ChatOpenAI() initializes the LangChain chat model.
6. llm.with_structured_output(Student) configures the LLM
   to generate responses following the Student schema.
7. structured_output.invoke() sends the natural language
   input to the LLM and obtains structured output.
8. type(result) identifies the returned object's type.
9. result.name, result.age and result.course access
   individual attributes of the Student instance.
10. result.model_dump() converts the Pydantic model
    instance into a Python dictionary.
11. type(result.model_dump()) verifies the dictionary type.
12. result.model_dump_json() converts the Pydantic model
    instance into a JSON-formatted string.
13. type(result.model_dump_json()) verifies the string type.

Note:
with_structured_output() uses the Pydantic model as the
expected output schema. model_dump() and model_dump_json()
provide different serialization formats.
"""