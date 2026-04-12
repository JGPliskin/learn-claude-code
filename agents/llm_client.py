import json
import os

from openai import APIError as OpenAIAPIError
from openai import OpenAI

APIError = OpenAIAPIError

class Block:
    def __init__(self, type, text=None, id=None, name=None, input=None):
        self.type = type
        self.text = text
        self.id = id
        self.name = name
        self.input = input

class AnthropicMessage:
    def __init__(self, msg, finish_reason):
        self.stop_reason = "tool_use" if finish_reason == "tool_calls" else "stop"
        self.content = []
        if msg.content:
            self.content.append(Block(type="text", text=msg.content))
        if hasattr(msg, "tool_calls") and msg.tool_calls:
            for tc in msg.tool_calls:
                try:
                    args = json.loads(tc.function.arguments)
                except:
                    args = {}
                self.content.append(Block(type="tool_use", id=tc.id, name=tc.function.name, input=args))

class MessagesRouter:
    def __init__(self, client):
        self.client = client
        
    def create(self, model, messages, max_tokens=8000, system=None, tools=None):
        oai_messages = []
        if system:
            oai_messages.append({"role": "system", "content": system})
            
        for m in messages:
            role = m["role"]
            content = m["content"]
            
            # Translate message content
            if role == "user" and isinstance(content, list):
                oai_content = []
                tool_messages = []
                for part in content:
                    if isinstance(part, dict) and part.get("type") == "tool_result":
                        tool_messages.append({
                            "role": "tool",
                            "tool_call_id": part.get("tool_use_id", ""),
                            "content": str(part.get("content", ""))
                        })
                    elif isinstance(part, dict) and part.get("type") == "text":
                        oai_content.append({"type": "text", "text": part.get("text", "")})
                    else:
                        oai_content.append({"type": "text", "text": str(part)})
                        
                if oai_content:
                    oai_messages.append({"role": "user", "content": oai_content})
                # Add tool messages sequentially
                oai_messages.extend(tool_messages)
                
            elif role == "assistant" and isinstance(content, list):
                oai_content = ""
                tool_calls = []
                for b in content:
                    if hasattr(b, "type") and b.type == "text":
                        oai_content += b.text
                    elif hasattr(b, "type") and b.type == "tool_use":
                        tool_calls.append({
                            "id": b.id,
                            "type": "function",
                            "function": {
                                "name": b.name,
                                "arguments": json.dumps(b.input)
                            }
                        })
                msg = {"role": "assistant", "content": oai_content if oai_content else None}
                if tool_calls:
                    msg["tool_calls"] = tool_calls
                oai_messages.append(msg)
            else:
                oai_messages.append({"role": "user" if role == "user" else "assistant", "content": str(content)})
                
        # Transform tools
        oai_tools = None
        if tools:
            oai_tools = []
            for t in tools:
                oai_tools.append({
                    "type": "function",
                    "function": {
                        "name": t.get("name"),
                        "description": t.get("description", ""),
                        "parameters": t.get("input_schema", {"type": "object", "properties": {}})
                    }
                })
                
        response = self.client.chat.completions.create(
            model=model,
            messages=oai_messages,
            tools=oai_tools,
            max_tokens=max_tokens
        )
        msg = response.choices[0].message
        finish_reason = response.choices[0].finish_reason
        return AnthropicMessage(msg, finish_reason)

class Anthropic:
    def __init__(self, *args, **kwargs):
        explicit_base_url = kwargs.get("base_url")
        explicit_api_key = kwargs.get("api_key")

        self._openai_client = OpenAI(
            base_url=(
                explicit_base_url
                or os.getenv("OPENROUTER_BASE_URL")
                or os.getenv("ANTHROPIC_BASE_URL")
                or "https://openrouter.ai/api/v1"
            ),
            api_key=(
                explicit_api_key
                or os.getenv("OPENROUTER_API_KEY")
                or os.getenv("ANTHROPIC_API_KEY")
            ),
        )
        self.messages = MessagesRouter(self._openai_client)
