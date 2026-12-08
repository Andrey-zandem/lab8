from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class TaskCreate(BaseModel):
    title: str


class Task(TaskCreate):
    id: int


tasks: list[Task] = []


@app.get("/tasks", response_model=list[Task])
def get_tasks() -> list[Task]:
    return tasks


@app.post("/tasks", response_model=Task)
def create_task(task: TaskCreate) -> Task:
    new_task = Task(
        id=len(tasks) + 1,
        title=task.title
    )

    tasks.append(new_task)

    return new_task