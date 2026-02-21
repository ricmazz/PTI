from product import create_product, validate_product_data
from stock import add_product, calculate_total_items, has_product_code


def validate_non_empty_text(prompt):
    return input(prompt).strip()


def validate_non_negative_float(prompt):
    while True:
        raw_value = input(prompt).strip().replace(",", ".")

        try:
            value = float(raw_value)
        except ValueError:
            print("Valor invalido. Digite um numero.")
            continue

        if value < 0:
            print("Valor nao pode ser negativo.")
            continue

        return value


def validate_non_negative_int(prompt):
    while True:
        raw_value = input(prompt).strip()

        try:
            value = int(raw_value)
        except ValueError:
            print("Valor invalido. Digite um numero inteiro.")
            continue

        if value < 0:
            print("Valor nao pode ser negativo.")
            continue

        return value


def register_product(stock):
    print("\n.: Cadastrar Produto :.")

    code = validate_non_empty_text("Codigo: ")
    if has_product_code(stock, code):
        print("Erro: ja existe produto com esse codigo.")
        return

    name = validate_non_empty_text("Nome: ")
    price = validate_non_negative_float("Preco: ")
    quantity = validate_non_negative_int("Quantidade: ")

    is_valid, message = validate_product_data(code, name, price, quantity)
    if not is_valid:
        print(f"Erro: {message}")
        return

    product = create_product(code, name, price, quantity)
    add_product(stock, product)
    print("Produto cadastrado com sucesso.")


def show_total_products(stock):
    total = calculate_total_items(stock)
    print(f"\nTotal de produtos em estoque: {total}")

def show_total_stock(stock):
    if not stock:
        print("\nEstoque vazio.")
        return

    print("\n=== Itens do Estoque ===")
    for product in stock:
        print(
            f"Codigo: {product['codigo']} | "
            f"Produto: {product['nome']} | "
            f"Preco: {product['preco']:.2f} | "
            f"Quantidade: {product['quantidade']}"
        )

    show_total_products(stock)


def print_menu():
    print("\n=== Controle de Estoque ===")
    print("1. Cadastrar Produto")
    print("2. Calcular o Total de Produtos em Estoque")
    print("3. Listar todos os Itens do Estoque")
    print("0. Sair")


def main():
    stock = []

    while True:
        print_menu()
        option = input("Escolha uma opcao: ").strip()

        if option == "1":
            register_product(stock)
        elif option == "2":
            show_total_products(stock)
        elif option == "3":
            show_total_stock(stock)
        elif option == "0":
            print("Encerrando programa.")
            break
        else:
            print("Opcao invalida. Tente novamente.")


if __name__ == "__main__":
    main()