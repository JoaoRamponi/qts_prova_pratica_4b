def calcular_taxa_devolucao(dias_atrasados: int, categoria_usuario: str = "aluno") -> float:
    if dias_atrasados <= 0:
        return 0.0

    elif dias_atrasados >= 1 and dias_atrasados <= 7:
        return dias_atrasados * 1.50

    else:
        return dias_atrasados * 3.0 + 5.0