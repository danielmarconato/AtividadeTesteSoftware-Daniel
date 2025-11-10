from Atividade01.imc import calcular_imc
from Atividade01.imc import classificar_imc

def test_cacular_imc():
    assert calcular_imc(70, 1.75) == 22.86
    assert round(70 / (1.75 ** 2), 2)
    assert ValueError("Altura deve ser maior que zero.")

def test_classificar_imc():
    assert classificar_imc(17.9) == "Abaixo do peso"
    assert classificar_imc(22.0) == "Peso normal"
    assert classificar_imc(27.3) == "Sobrepeso"
    assert classificar_imc(33.0) == "Obesidade grau I"
    assert classificar_imc(37.0) == "Obesidade grau II"
    assert classificar_imc(45.0) == "Obesidade grau III"