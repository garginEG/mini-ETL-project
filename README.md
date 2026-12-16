# Mini ETL Project

[English](#english) | [Русский](#русский)

<a name="english"></a>
# 🇬🇧 English

A lightweight ETL pipeline built with Python that demonstrates extracting data from a REST API, filtering and transforming records, and exporting processed data to JSON.

The project uses the JSONPlaceholder API as a sample data source.

## Features

### Extract

- Sends HTTP GET requests to the JSONPlaceholder Posts API.
- Retrieves post records.
- Uses request timeouts.
- Checks HTTP responses with `raise_for_status()`.

### Transform

- Filters posts belonging to user ID `2`.
- Extracts relevant fields from each post.
- Creates a simplified data structure containing:
  - `post_id`
  - `title`
  - `title_length`

### Load

- Exports transformed records to a JSON file.
- Uses UTF-8 encoding.
- Preserves non-ASCII characters.
- Formats JSON output with indentation.

### Error Handling

- Handles HTTP and connection-related errors.
- Handles file operation errors.

## Tech Stack

- **Python**
- **Requests** — HTTP communication.
- **JSON** — structured data serialization.
- **filter() / map()** — data filtering and transformation.

## ETL Workflow

```text
JSONPlaceholder API
        |
        v
   Extract Data
        |
        v
   Filter Records
   (userId == 2)
        |
        v
 Transform Records
        |
        v
  Export to JSON
        |
        v
output/prepared_posts.json
```

## Output Structure

Each processed record contains:

| Field | Description |
|---|---|
| `post_id` | Original post ID |
| `title` | Post title |
| `title_length` | Number of characters in the title |

Example:

```json
[
    {
        "post_id": 11,
        "title": "Example post title",
        "title_length": 18
    }
]
```

The example illustrates the output structure. Actual records are retrieved from the API.

## Project Structure

```text
mini-ETL-project/
├── output/
│   └── prepared_posts.json
├── main.py
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/garginEG/mini-ETL-project.git
cd mini-ETL-project
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install requests
```

### 4. Prepare the output directory

Make sure the `output/` directory exists in the project root.

### 5. Run the pipeline

```bash
python main.py
```

After successful execution, the processed records will be saved to:

```text
output/prepared_posts.json
```

## Learning Objectives

This project was created to practice:

- Working with REST APIs.
- Sending HTTP requests and handling responses.
- Processing JSON data.
- Filtering collections using Python.
- Transforming records with `map()` and custom functions.
- Handling common request and file operation errors.
- Building a basic Extract, Transform, Load workflow.

## Roadmap

- [ ] Move API URL and parameters into configuration.
- [ ] Add reusable extraction and transformation functions.
- [ ] Add input and output data validation.
- [ ] Introduce structured logging.
- [ ] Add automated tests.
- [ ] Introduce PostgreSQL as a data destination.
- [ ] Explore scheduled ETL execution with Apache Airflow.

---

<a name="русский"></a>
# 🇷🇺 Русский

Небольшой ETL-пайплайн на Python, демонстрирующий получение данных из REST API, фильтрацию, трансформацию записей и экспорт обработанных данных в JSON.

В качестве источника данных используется API JSONPlaceholder.

## Возможности

### Extract — извлечение данных

- Выполнение HTTP GET-запросов к API JSONPlaceholder Posts.
- Получение записей о публикациях.
- Использование тайм-аутов запросов.
- Проверка HTTP-ответов с помощью `raise_for_status()`.

### Transform — обработка данных

- Фильтрация публикаций по `userId == 2`.
- Извлечение необходимых полей.
- Формирование упрощённой структуры данных:
  - `post_id`
  - `title`
  - `title_length`

### Load — загрузка данных

- Экспорт обработанных записей в JSON.
- Использование UTF-8.
- Сохранение не-ASCII символов.
- Форматирование JSON с отступами для удобного чтения.

### Обработка ошибок

- Обработка HTTP-ошибок и ошибок соединения.
- Обработка ошибок файловых операций.

## Технологии

- **Python**
- **Requests** — работа с HTTP-запросами.
- **JSON** — сериализация структурированных данных.
- **filter() / map()** — фильтрация и преобразование данных.

## Схема ETL-процесса

```text
API JSONPlaceholder
        |
        v
   Извлечение данных
        |
        v
   Фильтрация записей
    (userId == 2)
        |
        v
   Трансформация данных
        |
        v
     Экспорт в JSON
        |
        v
output/prepared_posts.json
```

## Структура выходных данных

Каждая обработанная запись содержит:

| Поле | Описание |
|---|---|
| `post_id` | Исходный ID публикации |
| `title` | Заголовок публикации |
| `title_length` | Количество символов в заголовке |

Пример:

```json
[
    {
        "post_id": 11,
        "title": "Example post title",
        "title_length": 18
    }
]
```

Пример демонстрирует структуру результата. Фактические записи загружаются из API.

## Структура проекта

```text
mini-ETL-project/
├── output/
│   └── prepared_posts.json
├── main.py
└── README.md
```

## Запуск проекта

### 1. Клонирование репозитория

```bash
git clone https://github.com/garginEG/mini-ETL-project.git
cd mini-ETL-project
```

### 2. Создание виртуального окружения

```bash
python -m venv .venv
```

Активация:

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Установка зависимостей

```bash
pip install requests
```

### 4. Подготовка папки для результатов

Убедись, что в корне проекта существует папка `output/`.

### 5. Запуск пайплайна

```bash
python main.py
```

После успешного выполнения обработанные записи сохраняются в:

```text
output/prepared_posts.json
```

## Что демонстрирует проект

Проект создан для практики следующих навыков:

- Работа с REST API.
- Выполнение HTTP-запросов и обработка ответов.
- Обработка JSON-данных.
- Фильтрация коллекций в Python.
- Трансформация записей с использованием `map()` и собственных функций.
- Обработка распространённых ошибок запросов и файловых операций.
- Создание базового Extract, Transform, Load процесса.

## Планы развития

- [ ] Вынести URL API и параметры в конфигурацию.
- [ ] Добавить переиспользуемые функции извлечения и трансформации.
- [ ] Добавить валидацию входных и выходных данных.
- [ ] Добавить структурированное логирование.
- [ ] Написать автоматические тесты.
- [ ] Добавить PostgreSQL в качестве хранилища данных.
- [ ] Изучить запуск ETL по расписанию с помощью Apache Airflow.