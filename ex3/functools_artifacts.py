from functools import reduce, partial, lru_cache
import operator
from collections.abc import Callable
from functools import singledispatch


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    if operation == "add":
        return reduce(operator.add, spells)
    elif operation == "multiply":
        return reduce(operator.mul, spells)
    elif operation == "max":
        return reduce(lambda a, b: a if a > b else b, spells)
    elif operation == "min":
        return reduce(lambda a, b: b if b < a else a, spells)
    else:
        raise ValueError("operation not found")


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    fire_enchant = partial(base_enchantment, 50, "fire")
    ice_enchant = partial(base_enchantment, 50, "ice")
    lightning_enchant = partial(base_enchantment, 50, "lightning")
    return {
        "fire": fire_enchant,
        "ice": ice_enchant,
        "lightning": lightning_enchant
    }


@lru_cache
def memoized_fibonacci(n: int) -> int:
    if n == 0:
        return 0
    if n == 1:
        return 1
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable:
    @singledispatch
    def dispatch(arg) -> str:
        return "Unknown spell type"

    @dispatch.register(int)
    def _(arg: int) -> str:
        return f"Damage spell: {arg} damage"

    @dispatch.register(str)
    def _(arg: str) -> str:
        return f"Enchantment: {arg}"

    @dispatch.register(list)
    def _(arg: list) -> str:
        return f"Multi-cast: {len(arg)} spells"

    return dispatch


def main() -> None:
    try:
        print("Testing spell reducer...")
        print(f"Sum: {spell_reducer([10, 20, 30, 40], 'add')}")
        print(f"Product: {spell_reducer([10, 20, 30, 40], 'multiply')}")
        print(f"Max: {spell_reducer([10, 20, 30, 40], 'max')}")

        print("\nTesting memoized fibonacci...")
        print(f"Fib(0): {memoized_fibonacci(0)}")
        print(f"Fib(1): {memoized_fibonacci(1)}")
        print(f"Fib(10): {memoized_fibonacci(10)}")
        print(f"Fib(15): {memoized_fibonacci(15)}")

        print("\nTesting spell dispatcher...")
        dispatch = spell_dispatcher()
        print(dispatch(42))
        print(dispatch("fireball"))
        print(dispatch(["fire", "ice", "lightning"]))
        print(dispatch(3.14))
    except Exception as e:
        print(e)
    else:
        print("all good")


if __name__ == "__main__":
    main()
