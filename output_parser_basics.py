"""
Project       : LLM Response and Metadata Inspection
Description   : Demonstrates LLM invocation and inspection of
                AIMessage response, generated content and metadata.
Author        : Ram
Created Date  : 30-Dec-2026
Last Updated  : 30-Dec-2026

Demonstration:
- Loads API credentials and model configuration from the .env file.
- Initializes the ChatOpenAI model.
- Creates a prompt using PromptTemplate.
- Formats the prompt using prompt_template.invoke().
- Sends the formatted prompt to the LLM.
- Receives and displays the AIMessage response object.
- Extracts the generated text using response.content.
- Retrieves input, output and total token usage.
- Retrieves the model name from response metadata.

Note:
Demonstrates LLM response inspection and metadata extraction.
This program does not implement an Output Parser.
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('MODEL')

llm = ChatOpenAI(
    model = MODEL,
    api_key = OPENAI_API_KEY
)

prompt_template = PromptTemplate.from_template('What is the python give me answer in 5 points')
prompt = prompt_template.invoke({})

response = llm.invoke(prompt)
print('='*30+'Response Parameter'+'='*30)
print(response)
print('='*30)
print(response.content)
print('get Input token: ', response.usage_metadata.get('input_tokens'))
print('get Output token: ', response.usage_metadata.get('output_tokens'))
print('get Total token: ', response.usage_metadata.get('total_tokens'))
print('get Model name: ', response.response_metadata.get('model_name'))

'''
content='
1. **Python** is a popular, high-level programming language.\n
2. Its syntax is designed to be readable and relatively easy to learn.\n
3. It is used for web development, automation, data analysis, and artificial intelligence.\n
4. Python runs on common operating systems, including Windows, macOS, and Linux.\n
5. It has a large collection of libraries and a supportive community.'
additional_kwargs={'refusal': None} 
response_metadata={
    'token_usage': {
            'completion_tokens': 129, 'prompt_tokens': 17, 'total_tokens': 146, 

            'completion_tokens_details': {
                'accepted_prediction_tokens': 0, 'audio_tokens': 0, 'reasoning_tokens': 41, 
                'rejected_prediction_tokens': 0
                }, 

            '   prompt_tokens_details': {
                    'audio_tokens': 0, 'cached_tokens': 0, 'cache_write_tokens': 0
                    }
        }, 
        'model_name': 'gpt-6-luna', 
        'system_fingerprint': None, 'id': 'chatcmpl-F0WrbfDxVwT1X5d9Aasu7L57RIAnv', 
        'service_tier': 'default', 'finish_reason': 'stop', 'logprobs': None} 
        id='run--76910edc-3b30-464a-9997-d05a9ffb197a-0' 

        usage_metadata={
        'input_tokens': 17, 'output_tokens': 129, 'total_tokens': 146, 
        
        'input_token_details': {'audio': 0, 'cache_read': 0}, 
        
        'output_token_details': {'audio': 0, 'reasoning': 41}
        
        }

'''

"""
Code Explanation:

1. load_dotenv() loads environment variables from the .env file.
2. os.getenv() retrieves the API key and model name.
3. ChatOpenAI() initializes the LangChain chat model.
4. PromptTemplate.from_template() creates a prompt template.
5. prompt_template.invoke({}) formats the prompt.
6. llm.invoke(prompt) sends the formatted prompt to the LLM.
7. response stores the returned AIMessage object.
8. response.content extracts the generated text.
9. response.usage_metadata provides token usage information.
10. response.response_metadata provides model metadata.
11. get() retrieves individual values from the metadata dictionaries.

Note:
The LLM returns an AIMessage object.
The content attribute extracts its text response.
No Output Parser is used in this program.
"""