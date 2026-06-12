from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from google.colab import userdata
import uuid

LLM = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    api_key = userdata.get("Gemini_API_Key")
)
@tool
def search(query: str) -> str:
    """Search for information."""
    return f"Simulated results for: {query}"

agent = create_agent(
    model=LLM,
    tools=[search],
    checkpointer=InMemorySaver(),
)
config = {"configurable": {"thread_id": str(uuid.uuid4())}}



user_input = input("Enter your query (or type 'End' to stop): ")


while user_input.strip() != "End":


    result = agent.invoke(
        {"messages": [{"role": "user", "content": user_input}]},
        config=config,
    )




    print(result["messages"][-1].content) 