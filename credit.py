from validation import validate_positive_float

def calculate_credit(amount, rate, years):
    # Проверка данных
    if not validate_positive_float(amount):
        return "Ошибка: сумма неверна"
    if not validate_positive_float(rate):
        return "Ошибка: ставка неверна"
    if not validate_positive_float(years):
        return "Ошибка: срок неверен"

    # Расчет ежемесячного платежа
    month_rate = rate / 12 / 100
    months = years * 12
    payment = amount * (month_rate * (1 + month_rate) ** months) / ((1 + month_rate) ** months - 1)
    
    return round(payment, 2)