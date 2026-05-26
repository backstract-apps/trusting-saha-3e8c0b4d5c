

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-f4bb6206dd194eef86b8cd8bda0d1fcc-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzk3ODE0NjgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWU2MzNkLWY2MDEtN2ViNS1iZjE4LTQwMDIzOGIyZDYyNCJdfSwicnciOnsibnMiOlsiMDE5ZTYzM2QtZjYwMS03ZWI1LWJmMTgtNDAwMjM4YjJkNjI0Il19fSwicmlkIjoiNTVmZGMyYzktMDk4My00NTUwLTk0YWEtNDhhMzYwYzViM2U2In0.v68sjZX9z01uJ_CzZUXE-2nwOefxfRskhzsEf1wg1lgRoPKVKR0DqxP8JYPBxlID4yd1NtZwna40lhy06G_4BA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

