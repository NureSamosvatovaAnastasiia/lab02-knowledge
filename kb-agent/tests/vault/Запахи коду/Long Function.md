---
tags: [smell]
aliases: []
source: "Fowler M. Refactoring: Improving the Design of Existing Code. 2nd ed. Addison-Wesley, 2018; https://refactoring.com/catalog/"
updated: 2026-12-22
---
# Long Function

Long Function — запах коду: функція настільки довга, що її намір важко зрозуміти.

## Чому довга функція шкодить

Довга функція змішує кілька рівнів деталізації, її важче тестувати і повторно використовувати.

## Як скоротити довгу функцію

Основний прийом — Extract Function. Ознакою для виокремлення є коментар над блоком коду: назва нової функції замінює коментар.

## Пов'язані нотатки

- [[Extract Function]]
- [[Цикломатична складність]]
