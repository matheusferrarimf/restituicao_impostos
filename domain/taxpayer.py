# domain/taxpayer.py

from dataclasses import dataclass


@dataclass
class TaxPayer:
    name: str
    cpf: str
    year: int
    gross_income: float
    dependents: int = 0
    health_expenses: float = 0.0
    education_expenses: float = 0.0
