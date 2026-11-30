"""Linha de comando.

    python -m sorte                os numeros da sorte ate 300
    python -m sorte 1000000        quantos ate n, contra os primos
    python -m sorte passos 60      o crivo passo a passo, ate n
"""

import sys

from .nucleo import primos_ate, sorte_ate


def passos(n):
    lista = list(range(1, n + 1, 2))
    print('impares: %s' % ' '.join(map(str, lista)))
    i = 1
    while i < len(lista):
        k = lista[i]
        if k > len(lista):
            break
        apagados = lista[k - 1::k]
        del lista[k - 1::k]
        print('apaga a cada %d: sai %s' % (k, ' '.join(map(str, apagados))))
        i += 1
    print('da sorte: %s' % ' '.join(map(str, lista)))


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print(' '.join(map(str, sorte_ate(300))))
    elif args[0] == 'passos':
        passos(int(args[1]) if len(args) > 1 else 60)
    else:
        n = int(args[0])
        s = sorte_ate(n)
        p = primos_ate(n)
        print('ate %d: %d da sorte, %d primos' % (n, len(s), sum(p)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
