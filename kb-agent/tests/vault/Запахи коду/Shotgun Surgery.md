---
tags: [smell]
aliases: []
source: "Fowler M. Refactoring: Improving the Design of Existing Code. 2nd ed. Addison-Wesley, 2018; https://refactoring.com/catalog/"
updated: 2026-12-22
---
# Shotgun Surgery

Shotgun Surgery — запах коду: одна логічна зміна вимагає дрібних правок у багатьох класах.

## Чим небезпечні розкидані зміни

Правки в багатьох місцях легко пропустити, і програма стає неузгодженою.

## Як зібрати зміни в одному місці

Прийоми Move Function і Move Field збирають пов'язаний код в один модуль. Протилежний запах — Divergent Change, коли один клас змінюють з багатьох різних причин.

## Пов'язані нотатки

- [[Move Function]]
- [[Принцип єдиної відповідальності]]
