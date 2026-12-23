---
tags: [analysis]
aliases: []
source: "https://docs.astral.sh/ruff/ ; https://pylint.readthedocs.io/"
updated: 2026-12-22
---
# Ruff і Pylint

Ruff і Pylint - статичні аналізатори Python, які знаходять помилки та запахи коду без запуску програми.

## Які запахи знаходить Ruff

Правило C901 у Ruff повідомляє про завелику цикломатичну складність, поріг задає параметр max-complexity (типово 10).

## Які запахи знаходить Pylint

Pylint має перевірки too-many-arguments (типово понад 5 аргументів), too-many-statements (понад 50 інструкцій) і duplicate-code.

## Пов'язані нотатки

- [[Цикломатична складність]]
- [[Introduce Parameter Object]]
- [[Quality gate проєкту]]
