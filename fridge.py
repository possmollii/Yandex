from datetime import datetime
from decimal import Decimal

# Константа для формата даты
DATE_FORMAT = '%Y-%m-%d'

goods = {}

def add(items, title, amount, expiration_date=None):
    """
    Добавляет продукт в словарь items.
    
    Параметры:
    - items: словарь с продуктами
    - title: название продукта (строка)
    - amount: количество продукта (Decimal)
    - expiration_date: срок годности в формате 'YYYY-MM-DD' (строка) или None
    """

    if expiration_date is not None:
        date_norm = datetime.strptime(expiration_date, DATE_FORMAT).date()

    else:
        date_norm = None

    new_prod = {
        'amount': amount,
        'expiration_date': date_norm
    }

    if title in items:
        items[title].append(new_prod)
    else:
        items[title] = [new_prod]



def add_by_note(items, note):
    """
    Добавляет продукты из текстовой записи в формате:
    'Название продукта количество дата' или 'Название продукта количество'
    
    Параметры:
    - items: словарь с продуктами
    - note: строка с описанием продукта (# <название> <количество> <срок годности>
    Яйца 4 2023-07-15 )
    """
    note_s = note.split(' ')
    if '-' in note_s[-1]:
        date_norm = note_s[-1]
        kol_vo = Decimal(note_s[-2])
        sklei = note_s[:-2]
        name = ' '.join(sklei)
    else:
        date_norm = None
        kol_vo = Decimal(note_s[-1])
        sklei = note_s[:-1]
        name = ' '.join(sklei)
    
    add(items, name, kol_vo, date_norm)



def find(items, needle):
    """
    Ищет продукты, название которых содержит поисковый запрос (без учёта регистра).
    
    Параметры:
    - items: словарь с продуктами
    - needle: поисковый запрос (строка)
    
    Возвращает:
    - список названий найденных продуктов
    """
    keys = list(items.keys())
    prod_find = []
    low_needle = needle.lower()
    for i in keys:
        low_i = i.lower()
        if low_needle in low_i:
            prod_find.append(i)

    return prod_find



def amount(items, needle):
    """
    Подсчитывает общее количество продуктов, подходящих под поисковый запрос.
    
    Параметры:
    - items: словарь с продуктами
    - needle: поисковый запрос (строка)
    
    Возвращает:
    - общее количество типа Decimal
    """
    total = Decimal('0')
    found_names = find(items, needle)
    for name in found_names:
        for batch in items[name]:
            total += batch['amount']
    return total

add(goods, 'Пельмени Универсальные', Decimal('2'), '2023-10-28')
add(goods, 'Пельмени Универсальные', Decimal('5'), '2023-10-29')
add(goods, 'Вода', Decimal('2.5'))
add_by_note(goods, 'Яйца 4 2023-07-15')
print(find(goods, 'ль'))
print(amount(goods, 'пельмени'))
print(goods)