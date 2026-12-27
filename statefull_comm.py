
"""
Stateful Communication using LangChain

- Maintains conversation history between LLM requests.
- Previous HumanMessage and AIMessage are stored.
- Previous messages are passed along with the new user input.
- LLM uses the provided conversation history to understand context.
- Allows the LLM to recall information from previous interactions.

Example:
Request 1: "Hello, my name is Ram"
Request 2: "Do you know my name?"

Expected behaviour:
LLM remembers the name Ram because previous conversation
messages are included in the second request.

Note: Conversation history is maintained by the application,
not automatically by the LLM.
"""


import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('MODEL')

llm = ChatOpenAI(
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

print(ai_message1.content) # Hello, Ram! How can I help you today?

human_message2 = HumanMessage(
    content = 'do you now my name?'
)
ai_message2 = llm.invoke([system_message, human_message1, ai_message1, human_message2])

print(ai_message2.content) # Yes—you told me your name is Ram.
