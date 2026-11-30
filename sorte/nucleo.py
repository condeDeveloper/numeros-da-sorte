"""Os numeros da sorte de Ulam, pelo crivo que apaga posicoes.

Comeca com os impares 1, 3, 5, 7, 9, ... O segundo numero da lista e 3: apaga-se
todo terceiro numero (5, 11, 17, ...). O terceiro numero que sobrou e 7: apaga-se
todo setimo da lista que sobrou. E assim por diante, sempre com o proximo
sobrevivente. O que nunca e apagado e numero da sorte.

A diferenca para o crivo de Eratostenes e que ele apaga POSICOES, nao multiplos.
Por isso nao da para riscar uma tabela de 0 a N: a lista encolhe a cada passo,
e a posicao de cada numero muda. Aqui a lista e um array de inteiros e cada
passo e um `del lista[k-1::k]`, que o Python faz em C.
"""

from array import array


def sorte_ate(n):
    """Os numeros da sorte <= n, num array."""
    if n < 1:
        return array('i')
    lista = array('i', range(1, n + 1, 2))
    i = 1
    while i < len(lista):
        k = lista[i]
        if k > len(lista):
            break
        del lista[k - 1::k]
        i += 1
    return lista


def marcas(lista, n):
    """bytearray com 1 nas posicoes que estao na lista (ate n)."""
    m = bytearray(n + 1)
    for x in lista:
        m[x] = 1
    return m


def primos_ate(n):
    crivo = bytearray([1]) * (n + 1)
    crivo[0:2] = b'\x00\x00'
    i = 2
    while i * i <= n:
        if crivo[i]:
            crivo[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
        i += 1
    return crivo


def contagens(lista, cortes):
    """[(corte, quantos <= corte)] para cortes crescentes."""
    out = []
    j = 0
    for c in cortes:
        while j < len(lista) and lista[j] <= c:
            j += 1
        out.append((c, j))
    return out


def menor_parcela(marca, lista, n):
    """Para cada par 2 <= m <= n, a menor parcela da sorte l com m - l da sorte.

    Devolve (recordes [(m, l)], primeiro par sem soma ou None)."""
    recordes = []
    melhor = 0
    for m in range(2, n + 1, 2):
        achou = 0
        for l in lista:
            if 2 * l > m:
                break
            if marca[m - l]:
                achou = l
                break
        if not achou:
            return recordes, m
        if achou > melhor:
            melhor = achou
            recordes.append((m, achou))
    return recordes, None
