# app/menu.py

from domain.taxpayer import TaxPayer
from domain.tax_result import TaxResult
from strategies.progressive import ProgressiveTaxStrategy
from strategies.simplified import SimplifiedTaxStrategy
from decorators.base import SimpleTaxCalculator
from decorators.dependents import DependentsDeduction
from decorators.health import HealthDeduction
from decorators.education import EducationDeduction


def build_calculator_from_taxpayer(taxpayer: TaxPayer, regime: str):
    if regime == "1":
        strategy = ProgressiveTaxStrategy()
        regime_name = "Tabela Progressiva"
    else:
        strategy = SimplifiedTaxStrategy()
        regime_name = "Regime Simplificado"

    calc = SimpleTaxCalculator(strategy, taxpayer.year, taxpayer.gross_income)

    if taxpayer.dependents > 0:
        calc = DependentsDeduction(calc, taxpayer.dependents)

    if taxpayer.health_expenses > 0:
        calc = HealthDeduction(calc, taxpayer.health_expenses)

    if taxpayer.education_expenses > 0:
        calc = EducationDeduction(calc, taxpayer.education_expenses)

    tax = calc.calculate_tax()
    result = TaxResult(
        year=taxpayer.year,
        regime=regime_name,
        taxable_income=calc.taxable_income(),
        tax_due=tax,
    )
    return result


def main_menu():
    print("=== Restituição de Impostos ===")
    name = input("Nome: ")
    cpf = input("CPF: ")
    year = int(input("Ano-calendário (ex: 2024): "))
    gross_income = float(input("Renda bruta anual: "))

    dependents = int(input("Número de dependentes: "))
    health_expenses = float(input("Gastos com saúde: "))
    education_expenses = float(input("Gastos com educação: "))

    print("\nEscolha o regime de tributação:")
    print("1 - Tabela progressiva")
    print("2 - Regime simplificado")
    regime = input("Opção: ").strip()
    if regime not in ("1", "2"):
        print("Opção inválida, usando 1 (progressiva).")
        regime = "1"

    taxpayer = TaxPayer(
        name=name,
        cpf=cpf,
        year=year,
        gross_income=gross_income,
        dependents=dependents,
        health_expenses=health_expenses,
        education_expenses=education_expenses,
    )

    result = build_calculator_from_taxpayer(taxpayer, regime)

    print("\n=== Resultado ===")
    print(f"Contribuinte: {taxpayer.name} ({taxpayer.cpf})")
    print(f"Ano: {result.year}")
    print(f"Regime: {result.regime}")
    print(f"Renda tributável: R$ {result.taxable_income:,.2f}")
    print(f"Imposto devido:  R$ {result.tax_due:,.2f}")
    print("\nDesenvolvido por: Matheus Ferrari dos Santos")  # exigência do trabalho
