import sys


def parse_log_line(line: str) -> dict:
    """
    Розбирає один рядок логу.
    """
    parts = line.strip().split(" ", 3)

    if len(parts) < 4:
        raise ValueError("Неправильний формат рядка логу")

    return {
        "date": parts[0],
        "time": parts[1],
        "level": parts[2],
        "message": parts[3]
    }


def load_logs(file_path: str) -> list:
    """
    Завантажує логи з файлу у список.
    """
    logs = []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line != "":
                    logs.append(parse_log_line(line))

    except FileNotFoundError:
        print(f"Файл '{file_path}' не знайдено.")
        return []
    except PermissionError:
        print(f"Помилка: немає доступу до файлу '{file_path}'.")
        return []
    except Exception as e:
        print(f"Сталася помилка: {e}")
        return []

    return logs


def filter_logs_by_level(logs: list, level: str) -> list:
    """
    Повертає тільки ті логи, які мають потрібний рівень.
    """
    level = level.upper()

    filtered = list(filter(lambda log: log["level"] == level, logs))

    return filtered


def count_logs_by_level(logs: list) -> dict:
    """
    Рахує кількість логів для кожного рівня.
    """
    counts = {}

    for log in logs:
        level = log["level"]

        if level in counts:
            counts[level] += 1
        else:
            counts[level] = 1

    return counts


def display_log_counts(counts: dict):
    """
    Виводить таблицю з кількістю логів.
    """
    print("Рівень логування | Кількість")
    print("-----------------|----------")
    print(f"INFO             | {counts.get('INFO', 0)}")
    print(f"DEBUG            | {counts.get('DEBUG', 0)}")
    print(f"ERROR            | {counts.get('ERROR', 0)}")
    print(f"WARNING          | {counts.get('WARNING', 0)}")


def main():
    """
    Основна функція програми.
    """
    if len(sys.argv) < 2:
        print("Використання: python main.py logfile.log [level]")
        return

    file_path = sys.argv[1]
    logs = load_logs(file_path)

    if not logs:
        return

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if len(sys.argv) >= 3:
        level = sys.argv[2]
        filtered_logs = filter_logs_by_level(logs, level)

        print()
        print(f"Деталі логів для рівня '{level.upper()}':")

        for log in filtered_logs:
            print(f"{log['date']} {log['time']} - {log['message']}")


if __name__ == "__main__":
    main()
