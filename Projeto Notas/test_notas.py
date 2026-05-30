"""
Testes para o Sistema de Gerenciamento de Notas
"""
import pytest
from notas import SistemaNotas


# --- Testes: cadastrar_nota ---

def test_cadastrar_nota_valida():
    """Testa o cadastro de uma nota válida"""
    # ARRANGE
    sistema = SistemaNotas()

    # ACT
    sistema.cadastrar_nota(8)

    # ASSERT
    assert 8 in sistema.notas


def test_cadastrar_nota_zero():
    """Testa o cadastro da nota zero (válida)"""
    # ARRANGE
    sistema = SistemaNotas()

    # ACT
    sistema.cadastrar_nota(0)

    # ASSERT
    assert 0 in sistema.notas


def test_cadastrar_nota_invalida_acima_de_10():
    """Testa que nota acima de 10 lança erro"""
    # ARRANGE
    sistema = SistemaNotas()

    # ACT / ASSERT
    with pytest.raises(ValueError):
        sistema.cadastrar_nota(11)


def test_cadastrar_nota_invalida_negativa():
    """Testa que nota negativa lança erro"""
    # ARRANGE
    sistema = SistemaNotas()

    # ACT / ASSERT
    with pytest.raises(ValueError):
        sistema.cadastrar_nota(-1)


def test_cadastrar_nota_invalida_tipo_string():
    """Testa que nota do tipo string lança erro"""
    # ARRANGE
    sistema = SistemaNotas()

    # ACT / ASSERT
    with pytest.raises(ValueError):
        sistema.cadastrar_nota("oito")


# --- Testes: calcular_media ---

def test_calcular_media_correta():
    """Testa o cálculo correto da média"""
    # ARRANGE
    sistema = SistemaNotas()
    sistema.cadastrar_nota(6)
    sistema.cadastrar_nota(8)

    # ACT
    media = sistema.calcular_media()

    # ASSERT
    assert media == 7.0


def test_calcular_media_sem_notas():
    """Testa que calcular média sem notas lança erro"""
    # ARRANGE
    sistema = SistemaNotas()

    # ACT / ASSERT
    with pytest.raises(ValueError):
        sistema.calcular_media()


def test_calcular_media_nota_unica():
    """Testa a média com uma única nota"""
    # ARRANGE
    sistema = SistemaNotas()
    sistema.cadastrar_nota(9)

    # ACT
    media = sistema.calcular_media()

    # ASSERT
    assert media == 9.0


# --- Testes: verificar_situacao ---

def test_situacao_aprovado():
    """Testa que média >= 7 resulta em Aprovado"""
    # ARRANGE
    sistema = SistemaNotas()
    sistema.cadastrar_nota(7)
    sistema.cadastrar_nota(8)

    # ACT
    situacao = sistema.verificar_situacao()

    # ASSERT
    assert situacao == "Aprovado"


def test_situacao_recuperacao():
    """Testa que média entre 5 e 6.9 resulta em Recuperação"""
    # ARRANGE
    sistema = SistemaNotas()
    sistema.cadastrar_nota(5)
    sistema.cadastrar_nota(6)

    # ACT
    situacao = sistema.verificar_situacao()

    # ASSERT
    assert situacao == "Recuperação"


def test_situacao_reprovado():
    """Testa que média < 5 resulta em Reprovado"""
    # ARRANGE
    sistema = SistemaNotas()
    sistema.cadastrar_nota(2)
    sistema.cadastrar_nota(3)

    # ACT
    situacao = sistema.verificar_situacao()

    # ASSERT
    assert situacao == "Reprovado"


def test_situacao_limite_aprovado():
    """Testa o limite exato de aprovação (média = 7)"""
    # ARRANGE
    sistema = SistemaNotas()
    sistema.cadastrar_nota(7)

    # ACT
    situacao = sistema.verificar_situacao()

    # ASSERT
    assert situacao == "Aprovado"


def test_situacao_limite_recuperacao():
    """Testa o limite exato de recuperação (média = 5)"""
    # ARRANGE
    sistema = SistemaNotas()
    sistema.cadastrar_nota(5)

    # ACT
    situacao = sistema.verificar_situacao()

    # ASSERT
    assert situacao == "Recuperação"
