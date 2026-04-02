from fastapi import APIRouter,HTTPException
from app.depandancies import session_depends
from app.schemas.user_schemas import create_user,login_user
from sqlmodel import select
from app.auth2 import hash_password,verify_password
from app.models.user_models import User
router=APIRouter()
@router.get("/")
def home():
    return "API running"

@router.post("/registration")
def register(session:session_depends,user_data:create_user):
   if session.exec(select(User).where(User.email==user_data.email)).first():
      raise HTTPException(status_code=404,detail="already used")
   hash_pwd=hash_password(user_data.password)
   user=User(
                email=user_data.email,
                name=user_data.name,
                hashed_password=hash_pwd
            )
   session.add(user)
   session.commit()
   session.refresh(user)
   return user

@router.post("/login")
def login(session:session_depends,login:login_user):
   user=session.exec(select(User).where(User.email==login.email)).first()
   
   
   if not user:
        raise HTTPException(status_code=401, detail="invalid credentials")

   if not verify_password(login.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="invalid credentials")
 
   return user
   
