# Desafio Target — exercícios de Python

Exercícios de lógica de programação com situações simuladas de vendas, estoque e manipulação de datas. Não é uma aplicação comercial nem um sistema financeiro.

| Arquivo | Objetivo |
|---|---|
| [Comissao.py](Comissao.py) | Calcular comissões por faixa de valor e agrupar resultados por vendedor. |
| [Estoque.py](Estoque.py) | Consultar e movimentar estoque em memória, validando entradas e saídas. |
| [Juros.py](Juros.py) | Exercitar datas e cálculo de juros com uma taxa fictícia do enunciado. Não representa orientação financeira. |

## Execução

Requisito: Python 3.10 ou superior. Os scripts usam apenas a biblioteca padrão.

```bash
python Comissao.py
python Estoque.py
python Juros.py
```

Os exercícios de estoque e datas solicitam entrada no terminal. O estoque não persiste após o encerramento. Movimentações de quantidade zero ou saídas acima do saldo são rejeitadas.

## Testes

Na raiz do repositório, execute:

```bash
python -m unittest discover -s tests -v
```

Os testes verificam movimentações de estoque válidas e inválidas, os limites das faixas de comissão e a execução dos scripts sem efeitos de saída durante a importação.

[LinkedIn — Ronan Damasceno](https://www.linkedin.com/in/ronandamasceno14/)
