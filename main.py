"""Donut Duel: resep donat lengkap dari 1 kg tepung protein tinggi.
Menulis satu teks resep (992 karakter) ke /output/entry.txt."""
import os

RECIPE = """Donat Empuk 1 kg Tepung Protein Tinggi

Bahan: 1000 g tepung protein tinggi, 12 g ragi instan, 120 g gula, 15 g garam, 3 telur 150 g, 420 ml susu hangat, 80 g mentega, 1 sdt vanili.

Cara: 1) Ragi + 1 sdm gula + 100 ml susu hangat, diamkan 10 menit hingga berbusa. 2) Campur tepung, gula, garam, telur, 320 ml susu, ragi, uleni 8 menit hingga kalis. 3) Tambah mentega, vanili, uleni 10 menit hingga elastis. 4) Bulatkan, tutup, diamkan 60-90 menit hingga 2x lipat. 5) Kempiskan, gilas 1,5 cm, cetak, diamkan 30-45 menit hingga ringan. 6) Goreng 170-175°C, 60-90 detik per sisi, hingga keemasan, tiriskan di rak kawat (36 donat @50 g).

Topping: 1) Glaze: 150 g gula halus + 3 sdm susu + vanili. 2) Cokelat 200 g + meses.

Tips: 1) Goreng 170-175°C, jangan terlalu banyak sekaligus agar minyak tidak dingin, donat tidak berminyak. 2) Proofing kedua maks. 45 menit, lebih dari itu donat kempes. 3) Istirahatkan adonan 10 menit usai diuleni agar gluten rileks, tiriskan di rak kawat biar lembut."""


def main():
    assert 1 <= len(RECIPE) <= 1000, "resep harus 1-1000 karakter"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
