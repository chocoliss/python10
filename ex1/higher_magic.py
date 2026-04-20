from typing import List, Tuple
from collections.abc import Callable


def spell(target: str, power: int) -> str:
    return f"{target} get damaged by {power}"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def defense(target: str, power: int) -> str:
    return f"{target} defense a hit of {power} damage"


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(target: str, power: int) -> Tuple[str, str]:
        return (spell1(target, power), spell2(target, power))
    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplifier(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplifier


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def conditio_n(target: str, nb: int) -> str:
        if condition(target, nb) is True:
            return spell(target, nb)
        else:
            return "Spell fizzled"
    return conditio_n


def spell_sequence(spells: list[Callable]) -> Callable:
    def order(target: str, nb: int) -> List[str]:
        lst = []
        for spell in spells:
            lst.append(spell(target, nb))
        return lst
    return order


def main(test_values: List[int], test_target: List[str]) -> None:
    try:
        for name in test_target:
            for value in test_values:
                print("\nTesting spell combiner...")
                combined = spell_combiner(spell, heal)
                x, y = combined(name, value)
                print(f"Combined spell result: {x}, {y}")

                print("\nTesting power amplifier...")
                amplifier = power_amplifier(spell, 3)
                print(amplifier(name, value))

                print("\nTesting condition caster")
                cond = conditional_caster(lambda t, n: n >= 20, spell)
                print(cond(name, value))

                print("\nTesting sequence of spells")
                sequence = spell_sequence([spell, heal, defense])
                print(sequence(name, value))
    except Exception as e:
        print(e)


if __name__ == "__main__":
    test_values = [25]
    test_targets = ['Dragon']
    main(test_values, test_targets)
