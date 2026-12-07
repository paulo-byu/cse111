"""Verifique se as funções do calculando_raizes funcionam."""

from calculando_raizes import calcula_delta, verifica_quantidade_raizes, calcula_vertice, calcula_raizes
import pytest




def test_calcula_delta():
    """Verifique se a função calcula_delta funciona corretamente.
    Parâmetros: nenhum
    Retorno: nada
    """
    assert calcula_delta(1, -5, 6) == pytest.approx(1)
    assert calcula_delta(1, -4, 4) == pytest.approx(0)
    assert calcula_delta(1, 2, 5) == pytest.approx(-16)
    assert calcula_delta(2, 7, 3) == pytest.approx(25)
    assert calcula_delta(1, 0, -4) == pytest.approx(16)
    assert calcula_delta(1, 4, 0) == pytest.approx(16)
    assert calcula_delta(0.5, 3, 2) == pytest.approx(5)

def test_verifica_quantidade_raizes():
    """Verifique se a função verifica_quantidade_raizes funciona corretamente.
    Parâmetros: nenhum
    Retorno: nada
    """
    assert verifica_quantidade_raizes(1) == "A Equação tem 2 raízes reais diferentes."
    assert verifica_quantidade_raizes(0) == "A Equação tem uma raiz real ou uma raiz dupla."
    assert verifica_quantidade_raizes(-1) == "A Equação não tem raízes reais."














pytest.main(["-v", "--tb=line", "-rN", __file__])