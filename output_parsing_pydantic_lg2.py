"""
Project       : LangChain Structured Output with Pydantic
Description   : Demonstrates structured and unstructured LLM
                responses using Pydantic field descriptions,
                validation constraints and list fields.
Author        : Ram
Created Date  : 02-Jan-2027
Last Updated  : 02-Jan-2027

Demonstration:
- Loads API credentials and model configuration from the .env file.
- Initializes the ChatOpenAI model.
- Defines system instructions for a Python assistant.
- Captures a Python-related question from the user.
- Defines StudentQuestion using a Pydantic model.
- Defines topic, importance, answer and suggestion fields.
- Applies validation constraints to the importance field.
- Defines suggestion as a list of strings.
- Configures structured output using with_structured_output().
- Inspects the RunnableSequence type and internal representation.
- Executes the structured-output pipeline.
- Receives the response as a StudentQuestion instance.
- Displays individual structured response fields.
- Executes the LLM separately without structured output.
- Compares structured and unstructured LLM responses.

Note:
Demonstrates Pydantic-based structured output generation,
field constraints and list handling in LangChain.
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from pydantic import BaseModel, Field

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('MODEL')

llm = ChatOpenAI(
        model = MODEL,
        api_key = OPENAI_API_KEY,
    )

system_message = SystemMessage(content="""

you act as a senior python developer

Rules:
1. Answer only python related question else say I'm trained with python skills only.
2. Always give answer in bullet points only max point shoulb be less than or equal to 5.
3. Bases on their currect quesiton you can suggest 2 relavant quesiton to user.

""")

query = input('Ask anyting from PYTHON: ')
human_message = HumanMessage(content=query)

class StudentQuestion(BaseModel):
    topic : str = Field(description='Subject of the student question')
    important : int = Field(default = 0,ge=0,le=5, description='Rate the importance of the question for interviews out of 5')
    answer : str = Field(description = 'Give the detials answer of student question')
    suggestion : list[str] = Field(description = 'Give the suggestion ')


llm_with_structured_output = llm.with_structured_output(StudentQuestion,
                                                        include_raw = False) # will use True in next program here just defined default values..

print('='*20+'Structured Output'+'='*20)
print('\n\n')
print('TYPE : ',type(llm_with_structured_output))# TYPE :  <class 'langchain_core.runnables.base.RunnableSequence'>
print('\n\n')
print(llm_with_structured_output)

print('\n\n')
structured_output = llm_with_structured_output.invoke([system_message,human_message])
print('TYPE: ', type(structured_output)) # TYPE:  <class '__main__.StudentQuestion'>

print('TOPIC: ',structured_output.topic,'\n')
print('IMPORTANT: ',structured_output.important,'\n')
print('ANSWER: ',structured_output.answer)
print('SUGGESTION: ',structured_output.suggestion)

print('\n\n')
print('='*20+'UNStructured Output'+'='*20)

unstructured_output = llm.invoke([system_message,human_message])
print('TYPE: ', type(unstructured_output))
print('\n\n')
print('OUTPUT: ', unstructured_output)

"""
Code Explanation:

1. load_dotenv() loads environment variables from the .env file.

2. os.getenv() retrieves the API key and model name.

3. ChatOpenAI() initializes the LangChain chat model.

4. SystemMessage() defines the assistant's role and response rules.

5. input() captures the user's Python-related question.

6. HumanMessage() represents the user's question.

7. StudentQuestion inherits from BaseModel and defines
   the expected structure of the LLM response.

8. Field() adds descriptions and configuration metadata
   to the Pydantic model fields.

9. topic: str defines the question topic as a string.

10. important: int defines the importance score as an integer.
    ge=0 and le=5 restrict the allowed value between 0 and 5.

11. answer: str defines the detailed answer field.

12. suggestion: list[str] defines a list containing
    multiple string-based suggestions.

13. llm.with_structured_output() configures the LLM
    to generate responses following the StudentQuestion schema.

14. type() identifies the configured runnable's Python type.

15. Printing llm_with_structured_output displays its
    internal RunnableSequence composition.

16. structured_output.invoke() executes the runnable pipeline
    and returns a StudentQuestion instance.

17. The topic, important, answer and suggestion attributes
    access individual fields of the structured response.

18. llm.invoke() independently invokes the chat model
    without the structured-output configuration.

19. The unstructured invocation returns an AIMessage object.

Note:
RunnableSequence represents a composition of runnable steps.
The Pydantic model defines the expected structured output,
while Field() provides metadata and validation constraints.

include_raw=False returns the parsed Pydantic object directly.
"""