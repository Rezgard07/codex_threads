from threads import *
from spells import *
from artifacts import *
from caster import *


def execute_all(
        spells,
        caster,
        target
):
    for spell in spells:
        print(
            spell.cast(
                caster,
                target
            )
        )


def main():

    varn = Caster(
        "Архимаг Варн",
        200
    )

    sel = Caster(
        "Сел",
        40
    )

    weave = WeaveSpell(
        "Weave",
        10,
        Rarity.COMMON
    )

    cut = CutSpell(
        "Cut",
        15,
        Rarity.RARE,
        5
    )

    bind = BindSpell(
        "Bind",
        20,
        Rarity.RARE
    )

    legendary = LegendaryWeaveSpell(
        "Legendary Weave",
        30,
        Rarity.LEGENDARY
    )

    varn.learn(weave)
    varn.learn(legendary)

    sel.learn(cut)
    sel.learn(bind)

    energy_thread = EnergyThread(
        "Energy",
        100,
        0.9,
        "Fire"
    )

    form_thread = FormThread(
        "Form",
        50,
        0.8,
        "Sphere"
    )

    time_thread = TimeThread(
        "Time",
        80,
        0.95,
        "Future"
    )

    merged = (
        energy_thread +
        form_thread
    )

    print(
        "Merged:",
        merged
    )

    rune = RuneMatrix()
    crystal = CrystalCore()

    varn.equip(rune)
    sel.equip(crystal)

    varn.equip(
        CrystalCore()
    )

    print(
        varn.cast(
            "Legendary Weave",
            "Сел"
        )
    )

    print(
        sel.cast(
            "Cut",
            "Архимаг Варн"
        )
    )

    spell_list = [
        weave,
        cut,
        bind,
        legendary
    ]

    execute_all(
        spell_list,
        varn,
        "Dummy"
    )

    print(
        "\n===== REPORT ====="
    )

    print(
        varn.name,
        varn.energy,
        len(varn)
    )

    print(
        sel.name,
        sel.energy,
        len(sel)
    )

    print(
        varn.artifact
    )

    print(
        sel.artifact
    )


if __name__ == "__main__":
    main()