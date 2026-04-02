from app.depandancies import pwd_context
def hash_password(password:str):
   return pwd_context.hash(password)
def verify_password(plain:str,hashed:str):
   return pwd_context.verify(plain,hashed)