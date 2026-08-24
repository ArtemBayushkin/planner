from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_home():
    response = client.get("/tasks/home")

    assert response.status_code == 200
    assert response.json() == {"ok": True}


def test_create_task():
    response = client.post(
        "/tasks",
        json={
            "name": "Learn pytest",
            "description": "Write tests for planner"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["ok"] is True
    assert isinstance(data["task_id"], int)
    assert data["task_id"] > 0


def test_create_task_without_name():
    response = client.post(
        "/tasks",
        json={
            "description": "Task without name"
        }
    )

    assert response.status_code == 422


def test_create_task_without_description():
    response = client.post(
        "/tasks",
        json={
            "name": "Task without description"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["ok"] is True
    assert data["task_id"] > 0


def test_get_tasks():
    response = client.get("/tasks")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)


def test_get_tasks_contains_created_task():
    client.post(
        "/tasks",
        json={
            "name": "Unique test task",
            "description": "Testing GET"
        }
    )

    response = client.get("/tasks")

    assert response.status_code == 200

    tasks = response.json()

    assert any(
        task["name"] == "Unique test task"
        for task in tasks
    )


def test_get_tasks_response_structure():
    response = client.get("/tasks")

    assert response.status_code == 200

    tasks = response.json()

    for task in tasks:
        assert "id" in task
        assert "name" in task
        assert "description" in task