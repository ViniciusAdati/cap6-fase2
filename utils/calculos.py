def calcular_atr(pol_cana: float, pureza_cana: float, fibra_cana: float) -> float:
    """
    Calcula o ATR (Açúcar Total Recuperável) com base nos parâmetros técnicos da cana.
    Parâmetros:
    - pol_cana: Porcentagem de sacarose na cana.
    - pureza_cana: Grau de pureza do caldo.
    - fibra_cana: Porcentagem de fibra na cana.
    """
    # Fórmula simplificada de ATR (exemplo didático baseado em modelos sucroenergéticos)
    # ATR = 10 * (1.0526 * pol_cana * (1 - fibra_cana/100) + ...)
    # Para o trabalho, usaremos uma aproximação funcional:
    atr = (pol_cana * 9.5) + (pureza_cana * 0.5) - (fibra_cana * 0.2)
    return round(atr, 2)

def calcular_perda_colheita(peso_residuos_g: float, area_amostra_m2: float, produtividade_estimada_tha: float) -> dict:
    """
    Calcula a perda de colheita em porcentagem e toneladas por hectare.
    Parâmetros:
    - peso_residuos_g: Peso da cana encontrada no solo (gramas).
    - area_amostra_m2: Área da amostragem (geralmente 10m²).
    - produtividade_estimada_tha: Produtividade esperada do talhão (TCH - Toneladas de Cana por Hectare).
    """
    # Converte gramas/m2 para toneladas/hectare (1g/m2 = 0.01 t/ha)
    perda_tha = (peso_residuos_g / area_amostra_m2) * 0.01
    percentual_perda = (perda_tha / produtividade_estimada_tha) * 100
    
    # Classificação da perda
    status = "ACEITÁVEL" if percentual_perda <= 5 else "ALTA"
    if percentual_perda > 10:
        status = "CRÍTICA"

    return {
        "perda_tha": round(perda_tha, 2),
        "percentual": round(percentual_perda, 2),
        "status": status
    }

def validar_float(prompt: str) -> float:
    """Valida se a entrada do usuário é um número real positivo."""
    while True:
        try:
            valor = float(input(prompt))
            if valor < 0:
                print("Por favor, digite um valor positivo.")
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Digite um número.")

def formatar_moeda(valor: float) -> str:
    """Procedimento simples para formatar valores financeiros para o relatório."""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
