# Exercício 1
from typing import List
def filtra_pares(lista: List[int]) -> List[int]:
    """
    Filtra os elementos pares de uma lista
    :param lista: lista numérica
    :return: uma nova lista contento apenas os números
    pares da original
    """
    # pares = []
    # for n in lista:
    #     if n % 2 == 0:
    #         pares.append(n)
    #     else: pass
    # return pares
    return [n for n in lista if n % 2 == 0]

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]

pares = filtra_pares(numeros)
print(pares)

# Exercício 2

def decompoe_numero(numero: int) -> str:
    """
    Recebe um número e decompões em centenas,
    dezenas e unidades.
    :param numero: número que será decomposto (até 999)
    :return: returna a decomposição do número como string.
    """
    centenas = numero // 100
    dezenas = numero % 100 // 10
    unidades = numero % 100 % 10
    return (f"{centenas} centenas\n"
            f"{dezenas} dezenas\n"
            f"{unidades} unidades")

print(decompoe_numero(921))
print(decompoe_numero(326))
print(decompoe_numero(543))