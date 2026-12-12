from pathlib import Path

ENTRY = """Dear Bimo,

I know that sick, hollow feeling — I sold in a panic at 2 a.m. once and watched it climb back by breakfast, down $180 and all my sleep. You didn't lose because you're foolish; you lost because fear was awake and you were tired. So here's the only rule I kept: no decisions after midnight. Write the plan while you're calm, and let calm-you drive. The money may come back slowly. You will come back faster. I'm still here, and so are you.

— Raka"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 700, "letter must fit the 700-character cap"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
