import re
import json


def csv_to_records(text: str) -> list[dict]:
    if not text.strip():
        return []

    lines = text.strip().splitlines()
    headers = [header.strip() for header in lines[0].split(",")]

    records = []

    for line in lines[1:]:
        if not line.strip():
            continue

        values = [value.strip() for value in line.split(",")]
        record = dict(zip(headers, values))
        records.append(record)

    return records


def parse_settings(lines: list[str]) -> dict:
    import re

    settings = {}
    current_list_key = None

    for line in lines:
        line = line.split("#", 1)[0].strip()

        if not line:
            continue

        if line.startswith("- ") and current_list_key is not None:
            value = line[2:].strip()
            settings[current_list_key].append(value)
            continue

        if ":" not in line:
            continue

        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()

        if not value:
            settings[key] = []
            current_list_key = key
            continue

        current_list_key = None

        if value.lower() in ("true", "yes"):
            settings[key] = True
        elif value.lower() in ("false", "no"):
            settings[key] = False
        elif re.fullmatch(r"[+-]?\d+", value):
            settings[key] = int(value)
        elif re.fullmatch(r"[+-]?(?:\d+\.\d*|\.\d+)", value):
            settings[key] = float(value)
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