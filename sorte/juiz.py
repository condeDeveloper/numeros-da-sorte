"""O juiz: o crivo escrito de novo pela definicao, e a OEIS.

1. `sorte_pela_definicao`: a lista e refeita do zero a cada passo, guardando so
   quem NAO esta numa posicao multipla de k (contando de 1). Nao usa `del` com
   passo, nem array, nem o atalho de parar quando k passa do tamanho: para
   no primeiro passo que nao apaga ninguem. Serve ate uns 10^5.
2. `primo_por_divisao`: primalidade por divisao, para conferir o crivo dos primos.
3. Os b-files da OEIS, guardados como impressao digital
   (quantos termos, soma e hash polinomial modulo 2^61 - 1):
   - A000959, os 200.000 primeiros numeros da sorte (o ultimo e 3.022.281);
   - A031157, os 10.000 primeiros que sao da sorte e primos (o ultimo e 1.191.163).
"""

MOD = (1 << 61) - 1

A000959 = (200000, 290436504308, 257552842421694969)
A031157 = (10000, 5403564942, 603822549227498253)
ULTIMO_A000959 = 3022281


def impressao(valores):
    h = 0
    s = 0
    n = 0
    for x in valores:
        h = (h * 1000003 + x) % MOD
        s = (s + x) % MOD
        n += 1
    return n, s, h


def sorte_pela_definicao(n):
    lista = [x for x in range(1, n + 1) if x % 2 == 1]
    passo = 1
    while passo < len(lista):
        k = lista[passo]
        nova = [x for posicao, x in enumerate(lista, 1) if posicao % k != 0]
        if len(nova) == len(lista):
            break
        lista = nova
        passo += 1
    return lista


def primo_por_divisao(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True
