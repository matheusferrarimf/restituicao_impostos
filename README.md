# Restituição de Impostos — Demonstração de Design Patterns em Python

Projeto acadêmico em Python para demonstrar a aplicação prática dos padrões **Strategy**, **Decorator** e **Singleton** no domínio de **cálculo de Imposto de Renda com deduções anuais**.

---

## Problema

O cálculo de imposto pode variar conforme o **regime de tributação anual** e ser impactado por **regras de dedução** (dependentes, saúde e educação), cada uma respeitando limites específicos.  
O sistema deve:

1. Permitir a **troca dinâmica do algoritmo de cálculo de imposto**;
2. Permitir a **composição incremental de deduções** sem alterar a lógica do cálculo base;
3. Utilizar **uma única instância** para armazenar e servir as tabelas anuais do imposto, evitando inconsistências e recarregamentos desnecessários.

---

## Padrões Implementados

### Strategy
Encapsula diferentes formas de calcular o imposto anual.

- `ProgressiveTaxStrategy` — Usa a tabela progressiva anual do IR;
- `SimplifiedTaxStrategy` — Usa uma regra simplificada com desconto padrão e alíquota fixa.

**Local:** `strategies/`

---

### Decorator
Aplica deduções acumulativas sobre a renda tributável, envolvendo dinamicamente o cálculo base.

Decoradores:

- `DependentsDeduction` — Dedução por dependentes (máx. configurável);
- `HealthDeduction` — Dedução de saúde (limite percentual sobre a base);
- `EducationDeduction` — Dedução de educação (teto anual fixo).

**Local:** `decorators/`

---

### Singleton
Garante que o repositório de tabelas anuais (`TaxTableRepository`) tenha **instância única e compartilhada** para todas as estratégias e cálculos.

**Local:** `infra/tax_table_singleton.py`

---

## Como Rodar

### 1. Preparar o ambiente

```bash
python -m venv .venv
source .venv/bin/activate  # Linux
.venv\Scripts\activate     # Windows (PowerShell ou CMD)
```

### 2. Instalar dependências

```bash
pip install pytest
```

### 3. Executar o CLI

```bash
python main.py
```

### 4. Rodar testes

```bash
pytest -q
```

---

## Decisões de Design

- A estratégia é trocada **em tempo de execução**, sem impactar o restante do sistema;
- Deduções são compostas **envolvendo o cálculo base**, sem modificá-lo;
- Estratégias recebem um valor *já tributável*, sem acoplar lógica de dedução;
- O Singleton foi mantido na camada de **infraestrutura**, não na lógica de domínio, para preservar separação de responsabilidades.

---

## Limitações

- Tabelas de IR são carregadas apenas em memória, de forma didática;
- O regime simplificado usa valores fictícios;
- O foco do projeto é a **correta implementação dos padrões**, não a precisão fiscal.

---

Desenvolvido por: **Matheus Ferrari dos Santos**  
Objetivo: **Demonstração acadêmica dos padrões Strategy, Decorator e Singleton em Python**
```
