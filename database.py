

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-f562183ac65c4c8993dab48955856499-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzEzMTEyNDksInAiOnsicm9hIjp7Im5zIjpbIjk0NjYwN2U5LWI1NzgtNGE4Ni1hNjRmLWU5NzZkMzM3ZmU3MCJdfSwicnciOnsibnMiOlsiOTQ2NjA3ZTktYjU3OC00YTg2LWE2NGYtZTk3NmQzMzdmZTcwIl19fSwicmlkIjoiYzkzZmVjMjMtNmJhYS00NGJhLWJkZDMtYzM4YzlkZThlY2EwIn0.ipPGo5_o_LhiUVAXpBgLlY-guWs-mIWrXT2ix55ur98FGsExgTMnsLmjiP_7sZrPZ0gDAM1JkBkA49CO7AfZBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

