import sys
from ollama import chat

print(sys.version)

response = chat(
    model='qwen3.5:4b',
    messages=[{'role': 'user', 'content': 'Say hello in one sentence.'}],
)
print(response.message.content)