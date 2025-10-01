from typing import TypedDict, Dict, List,Union
from langchain.schema import HumanMessage, AIMessage
from langgraph.graph import StateGraph, START, END  # framework that helps you design and manage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()  # Load environment variables from .env file

# Agent state will take messages as schema
class AgentState(TypedDict):  # Our state schema
    messages: list[HumanMessage]


llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.5)

def chat_process(state: AgentState) -> AgentState:
    """A node that processes chat messages using a language model."""
    response = llm.invoke(state['messages'])
    print("AI Response:", {response.content})  # Debugging line to inspect the response
    return state

graph=StateGraph(AgentState)  # Define a StateGraph that uses AgentState as its state type
graph.add_node("chat_node", chat_process)  # Add a node to the graph
graph.set_entry_point("chat_node")  # Set the entry point of the graph
graph.set_finish_point("chat_node")  # Set the finish point of the graph
agent=graph.compile()


user_input = input("You: ")


while user_input != "exit":
    result = agent.invoke({"messages":[HumanMessage(content=user_input)]})
    print("AI:", result['messages'][-1].content)  # Access the AI's response from the result state
    user_input = input("You: ")
    