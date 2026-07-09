# Variable Dictionary

- `item_id`: Row identifier for each launcher-projectile combination.
- `launcher`: Projectile toy or launcher type as reported in the original school experiment.
- `projectile_type`: Projectile or bullet type where available.
- `avg_specific_kinetic_energy_j_cm2`: Average specific kinetic energy in J/cm^2, reconstructed from the available summary report.
- `min_specific_kinetic_energy_j_cm2`: Minimum specific kinetic energy where available.
- `max_specific_kinetic_energy_j_cm2`: Maximum specific kinetic energy where available.
- `max_paper_penetration`: Maximum number of A4 paper sheets penetrated.
- `exceeds_0_16_j_cm2_benchmark`: Whether the average specific kinetic energy exceeds the 0.16 J/cm^2 benchmark used in the experiment.
- `penetration_risk_class`: Qualitative risk class based on the experiment's summary table.
- `notes`: Important interpretation notes, including possible outliers and material effects.

## Data limitation

Only summary-level data are currently available. Trial-level velocities, masses, diameters, and penetration outcomes were not preserved in the available documents. Therefore, all statistical analyses in this repository should be interpreted as exploratory rather than definitive.
