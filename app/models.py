from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Podcast(Base):
    """Модель подкаста"""
    __tablename__ = "podcasts"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    author = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    episodes = relationship("Episode", back_populates="podcast", cascade="all, delete-orphan")

class Episode(Base):
    """Модель выпуска подкаста"""
    __tablename__ = "episodes"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    duration = Column(Integer, nullable=False)
    progress = Column(Integer, default=0, nullable=False)
    podcast_id = Column(Integer, ForeignKey("podcasts.id"), nullable=False)
    podcast = relationship("Podcast", back_populates="episodes")

    @property
    def is_completed(self):
        return self.progress >= self.duration

class QueueItem(Base):
    """Элемент очереди прослушивания"""
    __tablename__ = "queue_items"
    id = Column(Integer, primary_key=True, index=True)
    episode_id = Column(Integer, ForeignKey("episodes.id"), nullable=False, unique=True)
    position = Column(Integer, nullable=False)
    episode = relationship("Episode")