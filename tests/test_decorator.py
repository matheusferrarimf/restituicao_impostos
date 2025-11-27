# tests/test_decorator.py

from strategies.progressive import ProgressiveTaxStrategy
from decorators.base import SimpleTaxCalculator
from decorators.dependents import DependentsDeduction
from decorators.health import HealthDeduction


def test_decorators_reduce_taxable_income():
    strategy = ProgressiveTaxStrategy()
    base_calc = SimpleTaxCalculator(strategy, 2024, gross_income=80000.0)

    no_deduction_income = base_calc.taxable_income()

    with_dependents = DependentsDeduction(base_calc, num_dependents=2)
    with_dependents_and_health = HealthDeduction(with_dependents, expenses=10000.0)

    assert with_dependents.taxable_income() < no_deduction_income
    assert with_dependents_and_health.taxable_income() < with_dependents.taxable_income()
