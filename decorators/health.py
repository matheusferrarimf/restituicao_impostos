# decorators/health.py
from .base import DeductionDecorator


class HealthDeduction(DeductionDecorator):
    def __init__(self, wrapped, expenses: float, max_percent: float = 0.2):
        """
        expenses: gastos declarados
        max_percent: limite em relação à renda base (ex: 20%)
        """
        super().__init__(wrapped)
        self.expenses = max(expenses, 0.0)
        self.max_percent = max_percent

    def taxable_income(self) -> float:
        base = self._wrapped.taxable_income()
        max_deduction = base * self.max_percent
        real_deduction = min(self.expenses, max_deduction)
        return max(base - real_deduction, 0.0)
