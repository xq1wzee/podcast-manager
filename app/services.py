
from app.repositories import (PodcastRepository, EpisodeRepository, QueueRepository)
from app.patterns.adapters import PodcastDataAdapter
from app.patterns.strategies import SortByPosition

class PodcastService:
    def __init__(self, repository: PodcastRepository):
        self.repository = repository

    def create_podcast(self, title: str, author: str, description: str = ""):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Название подкаста не может быть пустым")
        if not isinstance(author, str) or not author.strip():
            raise ValueError("Автор не может быть пустым")
        if not isinstance(description, str):
            raise ValueError("Описание должно быть текстом")
        return self.repository.create(title.strip(), author.strip(), description.strip())

    def import_podcast(self, data: dict):
        if not isinstance(data, dict):
            raise ValueError("Данные подкаста должны быть словарём")
        adapted_data = PodcastDataAdapter.from_dict(data)
        return self.create_podcast(**adapted_data)

    def get_podcasts(self):
        return self.repository.get_all()

class EpisodeService:
    def __init__(self, repository: EpisodeRepository, podcast_repository: PodcastRepository):
        self.repository = repository
        self.podcast_repository = podcast_repository

    def create_episode(self, title: str, duration: int, podcast_id: int):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Название выпуска не может быть пустым")
        if not isinstance(duration, int) or isinstance(duration, bool) or duration <= 0:
            raise ValueError("Длительность должна быть целым числом больше нуля")
        if not isinstance(podcast_id, int) or isinstance(podcast_id, bool):
            raise ValueError("ID подкаста должен быть целым числом")
        if self.podcast_repository.get_by_id(podcast_id) is None:
            raise ValueError("Подкаст не найден")
        return self.repository.create(title.strip(), duration, podcast_id)

    def update_progress(self, episode_id: int, progress: int):
        if not isinstance(episode_id, int) or isinstance(episode_id, bool):
            raise ValueError("ID выпуска должен быть целым числом")
        if not isinstance(progress, int) or isinstance(progress, bool):
            raise ValueError("Прогресс должен быть целым числом")
        episode = self.repository.get_by_id(episode_id)
        if episode is None:
            raise ValueError("Выпуск не найден")
        if progress < 0 or progress > episode.duration:
            raise ValueError("Некорректный прогресс прослушивания")
        return self.repository.update(episode_id, progress=progress)

class QueueService:
    def __init__(self, repository: QueueRepository, episode_repository: EpisodeRepository):
        self.repository = repository
        self.episode_repository = episode_repository

    def add_to_queue(self, episode_id: int):
        if not isinstance(episode_id, int) or isinstance(episode_id, bool):
            raise ValueError("ID выпуска должен быть целым числом")
        episode = self.episode_repository.get_by_id(episode_id)
        if episode is None:
            raise ValueError("Выпуск не найден")
        queue = self.repository.get_all()
        if any(item.episode_id == episode_id for item in queue):
            raise ValueError("Этот выпуск уже находится в очереди")
        position = max((item.position for item in queue), default=0) + 1
        return self.repository.add(episode_id, position)

    def get_queue(self, strategy=None):
        queue = self.repository.get_all()
        if strategy is None:
            strategy = SortByPosition()
        return strategy.sort(queue)

    def remove_from_queue(self, item_id: int):
        return self.repository.remove(item_id)

    def move_in_queue(self, item_id: int, new_position: int):
        if not isinstance(new_position, int) or isinstance(new_position, bool):
            raise ValueError("Позиция должна быть целым числом")
        if new_position < 1:
            raise ValueError("Позиция должна быть больше нуля")
        item = self.repository.update_position(item_id, new_position)
        if item is None:
            raise ValueError("Элемент очереди не найден")
        return item