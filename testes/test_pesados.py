"""A varredura ate 2 * 10^7 e o Goldbach ate 10^7, rodados uma vez no job das tabelas.

    pytest -m pesado
"""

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

pytestmark = pytest.mark.pesado


def test_ate_vinte_milhoes():
    v = Varredura(2 * 10 ** 7)
    assert contra_os_primos(v, [2 * 10 ** 7]) == [(20000000, 1164978, 1270607)]
    assert quando_passa_dos_primos(v) == (8, 16)
    assert gemeos(v) == (101451, 107407)
    assert len(da_sorte_e_primos(v)) == 113747
    r = restos(v, 3)
    assert (r[0], r[1], r[2]) == (583392, 581586, 0)
    r = restos(v, 10)
    assert [r[k] for k in (1, 3, 5, 7, 9)] == [232155, 235161, 231210, 234602, 231850]
    lr = lacunas_recorde(v)
    assert len(lr) == 19 and lr[-1] == (8825911, 182)
    rec, falha = goldbach(v, 10 ** 7)
    assert falha is None
    assert rec[-1] == (8680044, 1101)
