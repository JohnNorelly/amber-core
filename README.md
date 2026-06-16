# Amber Core

CLI Python para **validar estrutura mínima de repositórios** — portfólio **John Norelly** (Dev Strata).

Preserva qualidade: README, `.gitignore`, `LICENSE` e pastas recomendadas — como âmbar preserva o essencial.

## Instalação

```bash
pip install -e .
```

## Uso

```bash
amber-core .
amber-core ../strata-api
```

Saída exemplo:

```text
✓ file:README.md: ok
✓ file:.gitignore: ok
✗ dir:tests: Pasta recomendada ausente: tests/
```

## Stack

Python 3.10+ · argparse · dataclasses · pytest

## Testes

```bash
pip install -e ".[dev]"
pytest
```

## Licença

MIT © John Norelly
