import os
import sys
from openai import AzureOpenAI

class OpenAIClient:
    def __init__(self):
        # Fetch environment variables
        self.endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        self.api_key = os.getenv("AZURE_OPENAI_API_KEY")
        self.deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
        self.api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview")

        if not all([self.endpoint, self.api_key, self.deployment]):
            print("Error: Missing required environment variables.", file=sys.stderr)
            print("Ensure AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_API_KEY, and AZURE_OPENAI_DEPLOYMENT_NAME are set.", file=sys.stderr)
            sys.exit(1)

        # Initialize the Azure client
        self.client = AzureOpenAI(
            azure_endpoint=self.endpoint,
            api_key=self.api_key,
            api_version=self.api_version
        )