# Chinese Porcelain Open Taxonomy (Ming–Qing Marks, Export Wares, Vessel Shapes & Auspicious Rebuses)

[![License: CC BY 4.0](https://img.shields.io/badge/Data%20License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Code License: MIT](https://img.shields.io/badge/Code%20License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Portal](https://img.shields.io/badge/Interactive%20Tools-PorcelainCode.com-1B3B6F.svg)](https://porcelaincode.com)

An open, structured bilingual (English / Chinese) reference dataset for **digital humanities researchers, museum catalogers, antique collectors, and AI/computer-vision developers** working with Yuan, Ming, Qing, and Republic-period Chinese ceramics.

Curated and maintained by **[PorcelainCode](https://porcelaincode.com)** — an educational Chinese porcelain epigraphy, iconography, and non-mark physical authentication reference platform.

---

## Included Open Datasets (`data/`)

| File | Records | Format | Description | Interactive Web Tool |
| :--- | :---: | :---: | :--- | :--- |
| `reign_and_export_marks_sample_60` | **60** | CSV / JSON | Curated benchmark sample of Ming & Qing imperial reign marks, 1891/1921 US Tariff export stamps, and Kangxi symbolic rings (apocryphal risk notes included). | [Full 2,269 Visual Marks Lookup →](https://porcelaincode.com/marks/lookup/) |
| `export_wares_taxonomy` | **16** | CSV / JSON | Bilingual taxonomy of Chinese export ceramic categories (Kraak, Canton Famille Rose / Guangcai, Armorial, Chinese Imari, Grisaille / Encre de Chine, Clobbered, Ormolu-mounted, etc.). | [Export Wares & Glazes Archive →](https://porcelaincode.com/wares/) |
| `western_export_vessel_shapes` | **22** | CSV / JSON | Standard Western custom-ordered export vessel forms (sauceboats, octagonal tureens, reticulated fruit baskets, barber bowls, garnitures) with historical usage & sizing notes. | [22 Vessel Shapes Reference →](https://porcelaincode.com/shapes/) |
| `auspicious_rebus_index_111` | **111** | CSV / JSON | Complete structural index of 111 traditional Chinese porcelain homophone puns (*rebus* / 吉祥谐音), mapping motif combinations to auspicious meanings & typical dynasties. | [Interactive Rebus Pun Decoder →](https://porcelaincode.com/tools/rebus-decoder/) |

> **Looking for the full interactive archive?**
> Visit **[PorcelainCode.com](https://porcelaincode.com)** for the complete **2,269 searchable porcelain marks**, **774 cataloged Yuan/Ming/Qing museum blue-and-white specimens**, **14-point non-mark physical dating tool**, and **free 10-second AI photo pre-screening**.

---

## Quick Utility Script (`scripts/`)

Test US Tariff Act export cutoffs (1891 `CHINA` vs. 1921 `MADE IN CHINA`) and high-risk revival reign marks from the command line:

```bash
python scripts/tariff_mark_dater.py "大清乾隆年制"
python scripts/tariff_mark_dater.py "MADE IN CHINA"
```

---

## Key Epigraphy & Authentication Guides

- [Complete Guide to Reading Chinese Porcelain Marks](https://porcelaincode.com/marks/chinese-porcelain-marks-guide/)
- [Kangxi 4-Character Mark (1662–1722) vs. Guangxu Revival (1875–1908)](https://porcelaincode.com/marks/kangxi-4-character-mark/)
- [Qianlong Seal Mark: Authentic Period vs. 20th-Century Reproductions](https://porcelaincode.com/marks/qianlong-mark-authentic-vs-fake/)
- [Red Seal, CHINA (1891) & MADE IN CHINA (1921) Export Marks](https://porcelaincode.com/marks/red-seal-and-export-marks/)
- [14-Point Non-Mark Physical Dating Checklist](https://porcelaincode.com/tools/physical-dating/)
- [Free 4-Page 60-Second Fake-Spotting Field Guide (PDF)](https://porcelaincode.com/api/free-guide/fake-spotting-card)

---

## Citation

If you use this open taxonomy in academic research, museum cataloging, blog posts, or ML benchmarks, please cite:

```bibtex
@dataset{porcelaincode_open_taxonomy_2026,
  author       = {{PorcelainCode Curatorial Archive}},
  title        = {{Chinese Porcelain Open Taxonomy: Ming–Qing Marks Sample, Export Wares, Western Vessel Shapes, and 111 Auspicious Rebus Index}},
  year         = 2026,
  publisher    = {PorcelainCode},
  version      = {1.0.0},
  url          = {https://porcelaincode.com}
}
```

---

## License & Compliance Boundary

- **Data (`data/`)**: Creative Commons Attribution 4.0 International (**CC-BY-4.0**). Attribution to `PorcelainCode (https://porcelaincode.com)` is required.
- **Code (`scripts/`)**: **MIT License**.
- **Disclaimer**: Provided strictly for educational, epigraphic, and cataloging reference — not a formal Certificate of Authenticity or USPAP appraisal.
