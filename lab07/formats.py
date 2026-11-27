
import json


def csv_to_records(text: str) -> list[dict]:
    lines = text.strip().splitlines()

    if not lines:
        return []

    headers = lines[0].split(",")
    records = []

    for line in lines[1:]:
        values = line.split(",")
        record = dict(zip(headers, values))
        records.append(record)

    return records


def parse_settings(lines: list[str]) -> dict:
    settings = {}
    current_list_key = None

    for line in lines:
        # Убираем комментарии и пробелы по краям
        line = line.split("#", 1)[0].strip()

        # Пропускаем пустые строки
        if not line:
            continue

        # Элемент списка
        if line.startswith("- ") and current_list_key is not None:
            value = line[2:].strip()
            settings[current_list_key].append(value)
            continue

        # Обычная пара ключ: значение
        if ":" in line:
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip()

            if not value:
                # Ключ открывает список
                settings[key] = []
                current_list_key = key
            else:
                current_list_key = None

                if value.isdigit():
                    settings[key] = int(value)
                elif value.replace(".", "", 1).isdigit() and "." in value:
                    settings[key] = float(value)
                elif value.lower() in ("true", "yes"):
                    settings[key] = True
                elif value.lower() in ("false", "no"):
                    settings[key] = False
                else:
                    settings[key] = value

    return settings


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    result = []

    for row in rows:
        # Ищем дополнительную информацию по ключу
        additional = extra.get(row.get(key), {})

        # Дополнительные поля объединяем с основной записью
        # Основная запись имеет приоритет
        merged = {**additional, **row}
        result.append(merged)

    return result


def records_to_json(records: list[dict]) -> str:
    return json.dumps(
        records,
        ensure_ascii=False,
        indent=2,
        sort_keys=True
    )