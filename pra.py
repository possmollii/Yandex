def pay_bills(month, bills):
    if month % 3 == 0:
        result = bills.copy()
        result.pop(0)
        result.pop(-1)
        return result
    else:
        return [bills[0],bills[-1]]
    # Ваш код здесь


# Вызов функции:
print(pay_bills(2, ['Интернет', 'Коммуналка', 'Телефон', 'Утюг', 'Страховка']))