---
tags: [refactoring]
aliases: [Inline Method]
source: "Fowler M. Refactoring: Improving the Design of Existing Code. 2nd ed. Addison-Wesley, 2018; https://refactoring.com/catalog/"
updated: 2026-12-22
---
# Inline Function

Inline Function (Inline Method) замінює виклик функції її тілом і видаляє функцію.

## Коли вбудовувати функцію

Функцію вбудовують, коли тіло так само зрозуміле, як назва, або коли зайва непряма адресація заплутує код.

## Коли Inline Function небезпечний

Прийом не застосовують до поліморфного методу, перевизначеного в підкласах. Оберненим прийомом є Extract Function.

## Пов'язані нотатки

- [[Extract Function]]
