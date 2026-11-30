"""Os numeros do README, presos. Se o codigo mudar e o numero mudar, quebra aqui."""

import pytest

from sorte.medidas import (
    Varredura,
    contra_os_primos,
    da_sorte_e_primos,
    gemeos,
    goldbach,
    lacunas_recorde,
    quando_passa_dos_primos,
    restos,
)


@pytest.fixture(scope='module')
def v():
    return Varredura(10 ** 7)


def test_contra_os_primos(v):
    assert contra_os_primos(v, [10 ** k for k in range(1, 8)]) == [
        (10, 4, 4),
        (100, 23, 25),
        (1000, 153, 168),
        (10000, 1118, 1229),
        (100000, 8772, 9592),
        (1000000, 71918, 78498),
        (10000000, 609237, 664579),
    ]


def test_so_ate_16_a_sorte_empata(v):
    assert quando_passa_dos_primos(v) == (8, 16)


def test_gemeos_e_primos(v):
    assert gemeos(v) == (55548, 58980)
    assert len(da_sorte_e_primos(v)) == 62446


def test_nunca_resto_2_por_3(v):
    r = restos(v, 3)
    assert (r[0], r[1], r[2]) == (305057, 304180, 0)
    r = restos(v, 10)
    assert [r[k] for k in (1, 3, 5, 7, 9)] == [121583, 122907, 121268, 122381, 121098]
    assert sum(r[k] for k in (0, 2, 4, 6, 8)) == 0


def test_lacunas(v):
    lr = lacunas_recorde(v)
    assert len(lr) == 19
    assert lr[-1] == (8825911, 182)
    assert lr[:6] == [(1, 2), (3, 4), (15, 6), (51, 12), (171, 18), (745, 24)]


def test_goldbach_ate_um_milhao(v):
    rec, falha = goldbach(v, 10 ** 6)
    assert falha is None
    assert rec[-1] == (442932, 699)
    assert len(rec) >= 8
