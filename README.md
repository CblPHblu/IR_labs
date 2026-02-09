# Лабораторные работы по курсу «Информационный поиск»

Выполнил: Филатов Алексей Кириллович М8О-406Б-22

Выгруженная коллекция документов в формате `csv`: https://drive.google.com/file/d/1OlpuhN8dsbMQYvvhGc0hrbBg3npxiIWL/view?usp=drive_link

Этот репозиторий содержит краулер на Python, экспорт данных в текстовый корпус и небольшой C++ набор программ для построения булевого индекса и интерактивного поиска.

Файлы и структура проекта
- `config.yaml` — конфигурация краулера (MongoDB, источники, логика).
- `crawler.py` — многопоточный краулер (Python).
- `corpus_dump.py` — экспорт документов из MongoDB в `corpus_dump.txt`.
- `zipf_analysis.py` — анализ распределения Ципфа в корпусе (визуализация).
- `requirements.txt` — Python зависимости.
- `IR/` — C++ исходники и утилита поиска (`main`).

Краткий обзор этапов
1. Запустить MongoDB (рекомендуется через Docker).
2. Установить Python-зависимости в виртуальном окружении и запустить `crawler.py` для сбора документов.
3. Экспортировать документы в `corpus_dump.txt` с помощью `corpus_dump.py`.
4. (Опционально) Анализ корпуса: `python3 zipf_analysis.py` для визуализации распределения Ципфа.
5. Скомпилировать C++ код в `IR/` и построить булев индекс.
6. Запустить интерактивный интерфейс поиска.

Подробная инструкция

1) Требования

- Linux (инструкции ориентированы на Ubuntu/Debian)
- Python 3.8+
- `pip` / `virtualenv` или `venv`
- `g++` для компиляции C++
- Docker (рекомендуется для MongoDB) или локальный MongoDB

2) Подготовка Python-окружения

```bash
cd IR_labs
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

3) Запуск MongoDB (рекомендуемый — Docker)

```bash
# Запуск MongoDB в контейнере и проброс на порт 27018
docker run -d -p 27018:27017 --name mongodb mongo:latest

# Проверить контейнер
docker ps --filter name=mongodb
```

Также можно установить MongoDB через официальный репозиторий.

4) Настройка `config.yaml`

- По умолчанию `config.yaml` уже содержит пример источников. Важные поля:
	- `logic.user_agent` — имя user agent.
	- `db.uri` — адрес MongoDB (по умолчанию `mongodb://localhost:27018`).
	- `sources` — список источников для краулера.
	- `logic.*_target` — целевые количества документов для соответствующих источников (краулер автоматически читает все `*_target`).

5) Запуск краулера

```bash
source venv/bin/activate
python3 crawler.py config.yaml
```

Краулер создаст записи в MongoDB. Логи показывают прогресс; по умолчанию выводится статистика (docs, очередь, скорость).

6) Экспорт корпуса в текст

Когда краулер собрал данные, экспортируйте их в текстовый корпус:

```bash
source venv/bin/activate
python3 corpus_dump.py
```

В результате будет создан `corpus_dump.txt` в корне проекта.

7) Анализ Ципфа (опционально)

Для анализа распределения частот слов в корпусе (закон Ципфа):

```bash
source venv/bin/activate
python3 zipf_analysis.py corpus_dump.txt zipf_plot.png
```

или с параметрами по умолчанию:

```bash
python3 zipf_analysis.py
```

Скрипт генерирует график распределения Ципфа с визуализацией реальных данных корпуса и теоретических моделей (Ципф и Мандельброт).

7) Компиляция C++

Перейдите в папку `IR` и соберите все `.cpp` вместе:

```bash
cd IR
g++ -std=c++17 -Wall -O2 *.cpp -o main
```

Если у вас нет `g++`, установите через пакетный менеджер:

```bash
sudo apt update
sudo apt install build-essential
```

8) Построение булевого индекса

```bash
cd IR
./main build ../corpus_dump.txt boolean_index.bin
# Ожидайте вывода "OK"
```

9) Запуск интерактивного поиска

```bash
cd IR
./main ui boolean_index.bin ../corpus_dump.txt
```

Примеры использования в интерактивном режиме:
- Вводите boolean-запросы: `машинный AND обучение`, `искусственный OR робот`, `NOT электроника`.
- Команды: `:open N` — открыть N-ый результат; `:exit` — выйти.

10) Отладка

- Просмотр логов MongoDB (Docker): `docker logs -f mongodb`
- Перезапуск контейнера: `docker stop mongodb && docker start mongodb`
- Очистка коллекций (внимание — удалит данные):
	```bash
	docker exec -it mongodb mongo --eval 'db.getSiblingDB("IR").labs_queue.drop(); db.getSiblingDB("IR").labs_doc.drop();'
	```


