# decorators/base.py
from abc import ABC, abstractmethod
from strategies.base import TaxStrategy


class TaxCalculator(ABC):
    """
    Componente base. O cálculo final do imposto será:
    imposto = strategy.calculate_tax(renda_tributavel(), ano)
    """

    def __init__(self, strategy: TaxStrategy, year: int):
        self.strategy = strategy
        self.year = year

    @abstractmethod
    def taxable_income(self) -> float:
        """Renda tributável após todas as deduções."""
        raise NotImplementedError

    def calculate_tax(self) -> float:
        return self.strategy.calculate_tax(self.taxable_income(), self.year)


class SimpleTaxCalculator(TaxCalculator):
    """Calculadora simples sem dedução (renda tributável = renda bruta)."""

    def __init__(self, strategy: TaxStrategy, year: int, gross_income: float):
        super().__init__(strategy, year)
        self.gross_income = gross_income

    def taxable_income(self) -> float:
        return max(self.gross_income, 0.0)


class DeductionDecorator(TaxCalculator):
    """
    Decorator abstrato: recebe outro TaxCalculator
    e adiciona lógica ao cálculo de renda tributável.
    """

    def __init__(self, wrapped: TaxCalculator):
        super().__init__(wrapped.strategy, wrapped.year)
        self._wrapped = wrapped

    def taxable_income(self) -> float:
        # por padrão só delega; subclasses alteram esse valor
        return self._wrapped.taxable_income()
