from ex3 import TransformCreatureFactory


def main() -> None:
    factory = TransformCreatureFactory()
    creature_base = factory.create_base()
    creature_evolved = factory.create_evolved()

    print("Testing Creature with transform capability")
    print(" base:")
    print(creature_base.describe())
    print(creature_base.attack())

    print(creature_base.transform())
    print(creature_base.attack())
    print(creature_base.revert())

    print(" evolved:")
    print(creature_evolved.describe())
    print(creature_evolved.attack())

    print(creature_evolved.transform())
    print(creature_evolved.attack())
    print(creature_evolved.revert())


if __name__ == "__main__":
    main()
