from langchain_groq import ChatGroq
from langchain.globals import set_verbose, set_debug
from dotenv import load_dotenv
from prompts import *
from states import *
from tools import *
from langgraph.constants import END
from langgraph.graph import StateGraph
from langgraph.prebuilt import create_react_agent


# Load the environment variables
load_dotenv("Week 31 & 32\\Lovable Clone\\.env")

# Create an LLM object using Groq Class and gpt model.
llm = ChatGroq(model="openai/gpt-oss-120b")


def planner_agent(state: dict) -> dict:
    # Takes a state of a graph as an input and returns another state as an output
    # The output state contains the user prompt and the plan

    # Get the prompt of the user from the relevant state
    user_prompt = state["user_prompt"]

    # Make a call to the LLM and get the contents of the response in a structured output.
    response = llm.with_structured_output(Plan).invoke(planner_prompt(user_prompt))

    if response is None:
        raise ValueError("Architect did not return a valid response")
    
    # Return a dictionary containing the plan state and the response of the LLM.
    return {"plan":response}


def architect_agent(state:dict) -> dict:
    # Takes a state of a graph as an input and returns another state as an output
    # The output state contains the user prompt, plan and an explanation for the plan.

    # Get the plan of the Planner from the relevant state
    plan: Plan = state["plan"]

    resp = llm.with_structured_output(TaskPlan).invoke(architect_prompt(plan))

    if resp is None:
        raise ValueError("Architect did not return a valid response")
    
    # Add the input state to the output to mantain context of the prompt.
    resp.plan = plan

    return {"task_plan":resp}

def coder_agent(state:dict) -> dict:
    # Takes a state of a graph as an input and returns another state as an output
    # The output state contains the user prompt, plan, an explanation and the code for the plan.

    coder_state = state.get("coder_state")
    if coder_state is None:
        # If coder state is being initialized
        coder_state = CoderState(task_plan=state["task_plan"], current_step_idx = 0)

    # Get the implementation steps of the plan from the relevant state
    steps = coder_state.task_plan.implementation_steps
    
    if coder_state.current_step_idx >= len(steps):
        # If the coder state has iterated through all the steps
        return {"coder_state":coder_state, "status":"DONE"}
    
    # Set the current task to the 1st plan in the array
    current_task = steps[coder_state.current_step_idx]

    # Reads an existing file and returns the contents of the file
    existing_content = read_file.run(current_task.filepath)

    # Define the user and system prompts
    system_prompt = coder_system_prompt()

    user_prompt = (
        f"Task: {current_task.task_description}\n"
        f"File: {current_task.filepath}\n"
        f"Existing content:\n{existing_content}\n"
        "Use write_file(path, content) to save your changes."
    )

    # List of tools that the llm will use.
    coder_tools = [read_file, write_file, list_file, get_current_directory]
    
    # Create an agent using the llm and tools and make a call to it getting the contents of the response
    react_agent = create_react_agent(llm, coder_tools)
    react_agent.invoke({"messages":[{"role":"system","content":system_prompt},
                                    {"role":"user","content":user_prompt}]})
    
    coder_state.current_step_idx += 1
    return {"coder_state":coder_state}

# Create a state graph with a dictionary as the schema
graph = StateGraph(dict)

# Add a node called planner to the graph which performs the function planner agent
graph.add_node("planner", planner_agent)
graph.add_node("architect", architect_agent)
graph.add_node("coder", coder_agent)

# Add an edge, connection, between the planner and architect
graph.add_edge("planner","architect")
graph.add_edge("architect","coder")

# Add a conditional edge to the graph, if the status is DONE, end the graph
graph.add_conditional_edges(
    "coder",
    lambda s: "END" if s.get("status") == "DONE" else "coder",
    {"END": END, "coder":"coder"}
)

# Set the entrypoint of the graph, the node at which the graph begins
graph.set_entry_point("planner")

# Compile the graph
agent = graph.compile()

if __name__ == "__main__":
    user_prompt = "Create a simple calculator web application"
    result = agent.invoke({"user_prompt":user_prompt},
                          {"recursion_limit":100})
    print(result)