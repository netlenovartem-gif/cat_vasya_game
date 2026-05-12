Игра от кота Василия

Ролевая игра с пошаговой боевой системой на Python.

Модули

Модуль 1
- Абстрактный класс "Unit" с 6 характеристиками
- Классы "Character" и "Monster"
- Базовые формулы расчёта здоровья, урона и защиты

Модуль 2
- Добавлен параметр "character_class" (warrior/mage/hunter)
- Ветвление формул в зависимости от класса
- Проверка корректности класса при создании

Модуль 3
- Система маны и заклинаний
- Абстрактный класс "Spell"
- Заклинания: Fireball, IceLance, LightningBolt
- Методы "add_spell()" и "cast_spell()"

Формулы

Воин (warrior)
- Урон: strength * 2.2 + physique / 3
- Защита: physique * 1.8 + strength / 4
- Мана: intelligence + strength // 2

Маг (mage)
- Урон: intelligence * 2.5 + wisdom / 2
- Защита: wisdom * 1.3 + intelligence / 6
- Мана: intelligence * 3 + wisdom

Охотник (hunter)
- Урон: dexterity * 1.9 + strength / 3
- Защита: dexterity * 1.6 + physique / 5
- Мана: dexterity * 1.5 + wisdom // 2

Заклинания

Fireball - 35 - 15
IceLance - 25 - 10
LightningBolt - 40 - 20
