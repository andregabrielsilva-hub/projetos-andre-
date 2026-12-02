# Tabela de preços (Dicionário)
cardapio = {
    "pizza": 10.00,
    "suco": 5.00,
    "refrigerante": 7.00,
    "bolo": 8.00
}

# Itens selecionados pelo cliente
comanda = ["pizza", "suco", "refrigerante", "bolo"]

# Cálculo do valor total
total = 0.0

print("=== TABELA DE PREÇOS ===")
for produto, preco in cardapio.items():
    print(f"{produto.capitalize():<12} R$ {preco:.2f}")

print("\n=== RESUMO DO PEDIDO ===")
for item in comanda:
    if item in cardapio:
        preco_item = cardapio[item]
        total += preco_item
        print(f"- {item.capitalize():<10} R$ {preco_item:.2f}")

print("-" * 24)
print(f"Valor total: R$ {total:.2f}")
# Tabela de preços do cardápio
precos = {
    "pizza": 10.00,
    "suco": 5.00,
    "refrigerante": 7.00,
    "bolo": 8.00
}

# Lista dos itens a serem somados
itens = ["pizza", "suco", "refrigerante", "bolo"]

nota_final = 0.0

# Laço com a variável de controle 'i'
for i in range(4):
    item = itens[i]
    preco = precos[item]
    nota_final += preco
    
    print(f"Item {i + 1} ({item.capitalize()}): R$ {preco:.2f}")

print("-" * 25)
print(f"Valor total: R$ {nota_final:.2f}")