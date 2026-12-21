<p align="center">
  <img src="docs/images/banner.png" alt="Fraudulent Transaction Detector — обнаружение мошенничества с кредитными картами" width="100%">
</p>

<p align="center">
  <a href="README.md">O'zbekcha</a> · <b>Русский</b>
</p>

<p align="center">
  <a href="#о-проекте">О проекте</a> ·
  <a href="#результаты">Результаты</a> ·
  <a href="#окна-программы">Окна программы</a> ·
  <a href="#установка">Установка</a> ·
  <a href="#запуск">Запуск</a> ·
  <a href="#как-это-работает">Как это работает</a> ·
  <a href="#структура-проекта">Структура</a> ·
  <a href="#датасет">Датасет</a> ·
  <a href="#тесты">Тесты</a> ·
  <a href="#изменения">Изменения</a> ·
  <a href="#лицензия">Лицензия</a>
</p>

## О проекте

Учебный проект по обнаружению мошеннических (fraud) транзакций по кредитным картам. Предмет «Интеллектуальный анализ данных», вариант 4.

- **5 моделей:** Logistic Regression, Decision Tree, Random Forest, XGBoost, LightGBM.
- **Несбалансированные данные:** мошенничество составляет всего 0.173%, поэтому к обучающей части применяется SMOTE.
- **Tkinter GUI:** журнал процесса из 10 шагов, галерея из 10 графиков и окно «Real Test».
- **Режим без окна:** с `--headless` все шаги выполняются в терминале.

## Результаты

Цифры ниже получены запуском кода из этого репозитория на [Kaggle creditcard.csv](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) (Python 3.12, последняя проверка 2026-12-21):

`python fraud_detection.py --headless` · тестовая доля 20% (stratified) · `random_state=42` · SMOTE только на train · порог 0.5

Тестовая выборка: 56,962 транзакции, из них 98 мошеннических.

| Модель | ROC-AUC | PR-AUC | Precision | Recall | F1 | Найдено fraud | Ложные срабатывания |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Random Forest** ★ | **0.9799** | 0.8307 | 0.5321 | 0.8469 | 0.6535 | 83 / 98 | 73 |
| XGBoost | 0.9774 | **0.8556** | **0.6176** | 0.8571 | **0.7179** | 84 / 98 | 52 |
| Logistic Regression | 0.9701 | 0.7149 | 0.0586 | **0.9184** | 0.1102 | 90 / 98 | 1,445 |
| LightGBM | 0.9685 | 0.8111 | 0.4508 | 0.8878 | 0.5979 | 87 / 98 | 106 |
| Decision Tree | 0.8950 | 0.4262 | 0.0790 | 0.8061 | 0.1439 | 79 / 98 | 921 |

★ Программа выбирает победителя по ROC-AUC. По PR-AUC, Precision и F1 впереди XGBoost: у него меньше ложных срабатываний.

Accuracy в таблице нет, потому что на этом датасете она вводит в заблуждение: модель, которая называет все транзакции «нормальными», тоже получает 99.83%.

<p align="center"><img src="docs/images/charts/05_all_models_comparison.png" alt="Сравнение всех моделей" width="100%"></p>
<p align="center"><img src="docs/images/charts/07_confusion_matrices.png" alt="Матрицы ошибок всех моделей" width="100%"></p>
<p align="center"><img src="docs/images/charts/06_roc_curves.png" alt="ROC и Precision-Recall кривые" width="100%"></p>

<details>
<summary>Другие графики</summary>

<p align="center"><img src="docs/images/charts/01_dataset_overview.png" alt="Обзор датасета" width="100%"></p>
<p align="center"><img src="docs/images/charts/04_smote_comparison.png" alt="До и после SMOTE" width="100%"></p>
<p align="center"><img src="docs/images/charts/08_feature_importance.png" alt="Важность признаков" width="100%"></p>
<p align="center"><img src="docs/images/charts/10_final_summary.png" alt="Итоговый вывод" width="100%"></p>

</details>

Подписи на графиках и в окнах программы на узбекском языке.

## Окна программы

