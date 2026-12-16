from pathlib import Path


STEPS = (
    "1. Minutes 0-3: Divide the full pot between two pots. Per 4 cups original soup, add 2 cups boiling water. Heat both to a simmer.",
    "2. Meanwhile, per 4 cups original soup, peel and dice 1 medium potato into 1/2-inch cubes; add. Simmer 12-15 minutes, until tender. Keep potatoes in the soup.",
    "3. Taste a cooled spoonful. Still salty? Add hot water, 1/2 cup at a time, tasting again. Per 4 cups original soup, stir in 1 teaspoon unsalted butter and 1/4 teaspoon lemon juice. Serve by minute 20.",
)
WHY = "Why: Water dilutes salt; potatoes add unsalted bulk; butter and lemon balance flavor, not salt."
TEXT = "\n".join((*STEPS, WHY))


def main():
    assert 1 <= len(TEXT) <= 780
    assert len(TEXT.encode("utf-8")) <= 780
    assert len(TEXT.split()) <= 120
    assert TEXT.strip(), "Entry must not be whitespace only"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
