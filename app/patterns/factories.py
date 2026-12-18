from abc import ABC, abstractmethod
from app.models import Podcast, Episode

class ModelFactory(ABC):
    """Базовая фабрика для создания объектов"""
    @abstractmethod
    def create(self, **kwargs):
        pass

class PodcastFactory(ModelFactory):
    """Фабрика для создания подкастов"""
    def create(self, **kwargs):
        return Podcast(**kwargs)

class EpisodeFactory(ModelFactory):
    """Фабрика для создания выпусков"""
    def create(self, **kwargs):
        return Episode(**kwargs)