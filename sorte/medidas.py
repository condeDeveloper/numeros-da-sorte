"""As medidas do README. Cada funcao devolve numeros; o medidor so imprime."""

from collections import Counter

from .nucleo import contagens, marcas, menor_parcela, primos_ate, sorte_ate


class Varredura:
    """Os numeros da sorte e os primos ate n, calculados uma vez."""

    def __init__(self, n):
        self.n = n
        self.sorte = sorte_ate(n)
        self.marca = marcas(self.sorte, n)
        self.primo = primos_ate(n)


def contra_os_primos(v, cortes):
    """[(corte, da sorte, primos)]."""
    pi = []
    c = 0
    j = 0
    for x in range(v.n + 1):
        c += v.primo[x]
        if j < len(cortes) and x == cortes[j]:
            pi.append(c)
            j += 1
    return [(corte, l, p) for (corte, l), p in zip(contagens(v.sorte, cortes), pi)]


def quando_passa_dos_primos(v):
    """(quantos x tem L(x) >= pi(x), o ultimo desses x)."""
    cl = cp = 0
    vezes = 0
    ultimo = None
    for x in range(1, v.n + 1):
        cl += v.marca[x]
        cp += v.primo[x]
        if cl >= cp:
            vezes += 1
            ultimo = x
    return vezes, ultimo


def da_sorte_e_primos(v):
    return [x for x in v.sorte if v.primo[x]]


def gemeos(v):
    """(pares da sorte que diferem de 2, pares de primos que diferem de 2)."""
    s = v.sorte
    gl = sum(1 for i in range(len(s) - 1) if s[i + 1] - s[i] == 2)
    gp = sum(1 for x in range(3, v.n - 1, 2) if v.primo[x] and v.primo[x + 2])
    return gl, gp


def restos(v, m):
    """Counter dos restos modulo m."""
    return Counter(x % m for x in v.sorte)


def lacunas_recorde(v):
    """[(numero, lacuna ate o proximo)] cada vez que a lacuna bate recorde."""
    s = v.sorte
    out = []
    melhor = 0
    for i in range(len(s) - 1):
        g = s[i + 1] - s[i]
        if g > melhor:
            melhor = g
            out.append((s[i], g))
    return out


def goldbach(v, n):
    """Todo par de 2 a n e soma de dois da sorte? (recordes da menor parcela, falha)."""
    return menor_parcela(v.marca, v.sorte, n)
