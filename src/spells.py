from abc import ABC, abstractmethod
from enum import Enum


class Rarity(Enum):
    COMMON = 1
    RARE = 2
    LEGENDARY = 3


class Spell(ABC):

    def __init__(self, name, cost, rarity):
        self.name = name
        self.cost = cost
        self.rarity = rarity

    @abstractmethod
    def cast(self, caster, target):
        pass

    @abstractmethod
    def describe(self):
        pass

    def __gt__(self, other):
        return self.rarity.value > other.rarity.value


class WeaveSpell(Spell):

    def cast(self, caster, target):
        if caster.energy < self.cost:
            return f"{caster.name} lacks energy"

        caster.energy -= self.cost
        return f"{caster.name} creates a weave with {target}"

    def describe(self):
        return "Creates a magical connection"


class CutSpell(Spell):

    def __init__(self, name, cost, rarity, severity):
        super().__init__(name, cost, rarity)
        self.severity = severity

    def cast(self, caster, target):
        if caster.energy < self.cost:
            return f"{caster.name} lacks energy"

        caster.energy -= self.cost
        return (
            f"{caster.name} cuts the threads of "
            f"{target} by {self.severity}"
        )

    def describe(self):
        return "Reduces target stability"


class BindSpell(Spell):

    def cast(self, caster, target):
        if caster.energy < self.cost:
            return f"{caster.name} lacks energy"

        caster.energy -= self.cost
        return f"{caster.name} binds {target}"

    def describe(self):
        return "Creates permanent effect"


class LegendaryWeaveSpell(WeaveSpell):

    def cast(self, caster, target):
        base = super().cast(caster, target)
        return base + " with legendary power"

    def describe(self):
        return "Legendary weave spell"


class CombinedSpell(Spell):

    def __init__(self, name, spells):
        super().__init__(name, 0, Rarity.LEGENDARY)
        self.spells = spells

    def cast(self, caster, target):
        results = []

        for spell in self.spells:
            results.append(
                spell.cast(caster, target)
            )

        return "\n".join(results)

    def describe(self):
        return "Combination of spells"


print(LegendaryWeaveSpell.__mro__)