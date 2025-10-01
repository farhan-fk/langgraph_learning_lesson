from typing import Dict,TypedDict
from langgraph.graph import StateGraph, START, END # framework that helps you design and manage the flow of tasks in your application using a graph structure   

# AgentState class - shared data structure that keeps track of information as your application runs. 
class AgentState(TypedDict): # Our state schema
    number_one : int      # First number for the operation
    number_two : int      # Second number for the operation
    operation : str       # Operation to perform ('+' or '-')
    result : int          # Result of the operation

def add_node_one(state: AgentState)->AgentState: # A node function that adds two numbers
    """A node that adds two numbers."""
    state['result'] = state['number_one'] + state['number_two']
    return state

def subtract_node_one(state: AgentState)->AgentState: # A node function that subtracts two numbers
    """A node that subtracts two numbers."""
    state['result'] = state['number_one'] - state['number_two']
    return state

def router_one(state: AgentState) -> AgentState:  # Corrected return type
    """A router node that decides the next node based on the operation."""
    if state['operation'] == '+':
        return "addition_path"  # Corrected node name
    elif state['operation'] == '-':
        return "subtraction_path    "  # Corrected node name
    else:
        raise ValueError("Unsupported operation. Use '+' or '-'.")

graph = StateGraph(AgentState) # Define a StateGraph that uses AgentState as its state type
graph.set_entry_point('router_one')
graph.add_node("router_one", lambda state:state) 
graph.add_conditional_edges(
    "router_one", router_one,
    {
        "addition_path": "add_node_one",
        "subtraction_path": "subtract_node_one"
    }
) 
graph.add_node("add_node_one", add_node_one)               # Add addition node to the graph
graph.add_node("subtract_node_one", subtract_node_one)     # Add subtraction node to the graph
graph.add_edge("add_node_one", "router_two")
graph.add_edge("subtract_node_one", "router_two")

def router_two(state: AgentState) -> AgentState:  # Corrected return type
    """A router node that decides the next node based on the operation."""
    if state['operation'] == '+':
        return "addition_path"  # Corrected node name
    elif state['operation'] == '-':
        return "subtraction_path    "  # Corrected node name
    else:
        raise ValueError("Unsupported operation. Use '+' or '-'.")

graph.add_conditional_edges(
    "router_two",router_two,
     {
        "addition_path": "add_node_two",
        "subtraction_path": "subtract_node_two"
    }
)
def add_node_two(state: AgentState)->AgentState: # A node function that adds two numbers
    """A node that adds two numbers."""
    state['result'] =state['result'] + state['number_one'] + state['number_two']
    return state

def subtract_node_two(state: AgentState)->AgentState: # A node function that subtracts two numbers
    """A node that subtracts two numbers."""
    state['result'] = state['result'] + state['number_one'] - state['number_two']
    return state
              # Add router node to the graph
graph.add_node("router_two",lambda state:state)                # Add another router node to the graph
graph.add_node("add_node_two",add_node_two)
graph.add_node("subtract_node_two",subtract_node_two)



graph.set_finish_point("add_node_two")                     # Connect add_node to END
graph.set_finish_point("subtract_node_two")                # Connect subtract_node to END

app = graph.compile()                                   # Compile the graph into an executable application

final_answer= app.invoke({"number_one":10, "number_two":20, "operation":'+'})
print(final_answer)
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
