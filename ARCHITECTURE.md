# Архитектура системы «Кодекс Нитей»

## Основные классы

Thread
├── EnergyThread
├── FormThread
└── TimeThread

Spell (ABC)
├── WeaveSpell
│   └── LegendaryWeaveSpell
├── CutSpell
├── BindSpell
└── CombinedSpell

Artifact (ABC)
├── CrystalCore
└── RuneMatrix

Caster

ArcaneInterface (Protocol)

## Принципы ООП

### Инкапсуляция
Класс Thread скрывает:
- __frequency
- __stability
- __name

Доступ осуществляется через property.

### Наследование
Spell → WeaveSpell, CutSpell, BindSpell.

Artifact → CrystalCore, RuneMatrix.

### Полиморфизм
Все заклинания имеют метод cast().

### Абстракция
Spell и Artifact являются абстрактными классами.