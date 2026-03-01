from app.core.db import engine
from app.models.models import SQLModel

def init_db():
    print("Initializing Database...")
    SQLModel.metadata.create_all(engine)
    print("Database Initialized Successfully!")

if __name__ == "__main__":
    init_db()
