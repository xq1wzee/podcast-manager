import pytest
from unittest.mock import Mock
from app.services import (PodcastService, EpisodeService, QueueService)

def test_create_podcast_success():
    repository = Mock()
    repository.create.return_value = "Новый подкаст"
    service = PodcastService(repository)
    result = service.create_podcast("Технологии", "Иван")
    assert result == "Новый подкаст"
    repository.create.assert_called_once_with("Технологии", "Иван", "")

def test_create_podcast_empty_title():
    repository = Mock()
    service = PodcastService(repository)
    with pytest.raises(ValueError):
        service.create_podcast("", "Иван")
    repository.create.assert_not_called()

def test_create_episode_invalid_duration():
    repository = Mock()
    podcast_repository = Mock()
    service = EpisodeService(repository, podcast_repository)
    with pytest.raises(ValueError):
        service.create_episode("Новый выпуск", 0, 1)
    repository.create.assert_not_called()
    podcast_repository.get_by_id.assert_not_called()

def test_create_episode_podcast_not_found():
    repository = Mock()
    podcast_repository = Mock()
    podcast_repository.get_by_id.return_value = None
    service = EpisodeService(repository, podcast_repository)
    with pytest.raises(ValueError, match="Подкаст не найден"):
        service.create_episode("Новый выпуск", 100, 1)
    repository.create.assert_not_called()

def test_update_progress_invalid_value():
    repository = Mock()
    episode = Mock()
    episode.duration = 1800
    repository.get_by_id.return_value = episode
    podcast_repository = Mock()
    service = EpisodeService(repository, podcast_repository)
    with pytest.raises(ValueError):
        service.update_progress(1, 2000)
    repository.update.assert_not_called()

def test_update_progress_episode_not_found():
    repository = Mock()
    repository.get_by_id.return_value = None
    service = EpisodeService(repository, Mock())
    with pytest.raises(ValueError, match="Выпуск не найден"):
        service.update_progress(999, 100)
    repository.update.assert_not_called()

def test_add_duplicate_episode_to_queue():
    repository = Mock()
    episode_repository = Mock()
    episode_repository.get_by_id.return_value = Mock()
    existing_item = Mock()
    existing_item.episode_id = 10
    repository.get_all.return_value = [existing_item]
    service = QueueService(repository, episode_repository)
    with pytest.raises(ValueError):
        service.add_to_queue(10)
    repository.add.assert_not_called()

def test_add_missing_episode_to_queue():
    repository = Mock()
    episode_repository = Mock()
    episode_repository.get_by_id.return_value = None
    service = QueueService(repository, episode_repository)
    with pytest.raises(ValueError, match="Выпуск не найден"):
        service.add_to_queue(999)
    repository.add.assert_not_called()
    repository.get_all.assert_not_called()

def test_podcast_data_adapter():
    from app.patterns.adapters import PodcastDataAdapter
    result = PodcastDataAdapter.from_dict({"title": "  Python Podcast  ", "author": "  Иван  ", "description": "  О программировании  "})
    assert result == {"title": "Python Podcast", "author": "Иван", "description": "О программировании"}

def test_import_podcast():
    repository = Mock()
    repository.create.return_value = "created"
    service = PodcastService(repository)
    result = service.import_podcast({"title": "Python Podcast", "author": "Иван", "description": "О программировании"})
    assert result == "created"
    repository.create.assert_called_once_with("Python Podcast", "Иван", "О программировании")


from types import SimpleNamespace
from app.patterns.strategies import (SortByPosition, SortByDuration, SortByProgress)

def test_sort_queue_by_position():
    items = [SimpleNamespace(position=3), SimpleNamespace(position=1), SimpleNamespace(position=2)]
    result = SortByPosition().sort(items)
    assert [item.position for item in result] == [1, 2, 3]

def test_sort_queue_by_duration():
    items = [SimpleNamespace(episode=SimpleNamespace(duration=300)), SimpleNamespace(episode=SimpleNamespace(duration=100)), SimpleNamespace(episode=SimpleNamespace(duration=200))]
    result = SortByDuration().sort(items)
    assert [item.episode.duration for item in result] == [100, 200, 300]

def test_sort_queue_by_progress():
    items = [SimpleNamespace(episode=SimpleNamespace(progress=20)), SimpleNamespace(episode=SimpleNamespace(progress=80)), SimpleNamespace(episode=SimpleNamespace(progress=50))]
    result = SortByProgress().sort(items)
    assert [item.episode.progress for item in result] == [80, 50, 20]