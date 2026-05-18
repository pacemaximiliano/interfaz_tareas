from typing import Optional

from fastapi import APIRouter, HTTPException, Query

from app import crud
from app.models import StatusEnum, TodoCreate, TodoResponse, TodoUpdate

router = APIRouter(prefix="/api/todos", tags=["todos"])


@router.get("", response_model=list[TodoResponse])
def list_todos(status: Optional[StatusEnum] = Query(None)):
    return crud.get_all(status)


@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int):
    todo = crud.get_by_id(todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail=f"Todo with id {todo_id} not found")
    return todo


@router.post("", response_model=TodoResponse, status_code=201)
def create_todo(payload: TodoCreate):
    return crud.create(payload.title, payload.description)


@router.patch("/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, payload: TodoUpdate):
    if not crud.get_by_id(todo_id):
        raise HTTPException(status_code=404, detail=f"Todo with id {todo_id} not found")
    fields = payload.model_dump(exclude_none=True, mode="json")
    if not fields:
        raise HTTPException(status_code=422, detail="No fields provided to update")
    return crud.update(todo_id, fields)


@router.delete("/{todo_id}", status_code=204)
def delete_todo(todo_id: int):
    if not crud.delete(todo_id):
        raise HTTPException(status_code=404, detail=f"Todo with id {todo_id} not found")
