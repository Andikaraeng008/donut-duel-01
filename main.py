"""Donut Duel: resep donat lengkap dari 1 kg tepung protein tinggi.
Menulis satu teks resep (881 karakter) ke /output/entry.txt."""
import os

RECIPE = """Donat Empuk 1 Kg Tepung Protein Tinggi (hasil ±40 donat @50 g)
Bahan: 1000 g tepung terigu protein tinggi, 100 g gula pasir, 11 g ragi instan, 4 kuning telur, 450 ml susu cair dingin, 100 g mentega, 10 g garam, minyak goreng secukupnya.
Cara: 1. Campur tepung, gula, ragi, dan garam. 2. Tuang kuning telur dan susu dingin, uleni sampai setengah kalis. 3. Masukkan mentega, uleni sampai kalis elastis, tidak lengket di tangan, adonan tipis tidak sobek. 4. Tutup kain, diamkan 45-60 menit sampai mengembang 2x lipat. 5. Kempiskan, timbang @50 g, bulatkan, lubangi tengah, diamkan 20-30 menit sampai mengembang. 6. Tes suhu minyak: celupkan sumpit kayu, keluar gelembung halus berarti pas (170°C). Goreng api kecil 2-3 menit per sisi sampai kuning keemasan, balik sekali saja. 7. Tiriskan, taburi gula halus atau glaze. Hasil: empuk, berserat halus, gurih-manis seimbang, kulit mulus."""


def main():
    assert 1 <= len(RECIPE) <= 1000, "resep harus 1-1000 karakter"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
