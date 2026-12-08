import pytest

from fastapi.testclient import TestClient
from main import app, tasks


client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_tasks():
    tasks.clear()


def test_get_tasks():
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.json() == []


def test_create_task():
    response = client.post(
        "/tasks",
        json={"title": "Изучить Python"}
    )

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "title": "Изучить Python"
    }


def test_get_tasks_after_creation():
    client.post(
        "/tasks",
        json={"title": "Изучить Python"}
    )

    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.json() == [
        {
            "id": 1,
            "title": "Изучить Python"
        }
    ]
