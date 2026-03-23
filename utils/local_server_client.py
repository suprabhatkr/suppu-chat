import os

from openai import OpenAI

# 1. Initialize the client to point to your local llama.cpp server
# The default port is usually 8080. llama.cpp ignores the API key, but the client requires one.
localClient = OpenAI(
    base_url=os.getenv("LLAMA_CPP_BASE_URL", "http://localhost:8080/v1"),
    api_key=os.getenv("LLAMA_CPP_API_KEY", "dummy_key")
)