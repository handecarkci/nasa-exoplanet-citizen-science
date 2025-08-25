# NASA Exoplanet Citizen Science – Data Analyst Starter

TR: TESS/Kepler ışık eğrileriyle ötegezegen geçişi analizi için hazır Python + Notebook şablonu.  
EN: Ready-to-use Python + Notebook template for exoplanet transit analysis with TESS/Kepler light curves.

## Features
- lightkurve ile ışık eğrisi indirme ve görselleştirme
- astroquery ile arşivden veri arama
- Box Least Squares (BLS) transit araması
- figures/ klasörüne grafik kaydetme

## Quickstart
### Google Colab
- notebooks/exoplanet_analysis.ipynb dosyasını aç
- Tüm hücreleri çalıştır

### Local
```bash
pip install -r requirements.txt
python src/download_and_analyze.py --target "Kepler-10" --mission "Kepler"
```

---

## 📧 Contact
- Name: **Hande Çarkcı**
- GitHub: https://github.com/handecarkci
- HuggingFace: https://huggingface.co/handecarkci
