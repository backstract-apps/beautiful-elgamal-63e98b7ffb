

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-869e8c8986a54e2bad16f69db4098268-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc2OTQ3ODUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlNmRkLWE3MDEtNzM2OS05MzQ4LWQyOWM3ODQ1N2FhNCJdfSwicnciOnsibnMiOlsiMDE5ZGU2ZGQtYTcwMS03MzY5LTkzNDgtZDI5Yzc4NDU3YWE0Il19fSwicmlkIjoiMTViMjJmYzEtM2NhNS00NWFlLTkyN2YtOTVjNjAxOWRkODhiIn0.S-vTe4FO5OWGhC1Ru_tKKXZQRvdERR3fVb_SN-C4XanxjXbZ3vI_K7ytdYr92m4eoHY3d1tp6rEN4OlWUheBDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

