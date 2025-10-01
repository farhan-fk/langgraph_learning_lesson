from typing import Dict, TypedDict
from langgraph.graph import StateGraph, START, END # framework that helps you design and manage the flow of tasks in your application using a graph structure       

# We now create an AgentState - shared data structure that keeps track of information as your application runs.
class AgentState(TypedDict):
    number_one: int
    number_two: int
    operation: str
    result: int

def add_node(state: AgentState) -> AgentState:
    """A node that adds two numbers."""
    state['result'] = state['number_one'] + state['number_two']
    return state
def subtract_node(state: AgentState) -> AgentState:
    """A node that subtracts two numbers."""
    state['result'] = state['number_one'] - state['number_two']
    return state

def decide_next_node(state: AgentState) -> AgentState:
    """A router node that directs to add or subtract based on the operation."""
    if state['operation'] == '+':
        return "addition_operation"
    elif state['operation'] == '-':
        return "subtraction_operation"

from typing import Dict, TypedDict
from langgraph.graph import StateGraph, START,END # framework that helps you design and manage the flow of tasks in your application using a graph structure       

# We now create an AgentState - shared data structure that keeps track of information as your application runs.
class AgentState(TypedDict):
    number_one: int
    number_two: int
    operation: str
    result: int

def add_node(state: AgentState) -> AgentState:
    """A node that adds two numbers."""
    state['result'] = state['number_one'] + state['number_two']
    return state
def subtract_node(state: AgentState) -> AgentState:
    """A node that subtracts two numbers."""
    state['result'] = state['number_one'] - state['number_two']
    return state

def decide_next_node(state: AgentState) -> AgentState:
    """A router node that directs to add or subtract based on the operation."""
    if state['operation'] == '+':
        return "addition_operation"
    elif state['operation'] == '-':
        return "subtraction_operation"
    
    
graph= StateGraph(AgentState) # Define a StateGraph that uses AgentState as its state type
graph.add_node('add_node', add_node) # Create add node
graph.add_node('subtract_node', subtract_node) # Create subtract node
graph.add_node('router', lambda state:state) # Create router node

graph.add_edge(START,'router') # Connect START to router


graph.add_conditional_edges(
    'router',decide_next_node,

    {
        'addition_operation': 'add_node',
        'subtraction_operation': 'subtract_node'
    }
)
graph.set_finish_point('add_node') # Connect add_node to END
graph.set_finish_point('subtract_node') # Connect subtract_node to END
app = graph.compile() # Compile the graph into an executable application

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
