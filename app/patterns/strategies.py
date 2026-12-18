from abc import ABC, abstractmethod

class QueueSortStrategy(ABC):
    """Базовая стратегия сортировки очереди"""
    @abstractmethod
    def sort(self, items):
        pass

class SortByPosition(QueueSortStrategy):
    """Сортировка по позиции в очереди"""
    def sort(self, items):
        return sorted(items, key=lambda item: item.position)

class SortByDuration(QueueSortStrategy):
    """Сортировка по длительности выпуска"""
    def sort(self, items):
        return sorted(items, key=lambda item: item.episode.duration)

class SortByProgress(QueueSortStrategy):
    """Сортировка по прогрессу прослушивания"""
    def sort(self, items):
        return sorted(items, key=lambda item: item.episode.progress, reverse=True)