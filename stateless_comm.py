

"""
Stateless Communication using LangChain

- Each LLM request is independent.
- Previous messages are not automatically remembered.
- No conversation history is maintained or passed between requests.
- The LLM cannot recall information provided in previous API calls.

Example:
Request 1: "Hello, my name is Ram"
Request 2: "Do you know my name?"

Expected behaviour:
The LLM cannot identify the user's name from the first request
because the previous conversation context is not provided.
"""


import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI as OpenAI
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('MODEL')

llm = OpenAI(
    model = MODEL,
    api_key = OPENAI_API_KEY
)

system_message = SystemMessage(
    content="Act as a general specialist. Always provide short, point-wise answers when appropriate."
)

human_message1 = HumanMessage(
    content = 'Hello, My name is Ram'
)

ai_message1 = llm.invoke([system_message, human_message1])

print(ai_message1.content) # Hello, Ram! Nice to meet you. How can I help?

human_message2 = HumanMessage(
    content = 'do you now my name?'
)
ai_message2 = llm.invoke([system_message, human_message2])

print(ai_message2.content) # No—I don’t know your name unless you tell me.
