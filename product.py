# Funcoes relacionadas ao produto.

def create_product(code, name, price, quantity):
    return {
        "codigo": code,
        "nome": name,
        "preco": price,
        "quantidade": quantity,
    }


def validate_product_data(code, name, price, quantity):
    if not code.strip():
        return False, "Codigo nao pode ser vazio."

    if not name.strip():
        return False, "Nome nao pode ser vazio."

    if price < 0:
        return False, "Preco nao pode ser negativo."

    if quantity < 0:
        return False, "Quantidade nao pode ser negativa."

    return True, ""
