# tests/test_strategy.py

from strategies.progressive import ProgressiveTaxStrategy
from strategies.simplified import SimplifiedTaxStrategy


def test_different_strategies_return_different_values():
    income = 60000.0
    year = 2024

    progressive = ProgressiveTaxStrategy()
    simplified = SimplifiedTaxStrategy()

    tax_progressive = progressive.calculate_tax(income, year)
    tax_simplified = simplified.calculate_tax(income, year)

    assert tax_progressive != tax_simplified
