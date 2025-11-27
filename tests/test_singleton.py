# tests/test_singleton.py

from infra.tax_table_singleton import TaxTableRepository


def test_singleton_uniqueness():
    repo1 = TaxTableRepository()
    repo2 = TaxTableRepository()
    assert repo1 is repo2

    repo1.add_table(2030, [(1000, 0.1, 0)])
    assert repo2.get_table(2030)[0][0] == 1000  # mesma instância
