# Cardápio atualizado
cardapio_comidas = ["pastel", "pizza", "coxinha"]
cardapio_bebidas = ["suco", "água", "café"]  # Refrigerante não está no cardápio

# Pedido que o cliente deseja fazer
pedido_cliente = ["pastel", "pizza", "coxinha", "refrigerante"]

# Processando o pedido
itens_aceitos = []
itens_indisponiveis = []

cardapio_total = cardapio_comidas + cardapio_bebidas

for item in pedido_cliente:
    if item in cardapio_total:
        itens_aceitos.append(item)
    else:
        itens_indisponiveis.append(item)

# Exibindo o resultado
print("=== RESUMO DO PEDIDO ===")
print(f"Itens confirmados: {', '.join(itens_aceitos)}")

if itens_indisponiveis:
    print(f"Ops! Os seguintes itens não estão no cardápio: {', '.join(itens_indisponiveis)}")
    cardapio = {"pastel", "pizza", "coxinha", "suco", "água", "café"}
desejos = {"pastel", "pizza", "coxinha", "refrigerante"}

# Itens que o cliente quer, mas NÃO estão no cardápio
nao_temos = desejos - cardapio

# Itens que o cliente quer e QUE TEMOS no cardápio
podemos_servir = desejos & cardapio

print(f"Podemos servir: {podemos_servir}")
print(f"Não temos no momento: {nao_temos}")
item_pedido = "refrigerante"

if item_pedido not in cardapio_bebidas:
    print(f"Desculpe, não temos '{item_pedido}'.")
    print(f"Nossas opções de bebida hoje são: {', '.join(cardapio_bebidas)}.")
    # Lista inicial
lista_nomes = ['joao', 'laura', 'isabela', 'luana', 'guilherme', 'gabriel', 'maria']

# 1. Adiciona "joao" ao final da lista
lista_nomes.append("joao")

# 2. Remove a PRIMEIRA ocorrência de "joao" que encontrar
lista_nomes.remove("joao")

# 3. Insere "joao" na posição 0 (início da lista)
lista_nomes.insert(0, "joao")

# 4. Remove e retorna o item do índice 1 (que agora é 'laura')
lista_nomes.pop(1)

# 5. Exibe a lista final
print(lista_nomes)
['joao', 'isabela', 'luana', 'guilherme', 'gabriel', 'maria', 'joao']