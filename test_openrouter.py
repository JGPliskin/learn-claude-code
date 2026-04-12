import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

print(f"API Key exists: {bool(api_key)}")

try:
    client = Anthropic(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
        default_headers={
            "HTTP-Referer": "http://localhost",
            "X-Title": "Test",
        }
    )
    resp = client.messages.create(
        model=os.getenv("MODEL_ID", "nvidia/nemotron-3-super-120b-a12b"),
        max_tokens=10,
        messages=[{"role": "user", "content": "hi"}],
    )
    print("Test 1 (Standard V1 Endpoint) Success!")
    print(resp.content[0].text)
except Exception as e:
    print(f"Test 1 Error: {e}")
