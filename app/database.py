from sqlmodel import SQLModel,create_engine,Session
url="sqlite:///./nani.db"
engine=create_engine(url,echo=True)
def get_session():
   with Session(engine) as session:
      yield session