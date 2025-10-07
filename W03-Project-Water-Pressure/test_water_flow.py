from pytest import approx
import pytest
from waterflow import water_column_height


def test_water_column_height():
    assert water_column_height(0.0, 0.0) == approx(0.0, abs=0.001)
    assert water_column_height(0.0, 10.0) == approx(7.5, abs=0.001)
    assert water_column_height(25.0, 0.0) == approx(25.0, abs=0.001)
    assert water_column_height(48.3, 12.8) == approx(57.9, abs=0.001)


from waterflow import pressure_gain_from_water_height

def test_pressure_gain_from_water_height():
    assert pressure_gain_from_water_height(0.0) == approx(0.000, abs=0.001)
    assert pressure_gain_from_water_height(30.2) == approx(295.628, abs=0.001)
    assert pressure_gain_from_water_height(50.0) == approx(489.450, abs=0.001)

from waterflow import pressure_loss_from_pipe   # importa la función

def test_pressure_loss_from_pipe():    
    cases = [
        (0.048692, 0.00, 0.018, 1.75, 0.000),
        (0.048692, 200.00, 0.000, 1.75, 0.000),
        (0.048692, 200.00, 0.018, 0.00, 0.000),
        (0.048692, 200.00, 0.018, 1.75, -113.008),
        (0.048692, 200.00, 0.018, 1.65, -100.462),
        (0.286870, 1000.00, 0.013, 1.65, -61.576),
        (0.286870, 1800.75, 0.013, 1.65, -110.884),
    ]

    for d, L, f, v, expected in cases:
        assert pressure_loss_from_pipe(d, L, f, v) == approx(expected, abs=0.001)

from waterflow import pressure_loss_from_fittings

def test_pressure_loss_from_fittings():
    casos = [
        (0.00, 3, 0.000),
        (1.65, 0, 0.000),
        (1.65, 2, -0.109),
        (1.75, 2, -0.122),
        (1.75, 5, -0.306),
    ]
    for v, n, esperado in casos:
        assert pressure_loss_from_fittings(v, n) == approx(esperado, abs=0.001)

from waterflow import reynolds_number

def test_reynolds_number():
    cases = [
        (0.048692, 0.00, 0),
        (0.048692, 1.65, 80069),
        (0.048692, 1.75, 84922),
        (0.286870, 1.65, 471729),
        (0.286870, 1.75, 500318),
    ]
    for d, v, esperado in cases:
        assert reynolds_number(d, v) == approx(esperado, abs=1)

from waterflow import pressure_loss_from_pipe_reduction

def test_pressure_loss_from_pipe_reduction():
    cases = [
        (0.28687, 0.00, 1, 0.048692, 0.000),
        (0.28687, 1.65, 471729, 0.048692, -163.744),
        (0.28687, 1.75, 500318, 0.048692, -184.182),
    ]
    for D, v, R, d, esperado in cases:
        assert pressure_loss_from_pipe_reduction(D, v, R, d) == approx(esperado, abs=0.001)


from waterflow import kpa_to_psi

def test_kpa_to_psi():
    assert kpa_to_psi(0.0) == approx(0.0, abs=0.001)
    assert kpa_to_psi(1.0) == approx(0.145, abs=0.001)
    assert kpa_to_psi(100.0) == approx(14.504, abs=0.001)
    assert kpa_to_psi(158.7) == approx(23.0, abs=0.1)  # ejemplo de la guía



# Call the main function that is part of pytest so that the
# computer will execute the test functions in this file.
pytest.main(["-v", "--tb=line", "-rN", __file__])