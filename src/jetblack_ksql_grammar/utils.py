def represents_int(s: str) -> bool:
    try:
        int(s)
    except ValueError:
        return False
    else:
        return True


def as_int_or_float(s: str) -> int | float:
    if represents_int(s):
        return int(s)
    else:
        return float(s)
