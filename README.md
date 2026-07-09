# Is Specific Kinetic Energy Enough? A Statistical Study of Projectile Toy Safety

This repository contains a small exploratory physics and data analysis project on projectile toy safety. The project investigates whether **specific kinetic energy (SKE)** alone is sufficient to predict penetration-related damage risk in projectile toys.

The original experiment measured projectile toy behavior using a controlled indoor setup. The available summary-level data include launcher/projectile type, average specific kinetic energy, and maximum A4 paper penetration.

## Research Question

**Can specific kinetic energy reliably predict penetration-based damage risk in projectile toys?**

## Hypotheses

- **H1:** Specific kinetic energy is positively associated with paper penetration.
- **H2:** Specific kinetic energy alone is not sufficient to fully explain penetration risk because projectile material, shape, rigidity, and impact behavior may also affect damage.

## Key Findings from the Available Summary Data

- 9 of 13 launcher-projectile combinations exceeded the 0.16 J/cm^2 benchmark used in the original experiment.
- Specific kinetic energy and maximum paper penetration showed a moderate positive monotonic relationship in this summary dataset.
- A simple linear regression using only average SKE explained limited variation in maximum paper penetration, suggesting that SKE alone is not a complete predictor.
- Several outliers are important: the toothpick launcher had the highest SKE but not the highest penetration, while the slingshot had the highest paper penetration despite lower SKE than several other launchers.

## Repository Structure

```text
Projectile-Toy-Safety-Analysis/
├── README.md
├── requirements.txt
├── data/
│   ├── summary_measurements.csv
│   ├── analysis_summary.csv
│   └── variable_dictionary.md
├── src/
│   └── analyze_projectile_safety.py
├── figures/
│   ├── ske_by_launcher.png
│   ├── penetration_by_launcher.png
│   ├── ske_vs_penetration.png
│   └── benchmark_multiple.png
├── notebooks/
│   └── 01_projectile_toy_safety_analysis.ipynb
└── paper/
    ├── manuscript.docx
    └── manuscript.pdf
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the analysis:

```bash
python src/analyze_projectile_safety.py
```

The script generates updated summary statistics and figures.

## Data Limitation

Only summary-level data are available. Trial-level velocities, masses, diameters, and repeated penetration measurements were not preserved in the available files. Therefore, this project is framed as an **exploratory study** rather than a definitive safety assessment.

## Suggested Citation

Li, Muhan. (2026). Is Specific Kinetic Energy Enough? A Statistical Study of Projectile Toy Safety. Exploratory research project.
