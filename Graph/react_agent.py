from typing import Annotated, Sequence, TypedDict
from dotenv import load_dotenv

# LangChain core
from langchain_core.messages import (
    BaseMessage,    # foundational class for all message types
    ToolMessage,    # data returned to LLM after tool calls
    SystemMessage,  # instructions for the LLM
    HumanMessage,   # message from a human user
    AIMessage       # message from the AI model
)
from langchain_core.tools import tool

# LangChain integrations
from langchain_openai import ChatOpenAI

# LangGraph
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode


load_dotenv()  # Load environment variables from .env file

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]  # "Chat history including user and AI messages"

@tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b
@tool
def subtract(a: int, b: int) -> int:
    """Subtract two numbers."""
    return a - b
@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b

tools = [add, subtract, multiply]

model=ChatOpenAI(model="gpt-4o-mini", temperature=0.5).bind_tools(tools)

def agent_node(state: AgentState) -> AgentState:
    """A node that processes chat messages using a language model."""
    system_message = SystemMessage(content="You are a helpful assistant. Use the tools when needed.")
    #state['messages'] = {system_message} + state['messages']  # Prepend system message but was not working
    state['messages'] = [system_message] + list(state['messages'])  # ✅ Fixed: Use [] not {}
    # Invoke the model with the updated messages
    response = model.invoke(state['messages'])
     
    print("AI Response:", {response.content})  # Debugging line to inspect the response
    # ✅ ADD THIS LINE - Put the AI response into state!
    state['messages'].append(response)

    return state

def direction_edge_from_agent(state: AgentState) -> str:
    """A loop node that decides the next node based on the content of the last message."""
    last_message = state['messages'][-1]
    if not last_message.tool_calls:
        return "final_call"  # Finish if no tool calls
    else:
        return "continue"  # directed back to agent_node if there are tool calls
    
graph = StateGraph(AgentState)  # Define a StateGraph that uses AgentState as its state type
graph.set_entry_point("agent")  # Set the entry point of the graph
graph.add_node("agent", agent_node)  # Add a node to the graph



tools_node = ToolNode(tools=tools)
graph.add_node("tools", tools_node)  # Add the ToolNode to the graph

graph.add_conditional_edges(
    'agent', direction_edge_from_agent, 
    {        
        "continue": "tools",
        "final_call": END
    }
)

graph.add_edge("tools", "agent")  # Loop back to agent after tool execution

graph.set_finish_point("agent")  # Set the finish point of the graph

app = graph.compile()

def print_stream(stream):
    for s in stream:
        message = s["messages"][-1]
        if isinstance(message, tuple):
            print(message)
        else:
            message.pretty_print()

# Generate and display Mermaid code
print("🎨 Generated Mermaid Code:")
print("=" * 60)

# Get the Mermaid code from your graph
mermaid_code = app.get_graph().draw_mermaid()
print(mermaid_code)

print("=" * 60)
print("💡 Copy the above code to https://mermaid.live/ to visualize your graph!")
print("📋 Your graph structure: START → say_anything → END")

# Save Mermaid code to file
with open("graph.mmd", "w") as f:
    f.write(mermaid_code)
print("✅ Mermaid code saved to 'graph.mmd' file")

inputs = {"messages": [HumanMessage(content="Calculate 5 + 2 and then subtract resulting number from 10  and then multiply with 10 and also tell me a joke on addition?")]}

print_stream(app.stream(inputs, stream_mode="values"))

## Interesting points
# gpt 4o fails to use the result of add(2,2) correctly in the subsequent subtract step
# gpt-4o seems to "forget" the result of the previous tool call
#gpt-4o-mini gave 80 as afinal answer, which is incorrect
# But GPT-4o gave 60 as the final answer, which is correct