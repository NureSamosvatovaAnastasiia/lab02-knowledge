---
tags: [smell]
aliases: [God Class]
source: "Fowler M. Refactoring: Improving the Design of Existing Code. 2nd ed. Addison-Wesley, 2018; https://refactoring.com/catalog/"
updated: 2026-12-22
---
# Large Class

Large Class - запах коду: клас робить забагато і має забагато полів.

## Як розпізнати великий клас

Ознаки великого класу: багато полів, спільні префікси в назвах полів, методи, що працюють лише з частиною даних, дубльований код.

## Як зменшити великий клас

Застосовують Extract Class або Extract Superclass, а окремі методи переносять прийомом Move Function.

## Пов'язані нотатки

- [[Принцип єдиної відповідальності]]
- [[Move Function]]
