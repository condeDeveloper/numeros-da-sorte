from sorte.nucleo import contagens, marcas, menor_parcela, primos_ate, sorte_ate


def test_primeiros():
    assert list(sorte_ate(100)) == [1, 3, 7, 9, 13, 15, 21, 25, 31, 33, 37, 43, 49, 51, 63, 67, 69, 73, 75, 79,
                                    87, 93, 99]


def test_bordas():
    assert list(sorte_ate(0)) == []
    assert list(sorte_ate(1)) == [1]
    assert list(sorte_ate(2)) == [1]
    assert list(sorte_ate(3)) == [1, 3]


def test_crivo_e_estavel_no_corte():
    a = sorte_ate(10 ** 5)
    for n in (999, 1000, 4321, 50000):
        assert list(sorte_ate(n)) == [x for x in a if x <= n]


def test_contagens():
    a = sorte_ate(1000)
    assert contagens(a, [10, 100, 1000]) == [(10, 4), (100, 23), (1000, 153)]


def test_primos():
    p = primos_ate(30)
    assert [i for i in range(31) if p[i]] == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


def test_menor_parcela_pequena():
    a = sorte_ate(200)
    m = marcas(a, 200)
    rec, falha = menor_parcela(m, a, 200)
    assert falha is None
    assert rec[0] == (2, 1)
