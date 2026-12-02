"""Miso-Butter Golden Fried Rice — a make.fun bounty entry.

One complete fried rice recipe that turns a plain bowl of cold cooked
rice into a seriously upgraded fried rice. The program writes the
recipe text exactly to ``<OUTPUT_DIR>/entry.txt`` (default /output),
where OUTPUT_DIR is read from the environment. The text is kept under
1000 characters so it passes the entry gate.
"""

import os
from pathlib import Path

RECIPE = (
    "Golden miso-butter fried rice: miso-butter glaze turns plain rice nutty and smoky.\n"
    "SAUCE: 1 tbsp soy, 1 tbsp oyster sauce, 1 tbsp miso, 1 tsp kecap manis, 1 tsp sesame oil.\n"
    "NEED: 3 cups cold day-old rice; 150g lap cheong (or shrimp); 2 eggs; 1/2 cup peas; 1/2 cup carrot; 3 spring onions; 3 garlic cloves; 1 tbsp ginger; 1 tsp chilli flakes; 1 tbsp butter.\n"
    "1. Wok HIGH 2 min till smoking. Oil in; fry garlic, ginger, chilli 30 sec.\n"
    "2. Lap cheong in; fry 2 min till crisp. Push aside; scramble eggs 45 sec.\n"
    "3. Butter in, then rice. Spread flat; fry 3 min, toss.\n"
    "4. Sauce round the wok edge, not on rice; toss 2 min till glossy.\n"
    "5. Peas, carrot, onions in; toss 1 min. Serve hot.\n"
    "VARIATIONS: (1) Kimchi fire: 1/2 cup kimchi + 1 tsp gochujang for lap cheong. (2) Pineapple crunch: 1/2 cup pineapple + 2 tbsp cashews, step 5.\n"
    "TIPS: (1) Cold day-old rice only; warm rice steams and clumps. (2) Hottest wok, small batches; crowding steams. (3) Sauce on the wok edge, never on the rice, or it turns soggy."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
