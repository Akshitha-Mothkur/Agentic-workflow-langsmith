"""Shared configuration for all AutoGen + Ollama lessons."""

from __future__ import annotations

import os

from autogen_ext.models.ollama import OllamaChatCompletionClient


def create_model_client() -> OllamaChatCompletionClient:
    """Create a consistently configured local Ollama model client."""
    return OllamaChatCompletionClient(
        model=os.getenv("OLLAMA_MODEL", "llama3:latest"),
        host=os.getenv("OLLAMA_HOST", "http://localhost:11434"),
        options={
            "temperature": 0.1,
            "num_ctx": 2048,
            "num_predict": 500,
            "num_threads": -1,
        },
        model_info={
            "vision": False,
            "function_calling": True,
            "json_output": True,
            "structured_output": True,
            "family": "llama3",
        },
    )
