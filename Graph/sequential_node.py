from typing import Dict,TypedDict   

from langgraph.graph import StateGraph # framework that helps you design and manage the flow of tasks

#We will create AgentState Class

class AgentState(TypedDict): # Our state schema
    name:str # User's name
    greeting:str # Personalized greeting message
    

def first_node(state:AgentState)->AgentState: # A node function that processes the state
    """A node that greets People by name."""
    state['name']= f"Hey, {state['name']}!"
    
    return state

def second_node(state:AgentState)->AgentState:
    """This is second Node , where we add the greeting"""
    state['greeting']= state['name'] + f"{state['greeting']}"
    return state

graph= StateGraph(AgentState)
graph.add_node('first_node',first_node)
graph.add_node('second_node',second_node)

graph.set_entry_point('first_node')
graph.add_edge('first_node','second_node')
graph.set_finish_point('second_node')

app=graph.compile()

result= app.invoke({'name':'Farhan','greeting':'welcome to the node' })
print(result)
print(result['greeting'])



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
