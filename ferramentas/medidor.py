"""Medidor: as tabelas do README, conferidas contra o juiz.

    python ferramentas/medidor.py          ate 10^7 (uns 30 s)
    python ferramentas/medidor.py --tudo   ate 2 * 10^7 (uns 2 min)

Sai com codigo 1 se alguma conferencia NAO BATE.
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sorte import juiz  # noqa: E402
from sorte.medidas import (  # noqa: E402
    Varredura,
    contra_os_primos,
    da_sorte_e_primos,
    gemeos,
    goldbach,
    lacunas_recorde,
    quando_passa_dos_primos,
    restos,
)
from sorte.nucleo import sorte_ate  # noqa: E402

FALHAS = []


def confere(nome, ok):
    print('- %s: %s' % (nome, 'bate' if ok else 'NAO BATE'))
    if not ok:
        FALHAS.append(nome)


def pt(x):
    return format(x, ',').replace(',', '.')


def main():
    tudo = '--tudo' in sys.argv
    n = 2 * 10 ** 7 if tudo else 10 ** 7
    n_gold = 10 ** 7 if tudo else 10 ** 6
    t0 = time.time()

    print('## Conferencias')
    print()
    confere('crivo pela definicao ate 100.000',
            list(sorte_ate(10 ** 5)) == juiz.sorte_pela_definicao(10 ** 5))
    v = Varredura(n)
    confere('os 200.000 primeiros contra A000959',
            juiz.impressao(v.sorte[:200000]) == juiz.A000959 and v.sorte[199999] == juiz.ULTIMO_A000959)
    sp = da_sorte_e_primos(v)
    confere('os 10.000 primeiros da sorte e primos contra A031157', juiz.impressao(sp[:10000]) == juiz.A031157)
    confere('crivo dos primos contra divisao, ate 20.000',
            all(bool(v.primo[x]) == juiz.primo_por_divisao(x) for x in range(20001)))

    print()
    print('## Da sorte contra primos')
    print()
    cortes = [10 ** k for k in range(1, 9) if 10 ** k <= n]
    if n not in cortes:
        cortes.append(n)
    print('| ate | da sorte | primos | razao |')
    print('|---|---|---|---|')
    for c, l, p in contra_os_primos(v, cortes):
        print('| %s | %s | %s | %.4f |' % (pt(c), pt(l), pt(p), l / p))
    vezes, ultimo = quando_passa_dos_primos(v)
    print()
    print('x com tantos da sorte quanto primos ate x: %d, o ultimo em %s' % (vezes, pt(ultimo)))
    gl, gp = gemeos(v)
    print('pares que diferem de 2: %s da sorte, %s de primos' % (pt(gl), pt(gp)))
    print('da sorte e primos: %s' % pt(len(sp)))

    print()
    print('## Restos')
    print()
    r3 = restos(v, 3)
    print('modulo 3: %s' % ', '.join('%d -> %s' % (k, pt(r3[k])) for k in range(3)))
    r10 = restos(v, 10)
    print('ultimo algarismo: %s' % ', '.join('%d -> %s' % (k, pt(r10[k])) for k in range(10) if r10[k]))

    print()
    print('## Lacunas recorde')
    print()
    print('| numero | lacuna |')
    print('|---|---|')
    for x, g in lacunas_recorde(v):
        print('| %s | %d |' % (pt(x), g))

    print()
    print('## Goldbach da sorte ate %s' % pt(n_gold))
    print()
    rec, falha = goldbach(v, n_gold)
    print('primeiro par sem soma: %s' % (pt(falha) if falha else 'nenhum'))
    print()
    print('| par | menor parcela |')
    print('|---|---|')
    for m, l in rec[-8:]:
        print('| %s | %d |' % (pt(m), l))

    print()
    print('(%.1f s)' % (time.time() - t0))
    if FALHAS:
        print('NAO BATE: %s' % ', '.join(FALHAS))
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
