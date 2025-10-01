

from typing import TypedDict, Dict, List,Union
from langchain.schema import HumanMessage, AIMessage
from langgraph.graph import StateGraph, START, END  # framework that helps you design and manage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()  # Load environment variables from .env file

# Agent state will take messages as schema
class AgentState(TypedDict):  # Our state schema
    messages: list[Union[HumanMessage, AIMessage]]

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.5)


def chat_process(state: AgentState) -> AgentState:
    """A node that processes chat messages using a language model."""
    response = llm.invoke(state['messages'])
    state['messages'].append(AIMessage(content=response.content))
    print("AI Response:", {response.content})  # Debugging line to inspect the response
    print("Current State:", state['messages'])  # Debug full conversation
    return state

graph=StateGraph(AgentState)  # Define a StateGraph that uses AgentState as its state type
graph.add_node("chat_node", chat_process)  # Add a node to the graph
graph.set_entry_point("chat_node")  # Set the entry point of the graph
graph.set_finish_point("chat_node")  # Set the finish point of the graph
app=graph.compile()

# 🧠 Initialize conversation memory
chat_history = []  # This will store the full conversation

print("🤖 AI Chatbot with Memory - Type 'exit' to quit")
print("-" * 50)

user_input = input("You: ")

while user_input != "exit":
    # ✅ Add user message to history
    chat_history.append(HumanMessage(content=user_input))
    
    # ✅ Pass FULL history to maintain context
    result = app.invoke({"messages": chat_history})
    
    # ✅ Get AI response
    ai_response = result['messages'][-1].content
    print("AI:", ai_response)
    
    # ✅ Update chat_history with the full conversation
    chat_history = result['messages']  # This includes both user and AI messages
    
    user_input = input("You: ")
