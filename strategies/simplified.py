# strategies/simplified.py
from .base import TaxStrategy


class SimplifiedTaxStrategy(TaxStrategy):
    """
    Exemplo de regime simplificado:
    - desconto padrão de 20% limitado a um teto;
    - aplica uma alíquota única sobre a base simplificada.
    """

    def __init__(self, flat_rate: float = 0.15, max_discount: float = 16000.0):
        self.flat_rate = flat_rate
        self.max_discount = max_discount

    def calculate_tax(self, taxable_income: float, year: int) -> float:
        discount = min(taxable_income * 0.20, self.max_discount)
        base_simplificada = max(taxable_income - discount, 0.0)
        return base_simplificada * self.flat_rate
