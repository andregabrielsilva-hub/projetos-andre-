# Listas corrigidas
itens_de_comida = ["pizza", "bolo", "salgado", "hambúrguer"]
itens_do_cardapio_de_bebidas = ["suco", "refrigerante", "água", "café"]
cardapio = {
    "Comidas": itens_de_comida,
    "Bebidas": itens_do_cardapio_de_bebidas
}

# Exibindo o cardápio formatado
for categoria, itens in cardapio.items():
    print(f"\n--- {categoria} ---")
    for i, item in enumerate(itens, start=1):
        print(f"{i}. {item.capitalize()}")
        item_desejado = "pizza"

if item_desejado in itens_de_comida:
    print(f"'{item_desejado.capitalize()}' é uma opção de comida.")
elif item_desejado in itens_do_cardapio_de_bebidas:
    print(f"'{item_desejado.capitalize()}' é uma opção de bebida.")
else:
    print("Item não encontrado no cardápio.")
    precos = {
    "pizza": 35.00,
    "bolo": 8.00,
    "salgado": 6.00,
    "hambúrguer": 22.00,
    "suco": 5.00,
    "refrigerante": 6.00,
    "água": 3.00,
    "café": 4.00
}

# Simulando uma comanda
comanda = ["pizza", "refrigerante", "café"]
total = sum(precos[item] for item in comanda)

print("=== COMANDA ===")
for item in comanda:
    print(f"- {item.capitalize()}: R$ {precos[item]:.2f}")
print(f"Total: R$ {total:.2f}")
def selecionar_item(categoria, lista):
    print(f"\nEscolha uma opção de {categoria}:")
    for idx, item in enumerate(lista, 1):
        print(f"{idx} - {item.capitalize()}")
    
    escolha = int(input("Digite o número desejado: ")) - 1
    return lista[escolha]

# Exemplo de execução
comida_escolhida = selecionar_item("comida", itens_de_comida)
bebida_escolhida = selecionar_item("bebida", itens_do_cardapio_de_bebidas)

print(f"\nPedido confirmado: {comida_escolhida.capitalize()} com {bebida_escolhida.capitalize()}.")