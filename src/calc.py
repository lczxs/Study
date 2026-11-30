def add(a: float, b: float) -> float:
    return a + b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("除数不能为 0")
    return a / b


def percent(part: float, total: float) -> float:
    """返回 part 占 total 的百分比。"""
    return round(part / total * 100)
