from gastos import total_por_categoria


def test_total_por_categoria():
    gastos = [
        {"categoria": "transporte", "valor": "10.50"},
        {"categoria": "transporte", "valor": "4.50"},
        {"categoria": "alimentacao", "valor": "25.00"},
    ]
    totais = total_por_categoria(gastos)
    assert totais["transporte"] == 15.00
    assert totais["alimentacao"] == 25.00
