# promptengineering-azure

Azure OpenAI GPT-5 adaptation starter for the prompt-engineering notebooks.

## Setup

1. Create a virtual environment (optional) and install dependencies: `pip install -r requirements.txt`.
2. Copy `.env.example` to `.env` and enter your actual Azure OpenAI endpoint, key, supported API version, and deployment name (`gpt-5`).
3. Run `python azure_completion.py` or import `get_completion` in a notebook:

```python
from azure_completion import get_completion
print(get_completion('Explain zero-shot prompting.'))
```

## Important

This is a **Git-ready Azure starter** based on the AWS/Anthropic helper code shared in chat. It is **not a complete conversion of the original upstream GitHub repository**. The original notebook exercises and utilities were not supplied. If you add those files, replace their provider-specific calls with `get_completion` and verify model-specific behavior. GPT-5 does not accept `temperature=0`; this helper uses `max_completion_tokens`.

Keep `.env` and secrets out of Git. Check your Azure resource's supported API version; update `.env` if necessary.

Source inspiration: https://github.com/03sarath/prompt-engineering
Respect the upstream project's license and attribution when copying its content.

## Publish as an independent GitHub repository

Create an **empty** repository named `promptengineering-azure` in GitHub, then run from this folder:

```bash
git init
git add .
git commit -m "Initial Azure GPT-5 prompt engineering starter"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/promptengineering-azure.git
git push -u origin main
```
