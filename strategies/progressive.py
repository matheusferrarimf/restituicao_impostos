# strategies/progressive.py
from .base import TaxStrategy
from infra.tax_table_singleton import TaxTableRepository


class ProgressiveTaxStrategy(TaxStrategy):
    """Usa a tabela progressiva anual (regime padrão)."""

    def calculate_tax(self, taxable_income: float, year: int) -> float:
        table_repo = TaxTableRepository()
        brackets = table_repo.get_table(year)

        for limit, aliquot, deduction in brackets:
            if taxable_income <= limit:
                return max(taxable_income * aliquot - deduction, 0.0)

        # Na teoria nunca chega aqui porque o último limite é infinito
        return 0.0
