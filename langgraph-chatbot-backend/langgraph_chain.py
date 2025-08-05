# langgraph_chain.py

import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict
from typing import Annotated

# Load API keys from environment
groq_api_key = os.getenv("GROQ_API_KEY")
langsmith_key = os.getenv("LANGSMITH_API_KEY")

print("GROQ KEY:", groq_api_key)
print("LANGSMITH KEY:", langsmith_key)

# Optional: Enable LangSmith tracing
os.environ["LANGCHAIN_API_KEY"] = langsmith_key
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = "CourseLanggraph"

# LangGraph state
class State(TypedDict):
    messages: Annotated[list, add_messages]

# Load model
llm = ChatGroq(groq_api_key=groq_api_key, model_name="llama3-8b-8192")

# Define LangGraph logic
def chatbot(state: State):
    return {"messages": llm.invoke(state["messages"])}

graph_builder = StateGraph(State)
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

graph = graph_builder.compile()
