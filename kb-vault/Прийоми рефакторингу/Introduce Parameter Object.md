---
tags: [refactoring]
aliases: []
source: "Fowler M. Refactoring: Improving the Design of Existing Code. 2nd ed. Addison-Wesley, 2018; https://refactoring.com/catalog/"
updated: 2026-12-22
---
# Introduce Parameter Object

Introduce Parameter Object замінює групу параметрів, які передають разом, одним об'єктом.

## Яку проблему розв'язує об'єкт-параметр

Прийом скорочує довгий список параметрів і усуває запах Data Clumps, наприклад пару start_date і end_date.

## Кроки введення об'єкта-параметра

Створити клас даних; додати його параметром функції; по черзі переводити виклики; видалити старі параметри; запускати тести.

## Пов'язані нотатки

- [[Long Function]]
- [[Extract Function]]
