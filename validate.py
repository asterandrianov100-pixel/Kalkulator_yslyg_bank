def validate_positive_float(value):
    """Проверяет, что число положительное"""
    # TODO: Реализовать позже разработчиком В
    # Рекомендация: Выбрасывать исключение при ошибке
    if not isinstance(value, (int, float)):
        raise TypeError("Value must be a number")
    if value <= 0:
        raise ValueError("Value must be positive")
    return True

def validate_percentage(value):
    """Проверяет, что число в диапазоне 0-100"""
    # TODO: Реализовать позже
    return True # Заглушка