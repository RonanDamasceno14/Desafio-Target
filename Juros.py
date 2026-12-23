from datetime import datetime
from math import isfinite

def calcular_juros(valor, data_vencimento):
    if not isfinite(valor) or valor < 0:
        return None, "❌ Valor inválido! Informe um número finito e não negativo."

    try:
        # Converter a data de vencimento para datetime
        data_vencimento = datetime.strptime(data_vencimento, "%d/%m/%Y")
    except ValueError:
        return None, "❌ Data inválida! Use o formato dd/mm/aaaa."

    # Calcular a diferença de dias entre a data de vencimento e a data atual
    data_atual = datetime.now()
    dias_atraso = (data_atual - data_vencimento).days

    # Verificar se a data de vencimento é futura
    if dias_atraso < 0:
        return 0, "A data de vencimento ainda não chegou."

    # Calcular o valor dos juros
    multa_diaria = 0.025  # 2,5% ao dia
    juros = valor * multa_diaria * dias_atraso
    if not isfinite(juros):
        return None, "❌ Resultado fora do limite numérico."

    return juros, f"Juros calculados com base em {dias_atraso} dias de atraso."


def main():
    try:
        valor = float(input("Informe o valor: R$ "))
    except ValueError:
        print("❌ Valor inválido! Digite apenas números.")
        return

    data_vencimento = input("Informe a data de vencimento (dd/mm/aaaa): ")

    juros, mensagem = calcular_juros(valor, data_vencimento)

    if juros is None:  # Entrada ou resultado inválido
        print(mensagem)
        return

    print(f"\nValor: R$ {valor:.2f}")
    print(f"Data de vencimento: {data_vencimento}")
    print(f"Juros: R$ {juros:.2f}")
    print(mensagem)


if __name__ == "__main__":
    main()