# CI/CD Demo · Практическая работа №12

[![CI Pipeline](https://github.com/konstmalinin-maker/ci-cd-demo/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/konstmalinin-maker/ci-cd-demo/actions/workflows/ci.yml)

Учебное Python-приложение: сложение и деление с явной обработкой деления на ноль.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m app.cli add 2 3
python -m app.cli divide 10 2
ruff check app/ tests/
python -m pytest --cov=app --cov-branch --cov-report=term-missing tests/
```

[Устройство пайплайна](docs/ci-cd.md) · [Протокол приёмки на GitHub](docs/github-verification.md)
