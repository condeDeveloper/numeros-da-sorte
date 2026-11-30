from sorte import juiz
from sorte.medidas import Varredura, da_sorte_e_primos
from sorte.nucleo import sorte_ate


def test_definicao_ate_cem_mil():
    assert list(sorte_ate(10 ** 5)) == juiz.sorte_pela_definicao(10 ** 5)


def test_oeis():
    v = Varredura(juiz.ULTIMO_A000959)
    assert juiz.impressao(v.sorte[:200000]) == juiz.A000959
    assert v.sorte[199999] == juiz.ULTIMO_A000959
    assert len(v.sorte) == 200000
    assert juiz.impressao(da_sorte_e_primos(v)[:10000]) == juiz.A031157


def test_impressao_pega_a_troca():
    a = list(sorte_ate(juiz.ULTIMO_A000959))
    a[123456] += 2
    assert juiz.impressao(a) != juiz.A000959


def test_primo_por_divisao():
    assert [x for x in range(30) if juiz.primo_por_divisao(x)] == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


def test_definicao_sem_atalho_tambem_para():
    assert juiz.sorte_pela_definicao(1) == [1]
    assert juiz.sorte_pela_definicao(10) == [1, 3, 7, 9]
