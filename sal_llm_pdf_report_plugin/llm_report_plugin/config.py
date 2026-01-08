
import os
from dotenv import load_dotenv

load_dotenv()

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "openai")
LLM_API_KEY = os.getenv("LLM_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4.1-mini")

JOST_FONT_PATH = os.getenv("JOST_FONT_PATH", "./fonts/Jost-Regular.ttf")

if not LLM_API_KEY:
    raise RuntimeError("LLM_API_KEY not found in .env")
