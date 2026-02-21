# Funções estoque do produto

def has_product_code(stock, code):
    return any(product["codigo"] == code for product in stock)


def add_product(stock, product):
    stock.append(product)


def calculate_total_items(stock):
    return sum(product["quantidade"] for product in stock)