"""Azure GPT-5 completion helper for prompt-engineering notebooks."""
import os
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()
MODEL_NAME = os.getenv('AZURE_OPENAI_DEPLOYMENT', 'gpt-5')

def get_completion(prompt, system='', model_name=MODEL_NAME):
    """Return generated text, preserving the original notebook function signature."""
    required = ['AZURE_OPENAI_API_KEY', 'AZURE_OPENAI_ENDPOINT', 'AZURE_OPENAI_API_VERSION']
    missing = [name for name in required if not os.getenv(name)]
    if missing:
        raise ValueError('Missing .env settings: ' + ', '.join(missing))
    client = AzureOpenAI(
        api_key=os.environ['AZURE_OPENAI_API_KEY'],
        azure_endpoint=os.environ['AZURE_OPENAI_ENDPOINT'],
        api_version=os.environ['AZURE_OPENAI_API_VERSION'],
    )
    messages = []
    if system:
        messages.append({'role': 'developer', 'content': system})
    messages.append({'role': 'user', 'content': prompt})
    response = client.chat.completions.create(
        model=model_name,
        messages=messages,
        max_completion_tokens=4000,
    )
    return response.choices[0].message.content or ''

if __name__ == '__main__':
    print(get_completion('Explain prompt engineering in three sentences.'))
