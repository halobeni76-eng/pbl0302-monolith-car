# PBL0302 — Monolith Car CRUD

## Framework
**Python[1]** — Flask

## Deskripsi
Aplikasi CRUD data mobil berbasis monolith menggunakan Flask dan SQLite (`carsweb.db`).

## Database: carsweb.db
Tabel: `tbcars`
```sql
CREATE TABLE tbcars (
  id       INTEGER PRIMARY KEY,
  carname  TEXT NOT NULL,
  carbrand TEXT NOT NULL,
  carmodel TEXT NOT NULL,
  carprice TEXT NOT NULL
);
```

## Instalasi

```bash
cd pbl0302-monolith-car
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Cara Run

```bash
python app.py
```

Buka browser: [http://localhost:5001/cars](http://localhost:5001/cars)

## Endpoint

| Method | Route | Fungsi |
|---|---|---|
| GET | `/cars` | List semua mobil |
| GET | `/cars/add` | Form tambah mobil |
| POST | `/cars/add` | Simpan mobil baru |
| GET | `/cars/edit/<id>` | Form edit mobil |
| POST | `/cars/edit/<id>` | Update data mobil |
| GET | `/cars/delete/<id>` | Hapus mobil |
| GET | `/cars/search?q=` | Cari mobil by brand/model/nama |
