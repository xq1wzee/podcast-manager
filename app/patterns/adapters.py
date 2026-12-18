class PodcastDataAdapter:
    """Преобразует данные подкаста из внешнего формата в формат приложения"""
    @staticmethod
    def from_dict(data: dict) -> dict:
        title = str(data.get("title", "")).strip()
        author = str(data.get("author", "")).strip()
        description = str(data.get("description", "")).strip()
        return {"title": title, "author": author, "description": description}