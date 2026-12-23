---
tags: [refactoring]
aliases: []
source: "Fowler M. Refactoring: Improving the Design of Existing Code. 2nd ed. Addison-Wesley, 2018; https://refactoring.com/catalog/"
updated: 2026-12-22
---
# Replace Conditional with Polymorphism

Replace Conditional with Polymorphism замінює умовну логіку за типом класами з перевизначеними методами.

## Кроки заміни умови поліморфізмом

Створити класи для варіантів і фабричну функцію; перенести умовну функцію в базовий клас; перевизначити метод у підкласах по одній гілці; запускати тести після кожної гілки.

## Коли поліморфізм зайвий

Одна проста умова, яка ніде не повторюється, не потребує ієрархії класів.

## Пов'язані нотатки

- [[Repeated Switches]]
- [[Принцип відкритості-закритості]]
