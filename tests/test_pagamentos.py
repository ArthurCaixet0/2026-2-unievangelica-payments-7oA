import pytest
from app.pagamentos import (
    calcular_desconto,
    aplicar_juros_atraso,
    validar_metodo_pagamento,
    processar_reembolso
)

def test_calcular_desconto():
    assert calcular_desconto(100, 10) == 90

def test_aplicar_juros_atraso():
    # Corrigido para 105.0 (1% ao dia sobre 100)
    assert aplicar_juros_atraso(100, 5) == 105.0
    assert aplicar_juros_atraso(100, 0) == 100.0

def test_validar_metodo_pagamento():
    assert validar_metodo_pagamento("pix") == True
    assert validar_metodo_pagamento("cartao_credito") == True
    assert validar_metodo_pagamento("cheque") == False

def test_processar_reembolso():
    # Se o reembolso é 150 de 200, sobra 50.0
    assert processar_reembolso(200.0, 150.0) == 50.0
    # Se o reembolso é total, sobra 0.0
    assert processar_reembolso(200.0, 200.0) == 0.0
    # Se o reembolso é maior que o pago, retorna -1 (erro)
    assert processar_reembolso(200.0, 201.0) == -1
