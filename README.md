# 🔭 Gaia DR3 Astrometric Vetting for Disk Detective Candidates

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python&logoColor=white)
![Astropy](https://img.shields.io/badge/Astropy-Powered-orange?style=flat-square)
![ESA Gaia DR3](https://img.shields.io/badge/Archive-ESA%20Gaia%20DR3-blueviolet?style=flat-square)
![NASA Zooniverse](https://img.shields.io/badge/Citizen%20Science-NASA%20Disk%20Detective-success?style=flat-square)

An automated Python astrophysical vetting pipeline built with `astroquery` and `astropy` to cross-match candidate circumstellar disk host stars from **NASA's Disk Detective** project against live **ESA Gaia DR3** astrometric data—filtering out unresolved close-binary false positives, background galaxies, and neighbor contamination before telescope follow-up.

---
⚠️ Caution — Visual Verification First:
Never rely blindly on a PASS! output alone. A low RUWE only confirms single-star astrometry—it cannot detect extended infrared cirrus, diffraction spikes, or faint outer-circle contamination in unWISE3. Always inspect all optical (Pan-STARRS/SkyMapper), 2MASS, and inverted unWISE1–3 frames with your eyes first before running check_star.py or submitting to the TYGO form.


## 🎯 Why Astrometric Vetting Matters
In debris-disk searches, unresolved binary stars and background contaminants can mimic the infrared excess (`W3/W4`) and clean point-source appearance of a single star hosting a planet-forming disk. By querying **Gaia DR3** astrometry directly via TAP cone search (`5"` radius), this pipeline verifies:
- **Neighbor Contamination (`Count == 1`):** Flags multiple Gaia sources within `5"` that contaminate WISE infrared photometry.
- **Galaxy Rejection (`GalProb <= 0.20`):** Screens out background extragalactic sources using Gaia DSC combined probabilities (`classprob_dsc_combmod_galaxy`).
- **Stellar Distance (`Parallax > 0.5 mas`):** Confirms the target is a genuine Galactic star rather than a distant background source.
- **Single-Star Stability (`RUWE < 1.4`):** Uses the *Renormalised Unit Weight Error* to detect subtle astrometric wobble caused by an unseen companion star.

---

## 🔭 TYGO-Submitted Candidates (Awaiting Team Vetting)
Passed initial visual (Pan-STARRS, 2MASS, inverted `unWISE1–3`) and ESA Gaia DR3 single-star astrometric checks (`RUWE < 1.4`, zero neighbors within `5"`, `#nosimbad`), and submitted to NASA's **Think-You've-Got-One (TYGO)** follow-up queue:

| Subject ID | WISE ID | Coordinates (ICRS) | Parallax (mas) | Gaia RUWE | Pipeline Status |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **117081780** | `J231612.26+674919.3` | `349.0511, +67.8221` | `1.4930 ± 0.0118` | **`1.03`** | 🟡 **TYGO Submitted** (Awaiting Review) |
| **117081240** | `J230708.23+661619.5` | `346.7843, +66.2721` | `1.5046 ± 0.0102` | **`0.94`** | 🟡 **TYGO Submitted** (Awaiting Review) |

---

## 🚨 Highlighted Catch: Unresolved Binary Detection (`RUWE = 9.86`)
* **Target:** Subject `117081091` (`WISE J091619.59-724616.5` | `RA: 139.0816610, Dec: -72.7712592`)
* **Visual & Catalog Check:** Clean, round, and centered across SkyMapper and 2MASS frames, with no prior entry in SIMBAD (`#nosimbad`).
* **Gaia DR3 Discovery:** Live TAP cross-matching revealed **`RUWE = 9.86`** (nearly 7× above the `1.4` single-star threshold), flagging the source as a likely **unresolved close binary system** rather than a single-star debris disk host.

| Subject ID | WISE ID | Coordinates (ICRS) | Parallax (mas) | Gaia RUWE | Vetting Verdict |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **117081091** | `J091619.59-724616.5` | `139.0817, -72.7713` | `1.510` | **`9.86`** | 🚩 **FLAG** (Possible Binary — High RUWE) |

<img width="1148" height="232" alt="AdobeExpressPhotos_96161bea95764f83a9f7c0b7def61290_CopyEdited" src="https://github.com/user-attachments/assets/4d0527f1-03ea-4f7e-9e4a-c9d0d9433ea7" />

---

## ⚙️ Quick Start & Copy-Paste User Guide

### 1. Clone the Repository
```bash
git clone https://github.com/atharvastro/Gaia-DR3-Disk-Candidate-Vetting.git
cd Gaia-DR3-Disk-Candidate-Vetting
```

### 2. Install Dependencies
```bash
pip install astroquery astropy
```

### 3. Option A — Interactive Single-Star Checker (`check_star.py`)
Use this script while classifying live on Zooniverse Disk Detective. Simply copy the `RA` and `Dec` from the subject metadata and paste them into the prompt:

```bash
python check_star.py
```

**Example Copy-Paste Session:**
```text
=== NASA Disk Detective: Gaia DR3 TYGO-Ready Checker ===
(Type 'exit' anytime to quit)

Paste RA and Dec (e.g. 347.7959966 +63.1360660): 349.0510995 +67.8220509
-> RESULT: PASS! (Single Star | Plx: 1.4930 | e_Plx: 0.0118 | RUWE: 1.03 | GalProb: 0.0%) -> TYGO READY!

Paste RA and Dec (e.g. 347.7959966 +63.1360660): 139.0816610 -72.7712592
-> RESULT: FLAG! (Possible Binary | Plx: 1.5102 | RUWE: 9.86) -> COMMENT THIS!
```
*(Supports space-separated, comma-separated, and `+-` coordinate formats directly from Zooniverse metadata, with automatic async TAP fallback if ESA synchronous queues are busy.)*

### 4. Option B — Batch Audit & CSV Export (`verify_my_5_candidates.py`)
Runs an automated batch cross-match and exports a UTC-timestamped audit log (`verified_candidates_log.csv`):

```bash
python verify_my_5_candidates.py
```

---

## 🛠️ Tech Stack
* **Language:** Python 3.10+
* **Astronomical Libraries:** `astroquery.gaia` (ESA TAP+ Sync & Async), `astropy.coordinates`, `astropy.units`
* **Data Logging:** Built-in `csv` & `datetime` (UTC)
