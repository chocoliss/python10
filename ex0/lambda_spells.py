from typing import List


def artifact_sorter(artifacts: List[dict]) \
        -> List[dict]:
    return sorted(artifacts, key=lambda artifact: artifact["power"],
                  reverse=True)


def power_filter(mages: List[dict], min_power: int) -> List[dict]:
    return list(filter(lambda mage: mage["power"] >= min_power, mages))


def spell_transformer(spells: List[str]) -> List[str]:
    return list(map(lambda spell: f"* {spell} *", spells))


def mage_stats(mages: List[dict]) -> dict:
    powers = list(map(lambda mage: mage["power"], mages))

    return {
        "max_power": max(powers),
        "min_power": min(powers),
        "avg_power": round(sum(powers) / len(powers), 2)
    }


def main() -> None:
    try:
        artifacts = [
            {"name": "Fire Staff", "power": 92, "type": "weapon"},
            {"name": "Crystal Orb", "power": 85, "type": "orb"},
            {"name": "Shadow Cloak", "power": 78, "type": "armor"},
            {"name": "Thunder Blade", "power": 95, "type": "weapon"},
        ]

        mages = [
            {"name": "Alex", "power": 75, "element": "fire"},
            {"name": "Jordan", "power": 90, "element": "water"},
            {"name": "Riley", "power": 60, "element": "earth"},
            {"name": "Morgan", "power": 85, "element": "air"},
        ]

        spells = ["fireball", "heal", "shield"]

        print("Testing artifact sorter...")
        sorted_artifacts = artifact_sorter(artifacts)
        print(f"{sorted_artifacts[0]['name']} "
              f"({sorted_artifacts[0]['power']} power)"
              f" comes before {sorted_artifacts[1]['name']}"
              f"({sorted_artifacts[1]['power']} power)")

        print("\nTesting power filter...")
        powerful_mages = power_filter(mages, 80)
        print(f"Mages with power >= 80: {[m['name'] for m in powerful_mages]}")

        print("\nTesting spell transformer...")
        transformed = spell_transformer(spells)
        print(" ".join(transformed))

        print("\nTesting mage stats...")
        stats = mage_stats(mages)
        print(f"Max power: {stats['max_power']}")
        print(f"Min power: {stats['min_power']}")
        print(f"Avg power: {stats['avg_power']}")
    except Exception as e:
        print(e)
        return
    else:
        print("all good !")


if __name__ == "__main__":
    main()
