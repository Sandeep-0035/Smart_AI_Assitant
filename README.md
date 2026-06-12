# LangChain Agent with Gemini and Memory

## Overview

This project demonstrates how to build a simple AI agent using **LangChain**, **Google Gemini 2.5 Flash**, and **LangGraph Memory**. The agent can answer user questions and use external tools when needed. It also maintains conversation state using an in-memory checkpoint.

---

## Features

* Uses **Gemini 2.5 Flash** as the Large Language Model (LLM)
* Integrates custom tools using LangChain
* Maintains conversation memory using `InMemorySaver`
* Supports multi-turn conversations
* Simple command-line interface
* Easily extensible with additional tools

---

## Project Structure

```text
project/
│
├── main.py
├── README.md
└── requirements.txt
```

---

## Installation

### 1. Install Dependencies

```bash
pip install langchain
pip install langchain-google-genai
pip install langgraph
```

### 2. Configure Gemini API Key

For Google Colab:

```python
from google.colab import userdata

api_key = userdata.get("Gemini_API_Key")
```

Store your Gemini API key in Colab Secrets with the name:

```text
Gemini_API_Key
```

---

## Code Explanation

### Initialize Gemini Model

```python
LLM = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=userdata.get("Gemini_API_Key")
)
```

This creates a Gemini-powered language model.

---

### Create a Tool

```python
@tool
def search(query: str) -> str:
    """Search for information."""
    return f"Simulated results for: {query}"
```

The agent can call this tool whenever it needs additional information.

---

### Create the Agent

```python
agent = create_agent(
    model=LLM,
    tools=[search],
    checkpointer=InMemorySaver(),
)
```

The agent is initialized with:

* Gemini model
* Search tool
* Memory checkpoint system

---

### Configure Memory Thread

```python
config = {
    "configurable": {
        "thread_id": str(uuid.uuid4())
    }
}
```

A unique thread ID is generated for each conversation session.

---

### User Interaction Loop

```python
while user_input.strip() != "End":
```

The program keeps accepting user queries until the user types:

```text
End
```

---

## Example Usage

### Input

```text
Enter your query: What is AI?
```

### Output

```text
Artificial Intelligence (AI) is the simulation of human intelligence in machines...
```

---

### Input

```text
Enter your query: Search for Python tutorials
```

### Tool Output

```text
Simulated results for: Python tutorials
```

---

## How It Works

1. User enters a query.
2. The query is sent to the Gemini model.
3. The model decides whether to use the search tool.
4. Tool results are returned to the model.
5. The final response is displayed to the user.
6. Conversation memory is stored using LangGraph's `InMemorySaver`.

---

## Future Improvements

* Replace simulated search with real web search.
* Add calculator tool.
* Add file reading capabilities.
* Integrate vector databases for RAG.
* Deploy as a web application using Streamlit or FastAPI.
* Add voice input/output support.

---

## Technologies Used

* Python
* LangChain
* LangGraph
* Google Gemini 2.5 Flash
* Google Colab

---

## Author

Built as a learning project to understand:

* AI Agents
* Tool Calling
* Memory Management
* LangGraph
* Gemini Integration
