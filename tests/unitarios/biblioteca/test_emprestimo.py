
# ==============================================================================
# PROVA PRATICA DE QTS (4 BIMESTRE): DESENVOLVIMENTO GUIADO POR TESTES (TDD)
#
# Ciclo 1: Escreva primeiro os testes para as regras base de dias de atraso
#          (Fase Red), implemente a funcao em app/biblioteca/emprestimo.py
#          (Fase Green) e refatore com constantes (Fase Refactor).
#
# Ciclo 2: Adicione os novos testes para os descontos por perfil_leitor e
#          teto maximo de 60.0 reais (Fase Novo Red), implemente a regra
#          (Fase Novo Green) e refatore com dicionario (Fase Novo Refactor).
# ==============================================================================

from app.biblioteca.emprestimo import calcular_taxa_devolucao

def test_devolucao_em_dia():
    resultado = calcular_taxa_devolucao(0)

    assert resultado == 0.0

def test_atraso_negativo():
    resultado = calcular_taxa_devolucao(-1)

    assert resultado == 0.0

def test_atraso_leve():
    resultado = calcular_taxa_devolucao(1)

    assert resultado == 1.5

def test_atraso_leve_4_dias():
    resultado = calcular_taxa_devolucao(4)

    assert resultado == 6.0    

def test_atraso_leve_7_dias():
    resultado = calcular_taxa_devolucao(7)

    assert resultado == 10.50

def test_atraso_prolongado():
    resultado = calcular_taxa_devolucao(8)

    assert resultado == 29.0

def test_atraso_prolongado_10_dias():
    resultado = calcular_taxa_devolucao(10)

    assert resultado == 35.0

def test_atraso_professor():
    resultado = calcular_taxa_devolucao(6, "professor")

    assert resultado == 5.12

def test_atraso_funcionario():
    resultado = calcular_taxa_devolucao(5, "funcionario")

    assert resultado == 14.0

def test_teto_maximo():
    resultado = calcular_taxa_devolucao(25, "aluno")

    assert resultado == 60.0