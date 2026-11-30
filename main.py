"""Donut Duel: resep donat lengkap dari 1 kg tepung protein tinggi.
Menulis satu teks resep (924 karakter) ke /output/entry.txt."""
import os

RECIPE = """1 kg High-Protein Flour Donuts (about 40 donuts, 50 g each)
Ingredients: 1000 g high-protein flour, 100 g sugar, 11 g instant yeast, 4 egg yolks, 450 ml cold milk, 100 g butter, 10 g salt, oil for frying.
Method: 1. Mix flour, sugar, yeast and salt. 2. Add yolks and cold milk, knead until half smooth. 3. Add butter, knead until smooth, elastic and not sticky (thin dough does not tear). 4. Cover and rest 45-60 min until doubled. 5. Punch down, weigh 50 g each, shape, make a hole, rest 20-30 min. 6. Fry on low heat at 170°C, 2-3 min per side until golden, flip once. 7. Drain on a wire rack.
Toppings: 1) Powdered sugar. 2) Milk glaze: 80 g powdered sugar + 2 tbsp milk, stir thick, dip.
Tips: 1) Keep oil at 170°C and do not crowd the pan so they stay not greasy. 2) Let them rise fully before frying. 3) Store in a closed container once cool to stay soft. Result: soft, fine crumb, balanced sweet-savory, smooth crust."""


def main():
    assert 1 <= len(RECIPE) <= 1000, "resep harus 1-1000 karakter"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
