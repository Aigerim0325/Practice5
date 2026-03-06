import re
item_block = re.compile(
    r'(?m)^\s*(\d+)\.\s*\n'
    r'(.+?)\n'
    r'(\d+[.,]\d{3})\s*x\s*'
    r'(\d{1,3}(?: \d{3})*,\d{2})\n'
    r'(\d{1,3}(?: \d{3})*,\d{2})\n'
    r'Стоимость',
    re.DOTALL
)

DATETIME_RE = re.compile(r'Время:\s*(\d{2}\.\d{2}\.\d{4})\s+(\d{2}:\d{2}:\d{2})')
PAYMENT_RE = re.compile(r'(Банковская карта|Наличные|Карта|Оплата картой)\s*:?', re.IGNORECASE)
TOTAL_RE = re.compile(r'ИТОГО:\s*(\d{1,3}(?: \d{3})*,\d{2})')