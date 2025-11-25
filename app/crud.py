from sqlalchemy.future import select
from sqlalchemy import update, delete
from uuid import UUID
from app.models import Task, StatusEnum
from app.schemas import TaskCreate, TaskUpdate
from sqlalchemy.ext.asyncio import AsyncSession


async def create_task(db: AsyncSession, data: TaskCreate):
    task = Task(title=data.title, description=data.description, status=data.status)
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task


async def get_tasks(db: AsyncSession, skip: int = 0, limit: int = 10):
    result = await db.execute(select(Task).offset(skip).limit(limit))
    return result.scalars().all()


async def get_task(db: AsyncSession, task_id: UUID):
    result = await db.execute(select(Task).where(Task.id == task_id))
    return result.scalar_one_or_none()


async def update_task(db: AsyncSession, task_id: UUID, data: TaskUpdate):
    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if not task:
        return None
    if data.title is not None:
        task.title = data.title
    if data.status is not None:
        task.status = data.status
    await db.commit()
    await db.refresh(task)
    return task


async def delete_task(db: AsyncSession, task_id: UUID):
    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if not task:
        return None
    await db.delete(task)
    await db.commit()
    return task
