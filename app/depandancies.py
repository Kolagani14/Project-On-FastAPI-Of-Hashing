from fastapi import Depends
from typing import Annotated
from app.database import Session,get_session
from passlib.context import CryptContext
session_depends=Annotated[Session,Depends(get_session)]
pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")
