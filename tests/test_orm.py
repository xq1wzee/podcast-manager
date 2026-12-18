import pytest
from app.repositories import (PodcastRepository, EpisodeRepository, QueueRepository)

def test_create_podcast(db_session):
    repository = PodcastRepository(db_session)
    podcast = repository.create("Научный подкаст", "Анна", "О науке")
    assert podcast.id is not None
    assert podcast.title == "Научный подкаст"
    assert podcast.author == "Анна"

def test_create_episode(db_session):
    podcast_repo = PodcastRepository(db_session)
    episode_repo = EpisodeRepository(db_session)
    podcast = podcast_repo.create("История", "Пётр", "Исторический подкаст")
    episode = episode_repo.create("Древний мир", 2400, podcast.id)
    assert episode.id is not None
    assert episode.title == "Древний мир"
    assert episode.duration == 2400
    assert episode.podcast_id == podcast.id

def test_podcast_crud(db_session):
    repository = PodcastRepository(db_session)
    podcast = repository.create("История", "Анна", "О прошлом")
    assert repository.get_by_id(podcast.id).title == "История"
    assert len(repository.get_all()) == 1
    updated = repository.update(podcast.id, title="История мира")
    assert updated.title == "История мира"
    assert repository.delete(podcast.id) is True
    assert repository.get_by_id(podcast.id) is None

def test_episode_crud(db_session):
    podcast_repo = PodcastRepository(db_session)
    episode_repo = EpisodeRepository(db_session)
    podcast = podcast_repo.create("Наука", "Иван")
    episode = episode_repo.create("Космос", 3600, podcast.id)
    assert episode_repo.get_by_id(episode.id).title == "Космос"
    assert len(episode_repo.get_all()) == 1
    updated = episode_repo.update(episode.id, progress=600)
    assert updated.progress == 600
    assert episode_repo.delete(episode.id) is True
    assert episode_repo.get_by_id(episode.id) is None

def test_queue_order_and_remove(db_session):
    podcast_repo = PodcastRepository(db_session)
    episode_repo = EpisodeRepository(db_session)
    queue_repo = QueueRepository(db_session)
    podcast = podcast_repo.create("Подкаст", "Автор")
    episode1 = episode_repo.create("Выпуск 1", 1000, podcast.id)
    episode2 = episode_repo.create("Выпуск 2", 1200, podcast.id)
    item1 = queue_repo.add(episode1.id, 2)
    item2 = queue_repo.add(episode2.id, 1)
    queue = queue_repo.get_all()
    assert len(queue) == 2
    assert queue[0].episode_id == episode2.id
    assert queue[1].episode_id == episode1.id
    assert queue_repo.remove(item2.id) is True
    assert len(queue_repo.get_all()) == 1
    assert queue_repo.remove(9999) is False

def test_update_queue_position(db_session):
    podcast_repo = PodcastRepository(db_session)
    episode_repo = EpisodeRepository(db_session)
    queue_repo = QueueRepository(db_session)
    podcast = podcast_repo.create("Наука", "Анна")
    episode = episode_repo.create("Космос", 1800, podcast.id)
    item = queue_repo.add(episode.id, 1)
    updated = queue_repo.update_position(item.id, 3)
    assert updated.position == 3

def test_update_missing_queue_item(db_session):
    queue_repo = QueueRepository(db_session)
    result = queue_repo.update_position(9999, 2)
    assert result is None

def test_update_queue_position_invalid(db_session):
    podcast_repo = PodcastRepository(db_session)
    episode_repo = EpisodeRepository(db_session)
    queue_repo = QueueRepository(db_session)
    podcast = podcast_repo.create("Наука", "Анна")
    episode = episode_repo.create("Космос", 1800, podcast.id)
    item = queue_repo.add(episode.id, 1)
    with pytest.raises(ValueError):
        queue_repo.update_position(item.id, 0)
