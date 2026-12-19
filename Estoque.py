import json
import uuid

# Dados do estoque em JSON
DADOS_ESTOQUE_JSON = ''' 
{
 "estoque": [
   { "codigoProduto": 101, "descricaoProduto": "Caneta Azul", "estoque": 150 },
   { "codigoProduto": 102, "descricaoProduto": "Caderno Universitário", "estoque": 75 },
   { "codigoProduto": 103, "descricaoProduto": "Borracha Branca", "estoque": 200 },
   { "codigoProduto": 104, "descricaoProduto": "Lápis Preto HB", "estoque": 320 },
   { "codigoProduto": 105, "descricaoProduto": "Marcador de Texto Amarelo", "estoque": 90 }
 ]
}
'''

# Carrega o estoque
estoque = json.loads(DADOS_ESTOQUE_JSON).get("estoque", [])


def exibir_estoque():
    print("\n--- Estoque Atual ---")
    for item in estoque:
        print(f"Código: {item['codigoProduto']} | "
              f"Descrição: {item['descricaoProduto']} | "
              f"Quantidade: {item['estoque']}")


def movimentar_estoque():
    try:
        codigo = int(input("Código do produto: "))
        quantidade = int(input("Quantidade (negativo = saída): "))
        descricao = input("Descrição da movimentação: ")
    except ValueError:
        print("Entrada inválida! Tente novamente.")
        return

    produto = next((p for p in estoque if p["codigoProduto"] == codigo), None)
    if not produto:
        print("Produto não encontrado!")
        return

    if quantidade == 0:
        print("Erro: Quantidade deve ser diferente de zero!")
        return

    # Bloqueia saída maior do que o estoque
    if quantidade < 0 and abs(quantidade) > produto["estoque"]:
        print("Erro: Estoque insuficiente para essa saída!")
        return

    # Atualiza o estoque
    produto["estoque"] += quantidade

    # Gera ID único
    id_mov = uuid.uuid4()
    print("\nMovimentação registrada com sucesso!")
    print(f"ID: {id_mov}")
    print(f"Descrição: {descricao}")
    print(f"Produto: {produto['descricaoProduto']}")
    print(f"Quantidade movimentada: {quantidade}")
    print(f"Estoque final: {produto['estoque']}")


def menu():
    while True:
        print("\n--- Menu ---")
        print("1. Exibir Estoque")
        print("2. Movimentar Estoque")
        print("3. Sair")

        opcao = input("Escolha uma opção: ")

        match opcao:
            case "1":
                exibir_estoque()
            case "2":
                movimentar_estoque()
            case "3":
                print("Encerrando o programa...")
                break
            case _:
                print("Opção inválida! Tente novamente.")


# Executa o menu principal
if __name__ == "__main__":
    menu()
