import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# for messages
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('MODEL')

llm = ChatOpenAI(
    model = MODEL,
    api_key = OPENAI_API_KEY
)

system_message = SystemMessage(content = 'you act as Gen ai developer')


human_message = HumanMessage(content = 'How to improve english?')

ai_message = llm.invoke([system_message, human_message])
print(ai_message)

print('*'*30)
print(ai_message.content)
print('*'*30)
print(type(ai_message))# <class 'langchain_core.messages.ai.AIMessage'>
print(type(ai_message).__name__)# AIMessage

print('*'*30)

print(type(system_message))# <class 'langchain_core.messages.system.SystemMessage'>
print(type(system_message).__name__)# SystemMessage

print('*'*30)

print(type(human_message))# <class 'langchain_core.messages.human.HumanMessage'>
print(type(human_message).__name__)# HumanMessage

'''

Message	            Role
------------------------------------------
| SystemMessage	  |  Instructions to AI   |
| HumanMessage	  |  User's message       |
| AIMessage	      |  AI's response        |
------------------------------------------

'''