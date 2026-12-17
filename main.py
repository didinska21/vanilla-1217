"""Vanilla coffee room scent recipe, written to the entry file."""

from pathlib import Path

# A simmer pot: exact quantities first, method second, scent last.
RECIPE_HEAD = (
    "Vanilla Coffee Simmer — room scent only, never on skin. "
    "One pot, about 500 ml: 500 ml water, 30 g coffee beans lightly "
    "crushed, 15 g uncooked rice, 10 g brown sugar, 5 g cocoa powder, "
    "5 ml vanilla extract, 5 g orange peel (pith off), 1 g cinnamon, "
    "1 g fine salt. "
)
METHOD = (
    "1) Toast rice, coffee and cinnamon in a dry saucepan 60 seconds "
    "until nutty. "
    "2) Add water, sugar, cocoa, peel and salt; bring to a bare "
    "simmer, stir in vanilla, hold at the lowest simmer, lid ajar, "
    "20 minutes. Top up with 100 ml hot water below 400 ml; never "
    "leave unattended or let it boil dry. "
    "3) Strain, cool, refrigerate up to 2 days; re-simmer 250 ml "
    "for 15 minutes. "
    "Scent: café crème brûlée — vanilla first, coffee beneath, cocoa "
    "depth, clean orange lift; toasted rice and salt keep it cosy, "
    "not sweet-shop."
)


def entry() -> str:
    """Return the recipe (776 characters)."""
    return RECIPE_HEAD + METHOD


def main() -> None:
    """Write the entry to /output/entry.txt, no trailing newline."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
