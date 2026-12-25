# rute-evakuasi-tsunami-terpendek

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Bencana%20%26%20Kebencanaan-F97316?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Pencarian rute evakuasi tsunami terpendek dari jaringan jalan (GraphML) ke shelter terdekat memakai implementasi Dijkstra dan A* dari nol, dengan biaya berbobot risiko bahaya.

![Preview rute-evakuasi-tsunami-terpendek](assets/preview.png)

## Struktur Proyek

```
rute-evakuasi-tsunami-terpendek/
├── .gitignore
├── README.md
├── requirements.txt
├── data/
│   ├── road_network.graphml
│   ├── shelter_points.geojson
├── output/
│   ├── evacuation_route.png
├── src/
│   ├── dijkstra_astar.py
│   ├── graph_loader.py
│   ├── map_renderer.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/map_renderer.py
```

Rute dan peta tersimpan di `output/evacuation_route.png`. Node dengan risiko di atas ambang (default 0,85) dihindari.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