| Главное окно | Галерея | Real Test |
|---|---|---|
| <img src="docs/images/gui/done.png" alt="Главное окно"> | <img src="docs/images/gui/gallery.png" alt="Галерея"> | <img src="docs/images/gui/realtest.png" alt="Real Test"> |

Скриншоты сделаны в Linux, поэтому шрифты и цвета в Windows или macOS могут немного отличаться.

## Установка

Нужен Python 3.9 или новее (проверено на Python 3.12).

```bash
git clone https://github.com/AxmatovB/Fraudulent-transaction-detector.git
cd Fraudulent-transaction-detector
python -m venv .venv
```

Активируйте виртуальное окружение:

```bash
# Linux / macOS
source .venv/bin/activate
```

```cmd
:: Windows
.venv\Scripts\activate
```

Установите библиотеки:

```bash
pip install -r requirements.txt
```

Для GUI нужен tkinter. В установщике python.org для Windows и macOS он уже есть. В Linux и в Python из Homebrew он ставится отдельно:

```bash
sudo apt-get install python3-tk   # Ubuntu / Debian
brew install python-tk            # macOS (Homebrew Python)
```

Затем скачайте `creditcard.csv` с Kaggle и положите в папку `data/` ([data/README.md](data/README.md)).

## Запуск

**GUI:**

```bash
python fraud_detection.py
```

Если есть `data/creditcard.csv`, он выбирается автоматически. Если нет, укажите файл кнопкой «creditcard.csv Tanlash».

1. Выберите модели и тестовую долю, включите или выключите SMOTE.
2. Нажмите «TAHLILNI BOSHLASH». Журнал объясняет каждый шаг.
3. После окончания откройте «GALEREYANI OCHISH» и посмотрите 10 графиков с пояснениями.
4. В «REAL TEST» возьмите нормальную или мошенническую транзакцию из тестовой выборки и посмотрите голоса 5 моделей.

**Режим без окна:**

```bash
python fraud_detection.py --headless
python fraud_detection.py --headless --csv path/to/creditcard.csv --out natijalar/
python fraud_detection.py --headless --models XGBoost LightGBM --no-smote --test-size 0.3
```

Вместо `python fraud_detection.py` можно писать `python -m fraud_detector`, параметры те же.

По умолчанию результаты записываются в папку `results/` (меняется через `--out` или `FRAUD_OUTPUT_DIR`):

| Файл | Содержимое |
|---|---|
| `01_dataset_overview.png` | Распределение классов, время и суммы |
| `02_missing_and_distribution.png` | Пропуски, распределение V1–V6 |
| `03_correlation_heatmap.png` | Корреляция V1–V14, Amount, Time, Class |
| `04_smote_comparison.png` | До и после SMOTE, PCA 2D |
| `05_all_models_comparison.png` | Метрики 5 моделей |
| `06_roc_curves.png` | ROC и Precision-Recall кривые |
| `07_confusion_matrices.png` | Матрица ошибок каждой модели |
| `08_feature_importance.png` | Топ-20 признаков для RF, XGBoost, LightGBM |
| `09_winner_model_deep.png` | Модель-победитель: анализ порога, радар, таблица |
| `10_final_summary.png` | Итоговый вывод |
| `natijalar_xulosa.txt` | Все метрики в текстовом виде |
| `metrics.json` | Метрики в JSON (только `--headless`) |

На тестовом компьютере полный анализ в `--headless` занял около 80 секунд. Время зависит от процессора. GUI специально делает паузы между шагами, чтобы журнал было удобно читать, поэтому он медленнее.

## Как это работает

1. **Чтение:** CSV загружается, проверяется наличие 31 нужного столбца.
2. **EDA:** пропуски, дубликаты, распределение классов и статистика сумм.
3. **Разбиение и масштабирование:** stratified train/test. `StandardScaler` для `Time` и `Amount` обучается только на train.
4. **SMOTE:** применяется только к train (227,845 → 454,902 строк). Тестовая выборка остаётся с реальным распределением.
5. **Модели:** после SMOTE классы равны, поэтому дополнительный вес не задаётся. Если SMOTE выключен, используются `class_weight="balanced"` и `scale_pos_weight`.
6. **Оценка:** ROC-AUC, PR-AUC, F1, Precision, Recall, Accuracy и матрица ошибок.
7. **Графики и вывод:** 10 PNG и текстовый отчёт.

