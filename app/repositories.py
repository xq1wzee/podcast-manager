from sqlalchemy.orm import Session
from app.models import Podcast, Episode, QueueItem
from app.patterns.factories import PodcastFactory, EpisodeFactory

class PodcastRepository:

    def __init__(self, db: Session, factory=None):
        self.db = db
        self.factory = factory or PodcastFactory()

    def create(self, title: str, author: str, description: str = ""):
        podcast = self.factory.create(title=title, author=author, description=description)
        self.db.add(podcast)
        self.db.commit()
        self.db.refresh(podcast)
        return podcast

    def get_all(self):
        return self.db.query(Podcast).all()

    def get_by_id(self, podcast_id: int):
        return self.db.query(Podcast).filter(Podcast.id == podcast_id).first()

    def update(self, podcast_id: int, **kwargs):
        podcast = self.get_by_id(podcast_id)
        if podcast is None:
            return None
        for key, value in kwargs.items():
            if key in {"title", "author", "description"}:
                setattr(podcast, key, value)
        self.db.commit()
        self.db.refresh(podcast)
        return podcast

    def delete(self, podcast_id: int):
        podcast = self.get_by_id(podcast_id)
        if podcast is None:
            return False
        self.db.delete(podcast)
        self.db.commit()
        return True

class EpisodeRepository:

    def __init__(self, db: Session, factory=None):
        self.db = db
        self.factory = factory or EpisodeFactory()

    def create(self, title: str, duration: int, podcast_id: int):
        episode = self.factory.create(title=title, duration=duration, podcast_id=podcast_id)
        self.db.add(episode)
        self.db.commit()
        self.db.refresh(episode)
        return episode

    def get_all(self):
        return self.db.query(Episode).all()

    def get_by_id(self, episode_id: int):
        return self.db.query(Episode).filter(Episode.id == episode_id).first()

    def update(self, episode_id: int, **kwargs):
        episode = self.get_by_id(episode_id)
        if episode is None:
            return None
        for key, value in kwargs.items():
            if key in {"title", "duration", "progress"}:
                setattr(episode, key, value)
        self.db.commit()
        self.db.refresh(episode)
        return episode

    def delete(self, episode_id: int):
        episode = self.get_by_id(episode_id)
        if episode is None:
            return False
        self.db.delete(episode)
        self.db.commit()
        return True

class QueueRepository:

    def __init__(self, db: Session):
        self.db = db

    def add(self, episode_id: int, position: int):
        item = QueueItem(episode_id=episode_id, position=position)
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def get_all(self):
        return self.db.query(QueueItem).order_by(QueueItem.position).all()

    def remove(self, item_id: int):
        item = self.db.query(QueueItem).filter(QueueItem.id == item_id).first()
        if item is None:
            return False
        self.db.delete(item)
        self.db.commit()
        return True

    def update_position(self, item_id: int, new_position: int):
        item = self.db.query(QueueItem).filter(QueueItem.id == item_id).first()
        if item is None:
            return None
        if new_position < 1:
            raise ValueError("Позиция должна быть больше нуля")
        item.position = new_position
        self.db.commit()
        self.db.refresh(item)
        return item