from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

# Define the file schema containing path and purpose for each file 
class File(BaseModel):
    path: str = Field(description="The path of the file to be created or modified.")
    purpose: str = Field(description="The purpose of the file, e.g. 'main application logic', 'data processing module', etc.")


# Define the plan schema, which contains the output format of the model
class Plan(BaseModel):
    name: str = Field(description="The name of app to be built.")
    description: str = Field(description="A oneline description of the app to be built, e.g. 'A web application for managing personal finances'")
    techstack: str = Field(description="The tech stack to be used for the app, e.g. 'python', 'javascript', 'react', 'flask', etc.")
    
    # Each feature is an individual jira story
    features: list[str] = Field(description="A list of features that the app should have, e.g. 'user authentication', 'data visualization', etc.")
    files: list[File] = Field(description="A list of files to be created, each with a 'path' and 'purpose'")

# Define the architect schema, containing the path to each file and the description of each task
class ImplementationTask(BaseModel):
    filepath: str = Field(description="The path to the file to be modified")
    task_description: str = Field(description="A detailed description of the task to be performed on the file, e.g. 'add user authentication', 'implement data processing logic', etc.")

# Define the architect schema for multiple files
class TaskPlan(BaseModel):
    implementation_steps: list[ImplementationTask] = Field(description="A list of steps to be taken to implement the task")
    model_config = ConfigDict(extra="allow")  # Allows extra elements to be added to the object of the class.

# Define the coder schema for writing and modifying the code in each file
class CoderState(BaseModel):
    task_plan: TaskPlan = Field(description="The plan for the task to be implemented")
    current_step_idx: int = Field(0, description="The index of the current step in the implementation steps")
    current_file_content: Optional[str] = Field(None, description="The content of the file currently being edited or created")