## Структура проекта

```
Fraudulent-transaction-detector/
├── fraud_detection.py      # запуск: GUI или --headless
├── fraud_detector/         # код программы
│   ├── config.py           # названия моделей, random_state, папки
│   ├── theme.py            # цвета и стиль графиков
│   ├── data.py             # чтение, train/test, масштабирование, SMOTE
│   ├── models.py           # 5 моделей, оценка, выбор победителя
│   ├── pipeline.py         # полный анализ без окна
│   ├── reports/            # 10 графиков и текстовый вывод
│   └── gui/                # главное окно, галерея, Real Test
├── tests/                  # тесты (на синтетических данных)
├── scripts/make_banner.py  # пересоздание баннера
├── data/                   # сюда кладётся creditcard.csv
├── docs/                   # STRUCTURE.md и картинки для README
├── requirements.txt
└── LICENSE
```

Что делает каждый файл, по какому пути идут данные и какой файл менять, чтобы добавить модель или график, описано в [docs/STRUCTURE.md](docs/STRUCTURE.md) (на узбекском).

## Датасет

[Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud), ULB Machine Learning Group, Kaggle.

| Свойство | Значение |
|---|---|
| Транзакции | 284,807 (2 дня, `Time` 0–172,792 секунд) |
| Мошеннические | 492 (0.173%) |
| Столбцы | `Time`, `V1`–`V28` (PCA), `Amount`, `Class` |
| Пропуски | 0 |
| Полностью повторяющиеся строки | 1,081 |
| Средняя сумма | обычные $88.29, fraud $122.21 |
| Медианная сумма | обычные $22.00, fraud $9.25 |

Эти значения посчитаны по самому файлу. Файл весит 150 MB, поэтому в репозиторий не добавлен.

## Тесты

```bash
python -m unittest discover -s tests -v
```

Тесты работают на синтетических данных за несколько секунд, настоящий датасет не нужен. Они проверяют, что scaler обучается только на train, что после SMOTE вес не задаётся дважды, что неверный CSV отклоняется и что полный анализ создаёт 10 графиков.

## Изменения

**v2.1 (2026-12-21)**

- Код разделён по темам: `data.py`, `models.py`, `theme.py`, `reports/` (графики), `pipeline.py`.
- Добавлен запуск через `python -m fraud_detector`.
- Тесты разделены на `test_data.py`, `test_models.py` и `test_pipeline.py`.
- Картинки README разложены в `docs/images/charts/` и `docs/images/gui/`, баннер обновлён.
- Добавлены [docs/STRUCTURE.md](docs/STRUCTURE.md) и этот русский README.

**v2.0 (2026-12-18)**

- `StandardScaler` теперь обучается только на train. Раньше он обучался на всём датасете, и тестовые данные просачивались в обучение.
- После SMOTE класс fraud больше не усиливается второй раз. Раньше XGBoost получал `scale_pos_weight≈577` и давал много ложных срабатываний. При этой настройке Precision у XGBoost вырос с 0.2464 до 0.6176, F1 с 0.3848 до 0.7179, а ROC-AUC изменился с 0.9800 до 0.9774.
- GUI больше не обновляется из фонового потока (Tkinter не потокобезопасен). Это убирает случайные зависания и ошибки.
- При повторном анализе старые модели и графики очищаются.
- Примеры для «Real Test» берутся из тестовой выборки, которую модели не видели при обучении.
- В выводе правильно указывается состояние SMOTE, при Precision = 0 ошибки нет.
- Обновлены устаревшие параметры (`use_label_encoder`, `boxplot(labels=)`, `C` у LogisticRegression).
- Один файл на 2,400 строк разделён на пакет `fraud_detector/`, добавлены режим `--headless`, тесты, `requirements.txt`, `.gitignore` и лицензия.
- Результаты пишутся не в `Desktop/Test/`, а в папку `results/` внутри проекта.

## Лицензия

[MIT](LICENSE) © 2026 Axmatov Boburjon
