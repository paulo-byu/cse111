"""Verifique se as funções do calculando_raizes funcionam."""

from calculando_raizes import calcula_delta, verifica_quantidade_raizes, calcula_vertice, calcula_raizes
import pytest

def test_calcula_delta():
    """
    Verifica se a função calcula_delta funciona corretamente.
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
    """
    Verifica se a função verifica_quantidade_raizes funciona corretamente.
    Parâmetros: nenhum
    Retorno: nada
    """
    assert verifica_quantidade_raizes(1) == "A Equação tem 2 raízes reais diferentes."
    assert verifica_quantidade_raizes(0) == "A Equação tem uma raiz real ou uma raiz dupla."
    assert verifica_quantidade_raizes(-1) == "A Equação não tem raízes reais."

def test_calcula_vertice():
    """
    Verifica se a função calcula_vertice funciona corretamente.
    Parâmetros: nenhum
    Retorno: nada
    """
    assert calcula_vertice(1, 1, -5) == pytest.approx((2.5, -0.25))
    assert calcula_vertice(0, 1, -4) == pytest.approx((2.0, 0.0))
    assert calcula_vertice(-16, 1, 2) == pytest.approx((-1.0, 4.0))
    assert calcula_vertice(25, -2, 7) == pytest.approx((1.75, 3.125))
    assert calcula_vertice(16, 1, 0) == pytest.approx((0.0, -4.0))

def test_calcula_raizes():
    """
    Verifica se a função calcula_vertice funciona corretamente.
    Parâmetros: nenhum
    Retorno: nada
    """
    assert calcula_raizes(1, 1, -5) == pytest.approx((3.0, 2.0))
    assert calcula_raizes(0, 1, -4) == pytest.approx((2.0, 2.0))
    assert calcula_raizes(25, 2, 7) == pytest.approx((-0.5, -3.0))
    assert calcula_raizes(16, 1, 0) == pytest.approx((2.0, -2.0))
    assert calcula_raizes(25, -2, 7) == pytest.approx((0.5, 3.0))


pytest.main(["-v", "--tb=line", "-rN", __file__])