# Loyiha tuzilmasi

[← README](../README.md) · [Papkalar](#papkalar) · [Fayllar](#fayllar) · [Ma'lumot oqimi](#malumot-oqimi) · [Modullar bog'liqligi](#modullar-bogliqligi) · [Qayerni o'zgartirish kerak](#qayerni-ozgartirish-kerak)

Bu hujjat repodagi har bir papka va fayl nima uchun kerakligini va ular bir-biri bilan qanday ishlashini tushuntiradi.

## Papkalar

```
Fraudulent-transaction-detector/
├── fraud_detection.py          # ishga tushirish fayli (GUI yoki --headless)
├── fraud_detector/             # dasturning butun kodi (Python paketi)
│   ├── __main__.py             # buyruq qatori: python -m fraud_detector
│   ├── config.py               # model nomlari, random_state, papka yo'llari
│   ├── theme.py                # ranglar va matplotlib uslubi
│   ├── data.py                 # CSV o'qish, train/test, miqyoslash, SMOTE
│   ├── models.py               # 5 ta modelni yaratish va baholash
│   ├── pipeline.py             # oynasiz to'liq tahlil (--headless)
│   ├── reports/                # 10 ta grafik va matnli xulosa
│   │   ├── common.py           #   grafik fayl nomlari va saqlash
│   │   ├── eda.py              #   01–04: ma'lumotni o'rganish grafiklari
│   │   ├── evaluation.py       #   05–10: modellarni baholash grafiklari
│   │   └── summary.py          #   natijalar_xulosa.txt
│   └── gui/                    # Tkinter oynalari
│       ├── app.py              #   asosiy oyna: sozlamalar, log, jarayon
│       ├── gallery.py          #   grafiklar galereyasi
│       └── real_test.py        #   bitta tranzaksiyani 5 model bilan tekshirish
├── tests/                      # unittest testlari (sun'iy ma'lumotda)
├── scripts/                    # yordamchi skriptlar (banner yaratish)
├── data/                       # creditcard.csv shu yerga qo'yiladi (repoda yo'q)
├── docs/                       # hujjatlar va README rasmlari
│   ├── STRUCTURE.md            #   shu hujjat
│   └── images/                 #   banner.png, charts/, gui/
├── results/                    # dastur natijalari (avtomatik yaratiladi, gitga kirmaydi)
├── requirements.txt            # kerakli kutubxonalar
├── LICENSE                     # MIT litsenziya
├── README.md                   # o'zbekcha tavsif
└── README.ru.md                # ruscha tavsif
```

## Fayllar

### Ildizdagi fayllar

| Fayl | Vazifasi |
|---|---|
| `fraud_detection.py` | Eng oddiy ishga tushirish usuli. Ichida faqat `fraud_detector/__main__.py` dagi `main()` chaqiriladi. |
| `requirements.txt` | pip uchun kutubxonalar ro'yxati. Tepasida sinalgan versiyalar izoh sifatida yozilgan. |
| `.gitignore` | `data/*.csv`, `results/`, `__pycache__/` va virtual muhitlarni gitdan chiqaradi. |
| `LICENSE` | MIT litsenziya, © 2026 Axmatov Boburjon. |

### `fraud_detector/` — dastur kodi

| Fayl | Nima bor | Kim ishlatadi |
|---|---|---|
| `__main__.py` | `--csv`, `--out`, `--headless`, `--models`, `--no-smote`, `--test-size` parametrlari. GUI yoki `pipeline.run_analysis` ni ishga tushiradi. | `fraud_detection.py`, `python -m fraud_detector` |
| `config.py` | `MODEL_NAMES`, `RANDOM_STATE = 42`, `DEFAULT_CSV` (`data/creditcard.csv`), `get_output_dir()` (`--out` → `FRAUD_OUTPUT_DIR` → `results/`). | hamma modullar |
| `theme.py` | GitHub dark ranglari, har bir modelning rangi (`MODEL_COLORS`), matplotlib'ni `Agg` rejimiga o'tkazish va uslubi. | `reports/`, `gui/` |
| `data.py` | `load_csv` (31 ta ustunni tekshiradi), `split_and_scale` (stratified bo'lish, `Time` va `Amount` uchun scaler faqat train'ga), `scale_input`, `apply_smote`. | `pipeline.py`, `gui/app.py`, `gui/real_test.py` |
| `models.py` | `get_model` (5 model, SMOTE'dan keyin qo'shimcha og'irliksiz), `evaluate` (ROC-AUC, PR-AUC, F1, Precision, Recall, Accuracy), `pick_winner` (ROC-AUC bo'yicha). | `pipeline.py`, `gui/app.py` |
| `pipeline.py` | `run_analysis()`: o'qish → bo'lish → SMOTE → o'rgatish → baholash → grafiklar → `natijalar_xulosa.txt` va `metrics.json`. | `--headless`, testlar |

### `fraud_detector/reports/` — natija fayllari

| Fayl | Yaratadigan fayllar |
|---|---|
| `common.py` | `PLOT_FILES` ro'yxati (10 ta fayl nomi) va PNG saqlash funksiyasi. |
| `eda.py` | `01_dataset_overview.png`, `02_missing_and_distribution.png`, `03_correlation_heatmap.png`, `04_smote_comparison.png` |
| `evaluation.py` | `05_all_models_comparison.png`, `06_roc_curves.png`, `07_confusion_matrices.png`, `08_feature_importance.png`, `09_winner_model_deep.png`, `10_final_summary.png` |
| `summary.py` | `natijalar_xulosa.txt` |
| `__init__.py` | Hammasini bitta joydan chaqirish uchun: `from fraud_detector import reports`. |

### `fraud_detector/gui/` — Tkinter oynalari

| Fayl | Vazifasi |
|---|---|
| `app.py` | Asosiy oyna. Og'ir hisob-kitob fon oqimida ishlaydi, oyna esa navbat (`queue`) orqali xavfsiz yangilanadi. 10 qadamni log bilan ko'rsatadi. |
| `gallery.py` | `results/` dagi 10 ta grafikni tafsiri bilan ko'rsatadi. |
| `real_test.py` | Test to'plamidan normal yoki fraud tranzaksiya oladi va 5 modelning ovozini ko'rsatadi. |

### Boshqa papkalar

| Papka | Nima bor |
|---|---|
| `tests/` | `helpers.py` (sun'iy creditcard jadvali), `test_data.py`, `test_models.py`, `test_pipeline.py`. Haqiqiy dataset kerak emas. |
| `scripts/` | `make_banner.py`: `docs/images/banner.png` ni kod bilan chizadi (faqat Pillow kerak). |
| `data/` | `README.md` da Kaggle'dan yuklash yo'li. `creditcard.csv` (150 MB) gitga kirmaydi. |
| `docs/images/` | `banner.png`, `charts/` (README'dagi grafiklar), `gui/` (dastur oynalari skrinshotlari). |
| `results/` | Dastur har ishga tushganda shu yerga yozadi. Gitga kirmaydi. |

## Ma'lumot oqimi

```
data/creditcard.csv
        │
        ▼
data.load_csv ──► reports.eda (01–03)
        │
        ▼
data.split_and_scale        80% train / 20% test, stratified, random_state=42
        │                   scaler faqat train'ga o'rgatiladi
        ▼
data.apply_smote            faqat train: 227,845 → 454,902 qator
        │                   ──► reports.eda (04)
        ▼
models.get_model ×5 ──► fit ──► models.evaluate (test to'plamida, threshold 0.5)
        │
        ▼
models.pick_winner          ROC-AUC bo'yicha
        │
        ▼
reports.evaluation (05–10) + reports.summary ──► results/
```

GUI ham, `--headless` ham aynan shu funksiyalardan foydalanadi, shuning uchun ikkalasi bir xil natija beradi.

## Modullar bog'liqligi

```
fraud_detection.py ──► __main__ ──┬──► pipeline ──┬──► data ──► config
                                  │               ├──► models ──► config
                                  │               └──► reports ──► theme
                                  └──► gui.app ───┬──► data, models, reports, theme
                                                  ├──► gui.gallery ──► reports, theme
                                                  └──► gui.real_test ──► data, theme
```

`data.py`, `models.py` va `config.py` matplotlib va tkinter'ga bog'liq emas, ularni boshqa loyihada alohida ishlatish mumkin.

## Qayerni o'zgartirish kerak

| Nima qilmoqchisiz | Qaysi fayl |
|---|---|
| Yangi model qo'shish | `config.py` (`MODEL_NAMES`), `models.py` (`get_model`), `theme.py` (`MODEL_COLORS`) |
| Model parametrlarini o'zgartirish | `models.py` |
| Test ulushi yoki SMOTE'ni boshqarish | `--test-size`, `--no-smote` parametrlari yoki GUI sozlamalari |
| Yangi grafik qo'shish | `reports/eda.py` yoki `reports/evaluation.py`, keyin `reports/common.py` dagi `PLOT_FILES` |
| Ranglarni o'zgartirish | `theme.py` |
| Natijalar papkasi | `--out` yoki `FRAUD_OUTPUT_DIR` muhit o'zgaruvchisi |
| Banner rasmini qayta yaratish | `python scripts/make_banner.py` |
