from typing import Dict,TypedDict   

from langgraph.graph import StateGraph # framework that helps you design and manage the flow of tasks

#We will create AgentState Class

class AgentState(TypedDict): # Our state schema
    name:str # User's name
    greeting:str # Personalized greeting message
    course: str
    

def first_node(state:AgentState)->AgentState: # A node function that processes the state
    """A node that greets People by name."""
    state['name']= f"Hey, {state['name']}!"
    
    return state

def second_node(state:AgentState)->AgentState:
    """This is second Node , where we add the greeting"""
    state['greeting']= state['name'] + f"{state['greeting']}"
    return state

def third_node(state:AgentState)->AgentState:
    """This is the third node, and here we add the course detail"""
    state['course']= state['greeting'] + f"{state['course']}"
    return state

graph= StateGraph(AgentState)
graph.add_node('first_node',first_node)
graph.add_node('second_node',second_node)
graph.add_node('third_node',third_node)

graph.set_entry_point('first_node')
graph.add_edge('first_node','second_node')
graph.add_edge('second_node','third_node')
graph.set_finish_point('third_node')

app=graph.compile()

result= app.invoke({'name':'Farhan','greeting':'welcome to the class','course':'here we learn python!!' })
print(result)
print(result['greeting'])
print(result['course'])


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
