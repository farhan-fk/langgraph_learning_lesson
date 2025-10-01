from typing import Dict, TypedDict
from langgraph.graph import StateGraph # framework that helps you design and manage the flow of tasks

# We will create an AgentState - shared data structure that keeps track of information as your application runs.
class AgentState(TypedDict): # Our state schema
    name : str # User's name
    greeting : str # Personalized greeting message

def greet_node(state: AgentState)->AgentState: # A node function that processes the state
    """A node that creates a personalized greeting message."""
    state['name'] = f"Hey, {state['name']}!"
    state['greeting'] = f"{state['name']}, {state['greeting']}"
    return state

graph= StateGraph(AgentState) # Define a StateGraph that uses AgentState as its state type
graph.add_node('greet_node', greet_node) # Add a node to the graph
graph.set_entry_point('greet_node') # Set the entry point of the graph
graph.set_finish_point('greet_node') # Set the finish point of the graph

app = graph.compile() # Compile the graph into an executable application
result = app.invoke({"name":"Bob", "greeting":"you are doing an amazing job in learning LangGraph!"})
print(result['name']) # Access the updated name from the result state
print(result['greeting']) # Access the personalized greeting from the result state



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
