import pytest

from repository import TaskRepository
from schemas import STaskAdd


@pytest.mark.asyncio
async def test_add_task():
    task = STaskAdd(
        name="Test task",
        description="Test description"
    )

    task_id = await TaskRepository.add_one(task)

    assert isinstance(task_id, int)
    assert task_id > 0


@pytest.mark.asyncio
async def test_add_task():
    task = STaskAdd(
        name="Test task",
        description="Test description"
    )

    task_id = await TaskRepository.add_one(task)

    assert isinstance(task_id, int)
    assert task_id > 0
