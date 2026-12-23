---
tags: [smell]
aliases: []
source: "Fowler M. Refactoring: Improving the Design of Existing Code. 2nd ed. Addison-Wesley, 2018; https://refactoring.com/catalog/"
updated: 2026-12-22
---
# Repeated Switches

Repeated Switches - запах коду: той самий switch або каскад if/else за типом повторюється в кількох місцях.

## Чому повторний switch є проблемою

Додавання нового варіанта вимагає знайти й змінити кожну копію умовної логіки.

## Як прибрати повторні switch

Умовну логіку замінюють прийомом Replace Conditional with Polymorphism.

## Пов'язані нотатки

- [[Replace Conditional with Polymorphism]]
- [[Принцип відкритості-закритості]]
