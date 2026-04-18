"""Configuration settings for RAG Agent Assistant."""

import os
from dotenv import load_dotenv

load_dotenv()

# AWS Configuration
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
AWS_ACCESS_KEY = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")

# LLM Configuration
LLM_MODEL = os.getenv("LLM_MODEL", "anthropic.claude-3-sonnet-20240229-v1:0")
TEMPERATURE = float(os.getenv("TEMPERATURE", 0.7))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", 1024))

# Vector Store Configuration
VECTOR_STORE_DIM = 1536
EMBEDDINGS_MODEL = "text-embedding-ada-002"

# Data Configuration
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
ALLOWED_FILES = ["college.txt", "business.txt", "courses.txt"]

# Memory Configuration
MEMORY_TYPE = os.getenv("MEMORY_TYPE", "simple")
