def is_number(s: str | int | float) -> bool:
    try:
        float(s)
        return True
    except (ValueError, TypeError):
        return False


def add(a: str | int | float, b: str | int | float) -> float:
    if is_number(a) and is_number(b):
        return float(a) + float(b)

    raise ValueError("Указано не число")
