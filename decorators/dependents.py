# decorators/dependents.py
from .base import DeductionDecorator


class DependentsDeduction(DeductionDecorator):
    def __init__(self, wrapped, num_dependents: int,
                 per_dependent: float = 2275.08, max_dependents: int = 5):
        super().__init__(wrapped)
        self.num_dependents = min(max(num_dependents, 0), max_dependents)
        self.per_dependent = per_dependent

    def taxable_income(self) -> float:
        base = self._wrapped.taxable_income()
        deduction = self.num_dependents * self.per_dependent
        return max(base - deduction, 0.0)
