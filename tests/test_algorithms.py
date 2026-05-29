import pytest
from unittest.mock import patch, MagicMock

from src.threads import (
    Thread,
    EnergyThread,
    FormThread
)

from src.spells import (
    WeaveSpell,
    CutSpell,
    LegendaryWeaveSpell,
    Rarity
)

from src.caster import Caster
from src.artifacts import CrystalCore


def test_thread_creation():

    t = Thread(
        "Test",
        100,
        0.8
    )

    assert t.frequency == 100
    assert t.stability == 0.8


def test_invalid_frequency():

    with pytest.raises(ValueError):
        Thread(
            "Bad",
            -1,
            0.5
        )


def test_invalid_stability():

    with pytest.raises(ValueError):
        Thread(
            "Bad",
            100,
            5
        )


def test_boundary_frequency_min():

    t = Thread(
        "Min",
        0.1,
        0.5
    )

    assert t.frequency == 0.1


def test_boundary_frequency_max():

    t = Thread(
        "Max",
        999.9,
        0.5
    )

    assert t.frequency == 999.9


def test_resonate():

    a = Thread(
        "A",
        100,
        1
    )

    b = Thread(
        "B",
        50,
        1
    )

    assert a.resonate(b) == 150


def test_thread_add():

    a = Thread(
        "A",
        100,
        1
    )

    b = Thread(
        "B",
        50,
        1
    )

    c = a + b

    assert c.frequency == 75


def test_energy_thread():

    a = EnergyThread(
        "A",
        100,
        1,
        "Fire"
    )

    b = Thread(
        "B",
        100,
        1
    )

    assert a.resonate(b) > 200


def test_spell_cast():

    caster = Caster(
        "Mage",
        100
    )

    spell = WeaveSpell(
        "Weave",
        10,
        Rarity.COMMON
    )

    result = spell.cast(
        caster,
        "Enemy"
    )

    assert "Enemy" in result


def test_energy_reduction():

    caster = Caster(
        "Mage",
        100
    )

    spell = WeaveSpell(
        "Weave",
        10,
        Rarity.COMMON
    )

    spell.cast(
        caster,
        "Enemy"
    )

    assert caster.energy == 90


def test_spell_compare():

    common = WeaveSpell(
        "A",
        10,
        Rarity.COMMON
    )

    legendary = LegendaryWeaveSpell(
        "B",
        10,
        Rarity.LEGENDARY
    )

    assert legendary > common


def test_caster_learn():

    caster = Caster(
        "Mage",
        100
    )

    spell = WeaveSpell(
        "A",
        10,
        Rarity.COMMON
    )

    caster.learn(spell)

    assert len(caster) == 1


def test_caster_forget():

    caster = Caster(
        "Mage",
        100
    )

    spell = WeaveSpell(
        "A",
        10,
        Rarity.COMMON
    )

    caster.learn(spell)

    caster.forget("A")

    assert len(caster) == 0


def test_spell_not_found():

    caster = Caster(
        "Mage",
        100
    )

    with pytest.raises(ValueError):
        caster.cast(
            "Unknown",
            "Enemy"
        )


@patch("src.caster.logging.error")
def test_logging(mock_log):

    caster = Caster(
        "Mage",
        100
    )

    with pytest.raises(ValueError):
        caster.cast(
            "Unknown",
            "Enemy"
        )

    mock_log.assert_called_once()


@patch(
    "src.artifacts.CrystalCore.activate"
)
def test_mock_activate(
        mock_activate
):

    mock_activate.return_value = 99.9

    artifact = CrystalCore()

    result = artifact.activate(
        None
    )

    assert result == 99.9


def test_magic_mock():

    mock = MagicMock()

    mock.activate(
        "thread"
    )

    mock.activate.assert_called_once_with(
        "thread"
    )


def test_side_effect():

    mock = MagicMock()

    mock.activate.side_effect = Exception(
        "Error"
    )

    with pytest.raises(Exception):
        mock.activate()