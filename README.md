# Sistema de Controle de Estoque (Python)

Projeto desenvolvido em Python para controle simples de estoque em modo console para o PTI da Disciplina de Práticas de Programação do Senac EAD.

## Objetivo
Permitir o cadastro e a consulta de produtos em memória durante a execução do programa.

## Funcionalidades
- Cadastrar produto com:
  - `codigo`
  - `nome`
  - `preco`
  - `quantidade`
- Impedir cadastro com código duplicado.
- Validar campos numéricos para não aceitar valores negativos.
- Calcular o total de itens em estoque (soma das quantidades).
- Listar todos os itens cadastrados no estoque.

## Estrutura do Projeto
- `main.py`: menu interativo e fluxo principal.
- `product.py`: criação e validação de produtos.
- `stock.py`: operações de estoque (adicionar, buscar, somar e listar).

## Requisitos
- Python 3.8+ instalado.

## Como Executar
No terminal, dentro da pasta do projeto:

```bash
python3 main.py
```

## Menu do Sistema
Ao iniciar, o programa exibe:

1. Cadastrar Produto  
2. Calcular o Total de Produtos em Estoque  
3. Listar todos os Itens do Estoque  
0. Sair

## Exemplo Rápido de Uso
1. Escolha `1` para cadastrar um produto.
2. Informe código, nome, preço e quantidade.
3. Escolha `2` para ver o total de itens em estoque.
4. Escolha `3` para listar os produtos cadastrados.
5. Escolha `0` para encerrar.

## Observações
- Os dados ficam salvos somente em memória.
- Ao fechar o programa, o estoque é perdido.

## Autor
- Ricardo Augusto Mazzarioli Ribeiro Nunes