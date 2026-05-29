from app import calcular_iva, calcular_total

def test_calcular_iva():
    assert calcular_iva(100) == 15
    assert calcular_iva(0) == 0
    assert calcular_iva(-10) == 0

def test_calcular_total():
    assert calcular_total(100) == 115