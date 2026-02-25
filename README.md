# Big Data Technology - Praktikum 1
## Setup Environment & Git Workflow

**Nama:** Helma Afifah
**NIM:** 230104040215 
**Prodi:** Teknologi Informasi  
**Universitas:** UIN Antasari Banjarmasin  
**Mata Kuliah:** Big Data Technology  
**Dosen:** Muhayat, M.IT  

---

## Deskripsi Project

Project ini merupakan hasil praktikum pertama mata kuliah Big Data Technology.
Fokus praktikum adalah membangun fondasi lingkungan kerja Data Engineer modern
menggunakan stack teknologi industri yang digunakan di startup dan perusahaan teknologi.

---

## Technology Stack

| Teknologi | Versi | Fungsi |
|-----------|-------|--------|
| Python | 3.10.11 | Bahasa pemrograman utama |
| PySpark | 3.3.0 | Distributed data processing |
| MongoDB Atlas | Cloud M0 | Cloud database NoSQL |
| Git & GitHub | - | Version control |
| VS Code | - | Code editor |

---

## Struktur Project

```
bigdata-project1-230104040214/
│
├── data/               # Folder untuk dataset
├── cloud_storage/      # Simulasi cloud storage
├── scripts/            # Script Python
│   ├── simple_job.py   # Spark job sederhana
│   └── test_mongo.py   # Test koneksi MongoDB
├── notebooks/          # Jupyter notebooks
├── reports/            # Laporan hasil analisis
├── requirements.txt    # Daftar library
└── README.md           # Dokumentasi project
```

---

## Cara Menjalankan

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Python untuk PySpark (Windows)
```powershell
$env:PYSPARK_PYTHON="C:\Users\ACER\AppData\Local\Programs\Python\Python310\python.exe"
```

### 3. Jalankan Spark Job
```bash
python scripts/simple_job.py
```

### 4. Test Koneksi MongoDB
```bash
python scripts/test_mongo.py
```

---

## Hasil Spark Job

```
+--------+----------+
|category|sum(value)|
+--------+----------+
|       A|        40|
|       B|        20|
+--------+----------+
```

---

## Arsitektur

```
Local Development (VS Code)
        ↓
Spark Processing Engine (PySpark 3.3.0)
        ↓
Cloud Database (MongoDB Atlas)
        ↓
Version Control (GitHub)
```

---

## Insight Praktikum

Praktikum 1 ini membangun fondasi sebagai Data Engineer:
- Environment reproducibility
- Cloud readiness  
- Distributed computing mindset
- Professional workflow

> "Fondasi yang kuat adalah kunci karier Big Data yang sukses."
