---
tags: [refactoring]
aliases: [Extract Method]
source: "Fowler M. Refactoring: Improving the Design of Existing Code. 2nd ed. Addison-Wesley, 2018; https://refactoring.com/catalog/"
updated: 2026-12-22
---
# Extract Function

Extract Function (Extract Method) виносить фрагмент коду в окрему функцію з назвою, що пояснює намір.

## Кроки Extract Function

Створити функцію з назвою за наміром; скопіювати фрагмент; передати потрібні локальні змінні параметрами; замінити фрагмент викликом; запустити тести.

## Коли застосовувати Extract Function

Прийом застосовують, коли для розуміння фрагмента треба вчитуватися, що саме він робить. Оберненим прийомом є Inline Function.

## Пов'язані нотатки

- [[Long Function]]
- [[Inline Function]]
