# infra/tax_table_singleton.py

class SingletonMeta(type):
    """Metaclasse para garantir uma única instância por classe."""
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class TaxTableRepository(metaclass=SingletonMeta):
    """
    Responsável por guardar as tabelas de IR de cada ano.
    Usado como Singleton para garantir que só exista uma fonte de verdade.
    """

    def __init__(self):
        # Exemplo simples de tabela progressiva (valores fictícios)
        self._tables = {
            2024: [
                # (limite_superior, aliquota, parcela_deduzir)
                (22847.76, 0.0, 0.0),
                (33919.80, 0.075, 1713.58),
                (45012.60, 0.15, 4257.57),
                (55976.16, 0.225, 7633.51),
                (float("inf"), 0.275, 10432.32),
            ]
        }

    def get_table(self, year: int):
        if year not in self._tables:
            # Poderia carregar de arquivo/BD aqui
            raise ValueError(f"Não há tabela cadastrada para o ano {year}")
        return self._tables[year]

    def add_table(self, year: int, brackets):
        """Facilita adicionar tabelas em testes."""
        self._tables[year] = brackets
