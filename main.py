from app.database import engine, Base, SessionLocal
from app import models
from app.repositories import (PodcastRepository, EpisodeRepository, QueueRepository)
from app.services import (PodcastService, EpisodeService, QueueService)
from app.patterns.strategies import (SortByPosition, SortByDuration, SortByProgress)

def show_menu():
    print("\n========== PODCAST MANAGER ==========")
    print("1. Создать подкаст")
    print("2. Показать все подкасты")
    print("3. Добавить выпуск")
    print("4. Показать все выпуски")
    print("5. Обновить прогресс прослушивания")
    print("6. Добавить выпуск в очередь")
    print("7. Показать очередь")
    print("8. Удалить элемент из очереди")
    print("9. Изменить порядок сортировки очереди")
    print("0. Выход")
    print("=====================================")

def main():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        podcast_repo = PodcastRepository(db)
        episode_repo = EpisodeRepository(db)
        queue_repo = QueueRepository(db)
        podcast_service = PodcastService(podcast_repo)
        episode_service = EpisodeService(episode_repo, podcast_repo)
        queue_service = QueueService(queue_repo, episode_repo)
        while True:
            show_menu()
            choice = input("Выберите действие: ").strip()
            try:
                if choice == "1":
                    title = input("Название подкаста: ")
                    author = input("Автор: ")
                    description = input("Описание: ")
                    podcast = podcast_service.create_podcast(title, author, description)
                    print(f"Подкаст создан. ID: {podcast.id}")
                elif choice == "2":
                    podcasts = podcast_service.get_podcasts()
                    if not podcasts:
                        print("Подкастов пока нет")
                    else:
                        for podcast in podcasts:
                            print(f"ID: {podcast.id} | "f"{podcast.title} | Автор: {podcast.author}")
                elif choice == "3":
                    podcasts = podcast_service.get_podcasts()
                    if not podcasts:
                        print("Сначала создайте подкаст")
                        continue
                    for podcast in podcasts:
                        print(f"ID: {podcast.id} | {podcast.title}")
                    podcast_id = int(input("ID подкаста: "))
                    if podcast_repo.get_by_id(podcast_id) is None:
                        print("Подкаст не найден")
                        continue
                    title = input("Название выпуска: ")
                    duration = int(input("Длительность в секундах: "))
                    episode = episode_service.create_episode(title, duration, podcast_id)
                    print(f"Выпуск создан. ID: {episode.id}")
                elif choice == "4":
                    episodes = episode_repo.get_all()
                    if not episodes:
                        print("Выпусков пока нет")
                    else:
                        for episode in episodes:
                            print(f"ID: {episode.id} | {episode.title} | "f"{episode.progress}/{episode.duration} сек. | "f"Завершён: {'Да' if episode.is_completed else 'Нет'}")
                elif choice == "5":
                    episode_id = int(input("ID выпуска: "))
                    progress = int(input("Прослушано секунд: "))
                    episode = episode_service.update_progress(episode_id, progress)
                    print(f"Прогресс обновлён: {episode.progress} сек.")
                elif choice == "6":
                    episode_id = int(input("ID выпуска: "))
                    item = queue_service.add_to_queue(episode_id)
                    print(f"Выпуск добавлен в очередь. ID элемента: {item.id}")
                elif choice == "7":
                    print("Сортировка:")
                    print("1. По позиции")
                    print("2. По длительности")
                    print("3. По прогрессу прослушивания")
                    sort_choice = input("Выберите сортировку: ")
                    strategies = {"1": SortByPosition(), "2": SortByDuration(), "3": SortByProgress()}
                    strategy = strategies.get(sort_choice)
                    if strategy is None:
                        print("Неизвестный вариант сортировки")
                        continue
                    queue = queue_service.get_queue(strategy)
                    if not queue:
                        print("Очередь пуста")
                    else:
                        for item in queue:
                            print(f"ID: {item.id} | "f"Позиция: {item.position} | "f"Выпуск: {item.episode.title} | "f"Длительность: {item.episode.duration} сек")
                elif choice == "8":
                    item_id = int(input("ID элемента очереди: "))
                    if queue_service.remove_from_queue(item_id):
                        print("Элемент удалён")
                    else:
                        print("Элемент не найден")
                elif choice == "9":
                    item_id = int(input("ID элемента очереди: "))
                    new_position = int(input("Новая позиция: "))
                    item = queue_service.move_in_queue(item_id, new_position)
                    print(f"Позиция элемента изменена на {item.position}.")
                elif choice == "0":
                    print("Работа завершена")
                    break
                else:
                    print("Неизвестная команда. Попробуйте ещё раз")
            except ValueError as error:
                print(f"Ошибка: {error}")
            except Exception as error:
                print(f"Не удалось выполнить операцию: {error}")
    finally:
        db.close()

if __name__ == "__main__":
    main()
