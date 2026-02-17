

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-db7381866ad74594bcac0fb660675337-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzEyMTkwNDcsInAiOnsicm9hIjp7Im5zIjpbImFmOGI3MTk5LWFhZmQtNDY4Yy05NzI3LTAzYWQ2MWJiMWMxNCJdfSwicnciOnsibnMiOlsiYWY4YjcxOTktYWFmZC00NjhjLTk3MjctMDNhZDYxYmIxYzE0Il19fSwicmlkIjoiOTUyMGExZjQtOGFhNC00MWVmLTg4OWItNTc3YWI5MmUwZWY1In0.SQBRsdhN2jnBE02DZT0R0HwE4MxYISmZkpFZiYf33G8Ly3fWfQzND6oUSmLhwJt-j0bPtuKl6xNt3fhKBHjADQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

