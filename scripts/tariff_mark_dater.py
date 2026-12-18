#!/usr/bin/env python3
"""
PorcelainCode Open Tariff & Reign Mark Helper (MIT License)
Quick CLI helper to screen Chinese porcelain base mark strings for
US Tariff Act export dates (1891 / 1921) and high-risk revival reign titles.

Full interactive 2,269-mark visual database & AI photo screening:
https://porcelaincode.com/marks/lookup/
"""

import sys

TARIFF_RULES = [
    ("MADE IN CHINA", "Post-1921 (20th-Century Export)", "https://porcelaincode.com/marks/red-seal-and-export-marks/"),
    ("DECORATED IN HONG KONG", "1950s–1980s Hong Kong Decorator Ware", "https://porcelaincode.com/marks/macau-and-hong-kong-export/"),
    ("DECORATED IN MACAU", "1960s–1990s Macau Decorator Ware", "https://porcelaincode.com/marks/macau-and-hong-kong-export/"),
    ("H.F.P.", "1960s–1990s Macau Decorator Ware", "https://porcelaincode.com/marks/macau-and-hong-kong-export/"),
    ("CHINA", "1891–1921 (US McKinley Tariff Act)", "https://porcelaincode.com/marks/red-seal-and-export-marks/"),
]

REVIVAL_RISKS = {
    "乾隆": ("Qianlong (1736–1795)", "~92% of estate/auction pieces are 19th–20th c. revivals", "https://porcelaincode.com/marks/qianlong-mark-authentic-vs-fake/"),
    "QIANLONG": ("Qianlong (1736–1795)", "~92% of estate/auction pieces are 19th–20th c. revivals", "https://porcelaincode.com/marks/qianlong-mark-authentic-vs-fake/"),
    "康熙": ("Kangxi (1662–1722)", "High risk of 1875–1908 Guangxu 'Xiao Kang' revival", "https://porcelaincode.com/marks/kangxi-4-character-mark/"),
    "KANGXI": ("Kangxi (1662–1722)", "High risk of 1875–1908 Guangxu 'Xiao Kang' revival", "https://porcelaincode.com/marks/kangxi-4-character-mark/"),
    "成化": ("Chenghua (1465–1487)", "Most frequently imitated Ming mark on Qing & modern wares", "https://porcelaincode.com/marks/chinese-porcelain-marks-guide/"),
    "宣德": ("Xuande (1426–1435)", "Heavily imitated from Ming Wanli through modern Jingdezhen", "https://porcelaincode.com/marks/chinese-porcelain-marks-guide/"),
}


def screen_mark(text: str) -> dict:
    upper = text.strip().upper()
    for needle, era, url in TARIFF_RULES:
        if needle in upper:
            return {
                "input": text,
                "classification": "Export Tariff / Decorator Stamp",
                "estimated_window": era,
                "note": "Always verify paste, foot-rim, and enamel brushwork.",
                "reference": url,
            }
    for needle, (reign, risk, url) in REVIVAL_RISKS.items():
        if needle in upper:
            return {
                "input": text,
                "classification": "Imperial Reign Title (Apocryphal Check Required)",
                "nominal_reign": reign,
                "revival_risk": risk,
                "reference": url,
            }
    return {
        "input": text,
        "classification": "Unmatched in lightweight CLI rules",
        "next_step": "Search all 2,269 imperial, hall, potter & symbolic marks online",
        "reference": "https://porcelaincode.com/marks/lookup/",
    }


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]).strip()
    if not query:
        print("Usage: python tariff_mark_dater.py 'MADE IN CHINA' | '大清乾隆年制'")
        sys.exit(1)
    result = screen_mark(query)
    for k, v in result.items():
        print(f"{k}: {v}")
