def calculate_discount(user_id: int, items: list[float]) -> float:
    if user_id <= 0:
        raise ValueError("Invalid user ID")
    if not items:
        return 0.0
    total = sum(items)
    if total == 0:
        return 0.0
    if user_id < 1000:
        return total * 0.05
    else:
        return total * 0.10
