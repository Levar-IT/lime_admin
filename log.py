import sys
import logging
from logging.handlers import RotatingFileHandler

# Создание логгера
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)  # Устанавливаем уровень логирования

# Создание обработчика для записи логов в файл с ротацией
max_bytes = 4 * 1024 * 1024  # Максимальный размер файла в байтах (например, 4 МБ)
backup_count = 25  # Количество резервных файлов

# Инициализация. Замените имя файла на соответствующее требования вашего проекта
project_log_handler = RotatingFileHandler(filename='logs/lime_ai.log', maxBytes=max_bytes, backupCount=backup_count)
project_log_handler.setLevel(logging.DEBUG)  # Устанавливаем уровень для обработчика
# Создание формата для логов
project_log_handler.setFormatter(logging.Formatter('%(asctime)s %(filename)s.%(funcName)s %(lineno)d - %(levelname)s: %(message)s'))

# Вывод лога в стандартный вывод
stream_log_handler = logging.StreamHandler(stream=sys.stdout)
stream_log_handler.setLevel(logging.INFO)
stream_log_handler.setFormatter(logging.Formatter("%(asctime)s %(filename)s.%(funcName)s %(lineno)d - %(levelname)s: %(message)s"))

# Добавление обработчика к логгеру
logger.addHandler(project_log_handler)
logger.addHandler(stream_log_handler)
