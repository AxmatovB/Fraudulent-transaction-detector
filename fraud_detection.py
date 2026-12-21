"""
Kredit karta firibgarligini aniqlash — ishga tushirish fayli.

    python fraud_detection.py                     # grafik oyna (GUI)
    python fraud_detection.py --csv data/creditcard.csv
    python fraud_detection.py --headless          # oynasiz, terminalda

Xuddi shu buyruqlar `python -m fraud_detector ...` ko'rinishida ham ishlaydi.
Barcha kod fraud_detector/ papkasida, tuzilma: docs/STRUCTURE.md
"""
from fraud_detector.__main__ import main

if __name__ == "__main__":
    main()
