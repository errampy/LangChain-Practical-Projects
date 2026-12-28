"""
Project       : ChatPromptTemplate - Message Formats
Description   : Demonstrates two approaches to creating chat prompt
                templates using LangChain.
Author        : Ram
Created Date  : 29-Dec-2026
Last Updated  : 29-Dec-2026

Demonstration:
- Creates chat prompt templates using ChatPromptTemplate.from_messages().
- Demonstrates using SystemMessage, HumanMessage, and AIMessage objects.
- Demonstrates defining messages using role/content tuples.
- Explores system, human, and AI message roles.
- Inspects messages stored in the chat prompt template.
- Uses invoke() to generate formatted chat messages.
- Examines the resulting message types and their content.

Note:
This program demonstrates chat prompt creation and message
inspection. It does not communicate with an LLM.
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage,  HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('MODEL')

way = int(input('Enter 2 for Role Based and 1 for Not Role Based : '))
if way == 1:
    chat_prompt_template = ChatPromptTemplate.from_messages(
        [
        SystemMessage(content="you act as senior ai engineer"),
        HumanMessage(content='What is Meanign Of AI?'),
        AIMessage(content='Airtificial Intelligence'),
        HumanMessage(content='How to use AI?')
        ]
    )

    # print('chat_prompt_template ',chat_prompt_template)
    # print('chat_prompt_template ',type(chat_prompt_template))
    # print('chat_prompt_template ',type(chat_prompt_template).__name__)

    # print all the message type and their content

    for msg in chat_prompt_template.messages:
        print(type(msg).__name__+' : '+msg.content)

elif way == 2:
    
    chat_prompt_template = ChatPromptTemplate.from_messages(
        [
        ('system',"you act as AI engineer"),
        ('human','What is Meanign Of Gen AI?'),
        ('ai','Airtificial Intelligence'),
        ('human','How to use Agentic AI?')
        ]
    )

    # print('chat_prompt_template ',chat_prompt_template)
    # print('chat_prompt_template ',type(chat_prompt_template))
    # print('chat_prompt_template ',type(chat_prompt_template).__name__)

    final_prompt = chat_prompt_template.invoke({})
    print('final_prompt ',final_prompt)
    # print all the message type and their content

    for msg in final_prompt.messages:
        print(type(msg).__name__+' : '+msg.content)

"""
Code Explanation:

1. load_dotenv() loads environment variables from the .env file.
2. os.getenv() retrieves the API key and model name.
3. input() allows the user to select between two approaches.

4. In Approach 1:
   - ChatPromptTemplate.from_messages() creates a chat prompt template.
   - SystemMessage defines the assistant's role and behaviour.
   - HumanMessage represents user messages.
   - AIMessage represents previous AI responses.
   - chat_prompt_template.messages accesses the messages stored in the template.

5. In Approach 2:
   - Messages are defined using role/content tuples.
   - The system, human, and AI roles identify the message types.
   - invoke({}) formats the chat prompt.
   - final_prompt.messages retrieves the formatted message objects.

6. type(msg).__name__ identifies the message class.
7. msg.content retrieves the content of each message.

Note:
Both approaches create chat prompt templates, but use different
message definition formats. No LLM invocation is performed.
"""