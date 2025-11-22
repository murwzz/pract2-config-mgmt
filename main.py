import json
import sys
import os


# Функция загрузки конфигурации из JSON-файла
def load_config(path):
    # Проверяем, существует ли файл
    if not os.path.exists(path):
        raise FileNotFoundError(f"Файл конфигурации не найден: {path}")

    # Пытаемся открыть и разобрать JSON
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        raise ValueError("Ошибка: файл не является корректным JSON.")

    return data


# Функция проверки параметров
def validate_config(cfg):
    # Список обязательных ключей
    required = [
        "package_name",
        "repo_url",
        "test_mode",
        "output_file",
        "max_depth",
        "filter_substring"
    ]

    for key in required:
        if key not in cfg:
            raise ValueError(f"Ошибка: отсутствует обязательный параметр '{key}'.")

    # Простая проверка типов (как пример)
    if not isinstance(cfg["package_name"], str):
        raise TypeError("package_name должен быть строкой.")

    if not isinstance(cfg["repo_url"], str):
        raise TypeError("repo_url должен быть строкой.")

    if not isinstance(cfg["test_mode"], bool):
        raise TypeError("test_mode должен быть True/False.")

    if not isinstance(cfg["output_file"], str):
        raise TypeError("output_file должен быть строкой.")

    if not isinstance(cfg["max_depth"], int):
        raise TypeError("max_depth должен быть числом.")

    if not isinstance(cfg["filter_substring"], str):
        raise TypeError("filter_substring должен быть строкой.")

    return True


# Основная точка входа
def main():
    # Проверяем, указал ли пользователь путь к JSON-файлу
    if len(sys.argv) < 2:
        print("Использование: python3 main.py config.json")
        sys.exit(1)

    config_path = sys.argv[1]

    try:
        config = load_config(config_path)
        validate_config(config)
    except Exception as e:
        print(f"Ошибка: {e}")
        sys.exit(1)

    # Выводим параметры в виде ключ-значение
    print("\nПараметры конфигурации:")
    for key, value in config.items():
        print(f"{key} = {value}")


if __name__ == "__main__":
    main()
