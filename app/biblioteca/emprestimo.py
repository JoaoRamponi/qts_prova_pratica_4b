LIMITE_ATRASO_LEVE = 7
VALOR_DIARIA_LEVE = 1.50
VALOR_DIARIA_GRAVE = 3.00
TAXA_FIXA_GRAVE = 5.00
LIMITE_MULTA = 60.0

def calcular_taxa_devolucao(dias_atrasados: int, categoria_usuario: str = "aluno") -> float:
    if dias_atrasados <= 0:
        multa = 0.0

    elif dias_atrasados >= 1 and dias_atrasados <= LIMITE_ATRASO_LEVE:
        multa = round(dias_atrasados * VALOR_DIARIA_LEVE, 2)

    else:
        multa = round(dias_atrasados * VALOR_DIARIA_GRAVE + TAXA_FIXA_GRAVE, 2) 

    if categoria_usuario == "professor":
        multa = multa * 0.50

    elif categoria_usuario == "funcionario":
        multa = multa * 0.80

    return round(multa, 2)