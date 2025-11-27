# decorators/education.py
from .base import DeductionDecorator


class EducationDeduction(DeductionDecorator):
    def __init__(self, wrapped, expenses: float, yearly_cap: float = 3561.5):
        super().__init__(wrapped)
        self.expenses = max(expenses, 0.0)
        self.yearly_cap = yearly_cap

    def taxable_income(self) -> float:
        base = self._wrapped.taxable_income()
        deduction = min(self.expenses, self.yearly_cap)
        return max(base - deduction, 0.0)
