from sqlalchemy import Column, Integer, String, DateTime, Text
from .db import Base
from datetime import datetime

class Article(Base):
    __tablename__ = "articles"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(1000))
    link = Column(String(2000), unique=True, index=True)
    source = Column(String(200))
    published = Column(DateTime, default=datetime.utcnow)
    content = Column(Text)

class Topic(Base):
    __tablename__ = "topics"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500))
    summary = Column(Text)
    sentiment = Column(String(50))
    article_count = Column(Integer, default=0)
