import os
from dotenv import load_dotenv

load_dotenv()
from agents.llm_client import Anthropic

client = Anthropic()
print(f"API Key config: {client._openai_client.api_key[:5] if client._openai_client.api_key else 'None'}")

resp = client.messages.create(
    model='nvidia/nemotron-3-super-120b-a12b', 
    max_tokens=10, 
    messages=[{'role': 'user', 'content': 'hi'}]
)
print('Success', resp.content[0].text)
