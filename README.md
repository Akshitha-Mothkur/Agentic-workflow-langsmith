
---

# Agentic Workflows with LangSmith

This project demonstrates the integration of **LangChain** and **AutoGen** with **LangSmith** for building, tracing, and observing agentic AI workflows.

## 🛠 Features

* **LangChain Integration:** Tracing and observability for LLM-based chains using LangSmith.
* **AutoGen Compatibility:** Experimenting with multi-agent orchestration.
* **Experimentation:** A sandbox environment in Google Colab for rapid prototyping of agentic behaviors.

## 🚀 Setup & Installation

### Prerequisites

1. Ensure you have a [LangSmith](https://smith.langchain.com/) account and an API key.
2. Have your `GEMINI_API_KEY` ready.

### Environment Configuration

This project uses Google Colab's secret manager to securely handle credentials. Ensure you have added the following secrets to your Colab environment:

* `LANGSMITH_API_KEY`
* `GEMINI_API_KEY`

### Dependencies

You can install the required libraries using the following command:

```bash
!pip install langchain-google-genai autogen-core langsmith

```

## 📁 Project Structure

* `agentic_workflows_langsmith.ipynb`: The main notebook containing the experiment logic.
* `common.py`: *(Required)* A local utility module containing helper functions like `create_model_client`.



## 📈 Usage

To enable tracing for your workflows, ensure these environment variables are set at the start of your script:

```python
import os
os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_PROJECT"] = "your-project-name"

```

## 💡 Troubleshooting

* **Missing Module:** If you encounter `ModuleNotFoundError: No module named 'common'`, verify that `common.py` is present in the current working directory of your environment.

---
