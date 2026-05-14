from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.dependencies import get_current_active_user, get_current_active_admin
from app.crud import user as crud_user
from app.schemas.user import UserResponse, UserCreate
from app.models.user import User

router = APIRouter()

@router.get("/me", response_model=UserResponse)
def read_user_me(current_user: User = Depends(get_current_active_user)) -> Any:
    return current_user

@router.get("/", response_model=List[UserResponse])
def read_users(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_admin)
) -> Any:
    """
    Retrieve users for the current tenant. Only accessible by tenant admins.
    """
    users = crud_user.get_users_by_tenant(db, tenant_id=current_user.tenant_id, skip=skip, limit=limit)
    return users

@router.post("/", response_model=UserResponse)
def create_user_in_tenant(
    user_in: UserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_admin)
) -> Any:
    """
    Create new user for the current tenant. Only accessible by tenant admins.
    """
    user = crud_user.get_user_by_email(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this username already exists in the system.",
        )
    user = crud_user.create_user(db, user=user_in, tenant_id=current_user.tenant_id, role="user")
    return user
