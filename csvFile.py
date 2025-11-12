import pandas as pd

# Define genotype list and days
genotypes = [f"MC{i}" for i in range(1, 26)]
days = [0, 3, 7]

# Representative values extracted from your NIPB report
report_values = {
    ('MC9', 0): {'MDA': None, 'RWC': None, 'DPPH': 91.66, 'Chlorophyll': None, 'Proline': 2.445},
    ('MC9', 3): {'MDA': 2.5, 'RWC': None, 'DPPH': None, 'Chlorophyll': None, 'Proline': 3.999},
    ('MC7', 3): {'MDA': None, 'RWC': None, 'DPPH': None, 'Chlorophyll': None, 'Proline': 3.998},
    ('MC1', 3): {'MDA': None, 'RWC': None, 'DPPH': 90.83, 'Chlorophyll': None, 'Proline': 3.967},
    ('MC3', 7): {'MDA': 3.81, 'RWC': None, 'DPPH': 93.69, 'Chlorophyll': None, 'Proline': 1.276},
    ('MC7', 7): {'MDA': 2.91, 'RWC': 86.07, 'DPPH': 84.0, 'Chlorophyll': None, 'Proline': 3.84},
    ('MC1', 7): {'MDA': 1.82, 'RWC': None, 'DPPH': 93.09, 'Chlorophyll': None, 'Proline': None},
    ('MC4', 0): {'MDA': None, 'RWC': 91.86, 'DPPH': 91.42, 'Chlorophyll': None, 'Proline': None},
    ('MC13', 3): {'MDA': None, 'RWC': 89.66, 'DPPH': None, 'Chlorophyll': None, 'Proline': None},
    ('MC25', 3): {'MDA': None, 'RWC': 82.57, 'DPPH': None, 'Chlorophyll': None, 'Proline': None},
    ('MC25', 7): {'MDA': None, 'RWC': 70.79, 'DPPH': 87.98, 'Chlorophyll': None, 'Proline': None},
}

# Build dataframe
data = []
for g in genotypes:
    for d in days:
        row = {
            'Genotype': g,
            'Day': d,
            'MDA': None,
            'RWC': None,
            'DPPH': None,
            'Chlorophyll': None,
            'Proline': None
        }
        if (g, d) in report_values:
            row.update(report_values[(g, d)])
        data.append(row)

df = pd.DataFrame(data)

# Save to CSV
df.to_csv("combined_genotype_data.csv", index=False)
print("✅ combined_genotype_data.csv created with", len(df), "rows.")
