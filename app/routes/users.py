from fastapi import APIRouter, HTTPException
from app.models.user import User
from typing import List

router = APIRouter()

users_db: List[User] = [
    User(id=1, username="alice", email="alice@example.com", age=30),
    User(id=2, username="bob", email="bob@example.com"),
]


@router.get("/", response_model=List[User])
def get_all_users():
    return users_db


@router.get("/{user_id}", response_model=User)
def get_user(user_id: int):
    for user in users_db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")


@router.post("/", response_model=User)
def create_user(user: User):
    # BUG 4: no email format validation
    users_db.append(user)
    return user
