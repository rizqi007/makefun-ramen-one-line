ENTRY = (
    "Simmer chicken wings, ginger and scallion whites 2h; season 400ml "
    "with 2 tbsp soy-mirin ajitama marinade, boil thin noodles 90s, top "
    "with that egg, chashu and scallions, finish with burnt garlic oil."
)


def main() -> None:
    print(ENTRY)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
