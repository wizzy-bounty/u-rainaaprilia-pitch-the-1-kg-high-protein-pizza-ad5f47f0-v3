import os

TEXT = "Start with the dough doing protein work: blend 180g cottage cheese with 40g Greek yogurt, then knead in 230g strong bread flour, 5g yeast, 5g salt and 10g olive oil; rest 25 minutes and press into a tray. Spread 90g tomato passata with oregano, then add 170g mozzarella, 220g sliced cooked chicken breast, 20g sweet pepper and 30g Parmesan. Bake at 240°C for 12–14 minutes until the rim is crisp and the cheese freckles brown. The full kilo lands at about 171g protein, but eats like pizza night, not a supplement."


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
