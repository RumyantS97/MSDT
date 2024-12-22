import csv
import re
import json
import hashlib
from typing import List

PATTERNS = {
    "telephone": "^\\+7\\-\\(\\d{3}\\)\\-\\d{3}\\-\\d{2}\\-\\d{2}$",
	"height": "^[0-2]\\.\\d{2}$",
	"snils": "^\\d{11}$",
	"identifier": "^\\d{2}\\-\\d{2}/\\d{2}$",
	"occupation": "[a-zA-Zа-яА-ЯёЁ -]+",
	"longitude": "^\\-?(180|1[0-7][0-9]|\\d{1,2})\\.\\d+$",
	"blood_type": "^(O|A|B|AB)[\\+\u2212]$",
	"issn": "^\\d{4}\\-\\d{4}$",
	"locale_code": "^[a-z]{2,3}(-[a-z]{2})?$",
	"date": "^(19|20)\\d{2}-(0[1-9]|1[0-2])-(0[1-9]|[12]\\d|3[01])$"                          
}

def is_valid(row: dict) -> bool:
    """
    Проверяет, соответствует ли строка всем заданным паттернам.

    :param row: строка из файла, представлена как словарь
    :return: True, если все поля соответствуют своим шаблонам; иначе False
    """
    for field, pattern in PATTERNS.items():
        if not re.match(pattern, row[field]):
            return False
    return True

def main(variant: int):
    invalid_rows = []
    invalid_row_numbers = []

    with open(f'{variant}.csv', newline='', encoding='utf-16') as csvfile:
        reader = csv.DictReader(csvfile, delimiter=';')
        for row_number, row in enumerate(reader, start=2):  
            if not is_valid(row):
                invalid_rows.append(row)
                invalid_row_numbers.append(row_number - 2)
    print(len(invalid_row_numbers))
    return invalid_row_numbers