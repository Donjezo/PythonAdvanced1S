from fastapi import FastAPI
from models import Developer,Project
app =FastAPI()

@app.post("/developers")
def create_developer(develeoper:Developer):
    return {"message":"developer created successfully",
            "developer":develeoper}

@app.post("/projects")
def create_project(project:Project):
    return {"message":"Project created successfully",
            "project":project}

@app.get("/project")
def get_projects():
    # this is a sample project, in a real
    # application you'd fetch this from database
    sample_project=Project(
        title="Sample projet",
        description="Rhis is a sample project",
        language=["Python","JavaScript"],
        lead_Developer=Developer(name="Donjeta",experience=10)

    )
    return {"projects":[sample_project]}