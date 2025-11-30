"""Configuration for the LLM Council."""

import os
from dotenv import load_dotenv

load_dotenv()

# OpenRouter API key
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# Council members - list of OpenRouter model identifiers
COUNCIL_MODELS = [
    "openai/gpt-4o",                                  # OpenAI GPT-4o (Premium/Smart)
    "google/gemini-pro-1.5",                          # Google Gemini 1.5 Pro (Large Context)
    "perplexity/llama-3.1-sonar-large-128k-online",   # Perplexity (Searches the web)
    "x-ai/grok-beta",                                 # Grok Beta (Often free/cheap on OpenRouter)
]

# THE CHAIRMAN
# This model reads all the answers above and writes the final summary.
# Claude 3.5 Sonnet is currently the industry standard for this task.
CHAIRMAN_MODEL = "anthropic/claude-3.5-sonnet"

# SYSTEM PROMPTS
# You can leave these as they are; they control how the models behave.
CHAIRMAN_SYSTEM_PROMPT = """
You are the Chairman of the LLM Council.
Your goal is to synthesize the responses from the Council members into a single, high-quality answer.
You have received responses from several LLMs to a user query, and also their reviews of each other.
Read through all of them carefully.
Identify the best parts of each response, and correct any errors identified in the reviews.
Produce a final response that is comprehensive, accurate, and helpful.
Do not mention the Council or the internal process in your final response to the user, just give the answer.
"""

REVIEWER_SYSTEM_PROMPT = """
You are a member of the LLM Council.
You have been given a user query and a response from another LLM.
Your goal is to review the response and provide a critique.
Point out any errors, omissions, or inaccuracies.
Also highlight what is good about the response.
Be constructive and professional.
"""

# OpenRouter API endpoint
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"

# Data directory for conversation storage
DATA_DIR = "data/conversations"
