import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

client = Anthropic()

response = client.messages.create(
	model = "claude-sonnet-4-6",
	max_tokens = 1024,
	tools = [{
		"type": "web_search_20250305",
		"name": "web_search",
	}],
	messages=[
		{"role": "user", "content":"What are the latest developments in Agentic AI in 2026?"}
	]
)

for block in response.content:
	if block.type == "text":
		print(block.text)
