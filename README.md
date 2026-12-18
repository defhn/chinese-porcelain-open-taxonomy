# Chinese Porcelain Open Taxonomy (v1.1.0)
### Complete 6-Vertical Bilingual Reference Dataset: Marks, Physical Authentication, Export Wares, Vessel Shapes, Motifs/Rebuses & Museum Benchmarks

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25368856.svg)](https://doi.org/10.5281/zenodo.25368856)
[![License: CC BY 4.0](https://img.shields.io/badge/Data%20License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Code License: MIT](https://img.shields.io/badge/Code%20License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Portal](https://img.shields.io/badge/Interactive%20Tools-PorcelainCode.com-1B3B6F.svg)](https://porcelaincode.com)

An open, structured bilingual (English / Chinese) reference dataset covering **all 6 core domains of Chinese ceramic scholarship** (430 curated benchmark records across 9 machine-readable CSV/JSON tables), built for **art historians, museum catalogers, antique collectors, and digital humanities / AI researchers**.

Curated and maintained by **[PorcelainCode](https://porcelaincode.com)** — an educational Chinese porcelain epigraphy, iconography, and non-mark physical authentication reference platform.

---

## Included Open Datasets (`data/`) — Covering All 6 Core Verticals

| # | Vertical | Dataset File | Records | Description | Full Interactive Tool on PorcelainCode |
| :-: | :--- | :--- | :---: | :--- | :--- |
| 1 | **Epigraphy & Marks** | `reign_and_export_marks_sample_60` | **60** | Benchmark Ming & Qing reign marks, 1891/1921 US Tariff export stamps & Kangxi double-ring marks with apocryphal warnings. | [2,269 Visual Marks Lookup →](https://porcelaincode.com/marks/lookup/) |
| 2 | **Physical Dating** | `physical_authentication_14_checkpoints` | **14** | 14 non-mark physical authentication criteria (glaze luster/zeiguang, foot-rim cutting, paste, cobalt pooling, overglaze aging). | [14-Point Physical Dating Tool →](https://porcelaincode.com/tools/physical-dating/) |
| 3 | **Revival Forensics** | `kangxi_vs_guangxu_14_point_matrix` | **14** | Side-by-side 14-point matrix separating genuine Kangxi (1662–1722) from Guangxu revival (1875–1908) porcelain. | [Kangxi vs. Guangxu Matrix →](https://porcelaincode.com/authentication/kangxi-vs-guangxu-revival/) |
| 4 | **Export Wares** | `export_wares_taxonomy` | **16** | Bilingual taxonomy of 16 Chinese export ceramic wares (Kraak, Canton Famille Rose / Guangcai, Armorial, Chinese Imari, Grisaille, Clobbered). | [Export Wares Archive →](https://porcelaincode.com/wares/) |
| 5 | **Pigments & Glazes** | `cobalt_pigments_and_glazes` | **17** | 8 historical cobalt pigments (Sumaliqing, Pingdengqing, Zheliao, etc.) & 9 classic glaze/enamel families with fake tells. | [Wares, Cobalt & Glazes →](https://porcelaincode.com/wares/) |
| 6 | **Vessel Shapes** | `western_export_vessel_shapes` | **22** | 22 Western custom-ordered export vessel forms (sauceboats, tureens, barber bowls, garnitures) with usage & sizing benchmarks. | [22 Vessel Shapes Reference →](https://porcelaincode.com/shapes/) |
| 7 | **Motif Dictionary** | `porcelain_motifs_index_151` | **151** | Complete structural index of 151 Chinese porcelain motifs with pinyin, beginner aliases, categories & symbolic meanings. | [151 Motif Encyclopedia →](https://porcelaincode.com/motifs/) |
| 8 | **Auspicious Rebuses** | `auspicious_rebus_index_111` | **111** | Complete index of 111 traditional Chinese homophone puns (*rebus* / 吉祥谐音) linking motif combinations to blessings & eras. | [Interactive Rebus Decoder →](https://porcelaincode.com/tools/rebus-decoder/) |
| 9 | **Museum Archive** | `museum_blue_white_benchmarks_25` | **25** | Metadata index of 25 flagship Yuan, Ming & Qing museum blue-and-white benchmark specimens with dating clues. | [774 Museum Specimens Archive →](https://porcelaincode.com/archive/) |

> **Need the full interactive platform?**
> Visit **[PorcelainCode.com](https://porcelaincode.com)** for the complete **2,269 searchable porcelain marks**, **774 cataloged museum specimens**, **eBay Anti-INAD condition generator**, and **free 10-second AI photo pre-screening**.

---

## Quick Utility Script (`scripts/`)

Screen US Tariff Act export cutoffs (1891 `CHINA` vs. 1921 `MADE IN CHINA`) and high-risk revival reign marks from the command line:

```bash
python scripts/tariff_mark_dater.py "大清乾隆年制"
python scripts/tariff_mark_dater.py "MADE IN CHINA"
```

---

## Key Deep-Dive Guides on PorcelainCode

- [Complete Guide to Reading Chinese Porcelain Marks](https://porcelaincode.com/marks/chinese-porcelain-marks-guide/)
- [Kangxi 4-Character Mark (1662–1722) vs. Guangxu Revival (1875–1908)](https://porcelaincode.com/marks/kangxi-4-character-mark/)
- [Qianlong Seal Mark: Authentic Period vs. 20th-Century Reproductions](https://porcelaincode.com/marks/qianlong-mark-authentic-vs-fake/)
- [Red Seal, CHINA (1891) & MADE IN CHINA (1921) Export Marks](https://porcelaincode.com/marks/red-seal-and-export-marks/)
- [Non-Mark Physical Authentication & Kiln Fritting Guide](https://porcelaincode.com/authentication/fritting-and-glaze-defects/)
- [Classical Narrative Scenes & 400 Ceramic Poems](https://porcelaincode.com/stories/)
- [Free 4-Page 60-Second Fake-Spotting Field Guide (PDF)](https://porcelaincode.com/api/free-guide/fake-spotting-card)

---

## Citation & Official Repository Mirrors

This open dataset is permanently archived across multiple academic & data repositories:

- **Zenodo (CERN) DOI**: [10.5281/zenodo.25368856](https://doi.org/10.5281/zenodo.25368856)
- **Kaggle DOI**: [10.34740/kaggle/dsv/24460276](https://doi.org/10.34740/kaggle/dsv/24460276)
- **Hugging Face DOI**: [10.57967/hf/12548](https://doi.org/10.57967/hf/12548) ([Dataset Page](https://huggingface.co/datasets/gerry168/chinese-porcelain-open-taxonomy))
- **Figshare DOI**: [10.6084/m9.figshare.35388418](https://doi.org/10.6084/m9.figshare.35388418)
- **Internet Archive (4-Page Field Guide PDF)**: [archive.org/details/porcelain-code-60s-fake-spotting-field-guide](https://archive.org/details/porcelain-code-60s-fake-spotting-field-guide)

```bibtex
@dataset{porcelaincode_open_taxonomy_2026,
  author       = {{PorcelainCode Curatorial Archive}},
  title        = {{Chinese Porcelain Open Taxonomy (v1.1.0): 6-Vertical Bilingual Reference Dataset for Marks, Physical Authentication, Export Wares, Vessel Shapes, Motifs/Rebuses & Museum Benchmarks}},
  year         = 2026,
  publisher    = {Zenodo / PorcelainCode},
  version      = {1.1.0},
  doi          = {10.5281/zenodo.25368856},
  url          = {https://doi.org/10.5281/zenodo.25368856}
}
```

---

## License & Compliance Boundary

- **Data (`data/`)**: Creative Commons Attribution 4.0 International (**CC-BY-4.0**). Attribution to `PorcelainCode (https://porcelaincode.com)` is required.
- **Code (`scripts/`)**: **MIT License**.
- **Disclaimer**: Provided strictly for educational, epigraphic, and cataloging reference — not a formal Certificate of Authenticity or USPAP appraisal.
