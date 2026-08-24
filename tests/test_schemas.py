import pytest
from pydantic import ValidationError

from schemas import STaskAdd, STask, STaskId


def test_task_add_with_name():
    task = STaskAdd(name="Buy milk")

    assert task.name == "Buy milk"
    assert task.description is None


def test_task_add_with_description():
    task = STaskAdd(
        name="Buy milk",
        description="2 liters"
    )

    assert task.name == "Buy milk"
    assert task.description == "2 liters"


def test_task_add_without_name():
    with pytest.raises(ValidationError):
        STaskAdd()


def test_task_schema():
    task = STask(
        id=1,
        name="Buy milk",
        description="2 liters"
    )

    assert task.id == 1
    assert task.name == "Buy milk"


def test_task_id_schema():
    result = STaskId(task_id=10)

    assert result.ok is True
    assert result.task_id == 10