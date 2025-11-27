# domain/tax_result.py

from dataclasses import dataclass


@dataclass
class TaxResult:
    year: int
    regime: str
    taxable_income: float
    tax_due: float
