# strategies/base.py
from abc import ABC, abstractmethod


class TaxStrategy(ABC):
    @abstractmethod
    def calculate_tax(self, taxable_income: float, year: int) -> float:
        """Retorna o valor do imposto devido para a renda tributável."""
        raise NotImplementedError
