---
tags: [refactoring]
aliases: [Move Method]
source: "Fowler M. Refactoring: Improving the Design of Existing Code. 2nd ed. Addison-Wesley, 2018; https://refactoring.com/catalog/"
updated: 2026-12-22
---
# Move Function

Move Function (Move Method) переносить функцію в клас або модуль, з елементами якого вона пов'язана тісніше.

## Коли переносити функцію

Функцію переносять, коли вона звертається до елементів іншого контексту частіше, ніж до свого.

## Кроки Move Function

Перевірити, які елементи використовує функція; скопіювати функцію в цільовий контекст; зробити стару функцію делегатом; запустити тести; за потреби прибрати делегат.

## Пов'язані нотатки

- [[Feature Envy]]
- [[Shotgun Surgery]]
