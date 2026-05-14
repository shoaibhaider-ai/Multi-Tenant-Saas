from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import get_db
from app.core.security import verify_password, create_access_token
from app.crud import tenant as crud_tenant
from app.crud import user as crud_user
from app.schemas.tenant import TenantCreate, TenantResponse
from app.schemas.user import UserCreate, Token
from pydantic import BaseModel, EmailStr

router = APIRouter()

class RegisterRequest(BaseModel):
    tenant_name: str
    admin_email: EmailStr
    admin_password: str

@router.post("/register", response_model=TenantResponse)
def register_tenant(request: RegisterRequest, db: Session = Depends(get_db)):
    # Check if user already exists
    if crud_user.get_user_by_email(db, email=request.admin_email):
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create Tenant
    tenant_in = TenantCreate(name=request.tenant_name)
    tenant = crud_tenant.create_tenant(db=db, tenant=tenant_in)
    
    # Create Admin User
    user_in = UserCreate(email=request.admin_email, password=request.admin_password)
    crud_user.create_user(db=db, user=user_in, tenant_id=tenant.id, role="admin")
    
    return tenant

@router.post("/login", response_model=Token)
def login_access_token(db: Session = Depends(get_db), form_data: OAuth2PasswordRequestForm = Depends()):
    user = crud_user.get_user_by_email(db, email=form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    elif not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
        
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        subject={"user_id": user.id, "email": user.email, "tenant_id": user.tenant_id, "role": user.role},
        expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}
