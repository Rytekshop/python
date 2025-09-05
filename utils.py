def formatar_moeda(valor: float) -> str:
    """Formata um float em R$ com separador de milhar e vírgula decimal."""
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
