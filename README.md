# Podcast Manager

Консольное приложение для управления подкастами, выпусками и очередью прослушивания

## Возможности

- Создание и просмотр подкастов
- Добавление и просмотр выпусков
- Отслеживание прогресса прослушивания
- Добавление выпусков в очередь
- Удаление элементов из очереди
- Изменение порядка элементов очереди
- Сортировка очереди по позиции, длительности и прогрессу

## Используемые технологии

- Python 3
- SQLAlchemy
- SQLite
- Pytest
- Unittest.mock

## Паттерны проектирования

В проекте реализованы три паттерна:

- **Factory Method** — создание объектов подкастов и выпусков через фабрики
- **Adapter** — преобразование входных данных подкаста к формату приложения
- **Strategy** — разные способы сортировки очереди прослушивания

## Структура проекта

```text
podcast-manager/
├── app/
│   ├── database.py
│   ├── models.py
│   ├── repositories.py
│   ├── services.py
│   └── patterns/
│       ├── factories.py
│       ├── adapters.py
│       └── strategies.py
├── tests/
│   ├── conftest.py
│   ├── test_orm.py
│   └── test_services.py
├── main.py
├── requirements.txt
└── README.md
```

## Установка и запуск

Клонировать репозиторий:

```bash
git clone https://github.com/xq1wzee/podcast-manager.git
cd podcast-manager
```

Создать виртуальное окружение:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Установить зависимости:

```bash
pip install -r requirements.txt
```

Запустить приложение:

```bash
python main.py
```

## Запуск тестов

```bash
pytest -v
```

Тесты проверяют работу ORM, репозиториев, сервисов и паттернов проектирования
