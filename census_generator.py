#!/usr/bin/env python3
import csv
import random
import sys
import os

# Dados Reais Censo 2014 e 2024 (Aproximados por Província)
CENSUS_HISTORY = {
    2014: {
        'total_pop': 25789024,
        'alfab_nacional': 0.65,
        'provincias': {
            'Luanda': {'pop': 6945386, 'alfab': 0.80},
            'Huíla': {'pop': 2354398, 'alfab': 0.60},
            'Benguela': {'pop': 2036661, 'alfab': 0.65},
            'Huambo': {'pop': 1896147, 'alfab': 0.62},
            'Cuanza Sul': {'pop': 1793396, 'alfab': 0.58},
            'Bié': {'pop': 1338923, 'alfab': 0.55},
            'Uíge': {'pop': 1426376, 'alfab': 0.52},
            'Malanje': {'pop': 968135, 'alfab': 0.56},
            'Lunda Norte': {'pop': 799950, 'alfab': 0.50},
            'Cuanza Norte': {'pop': 427971, 'alfab': 0.58},
            'Cabinda': {'pop': 688285, 'alfab': 0.78},
            'Zaire': {'pop': 567225, 'alfab': 0.70},
            'Lunda Sul': {'pop': 516077, 'alfab': 0.55},
            'Moxico': {'pop': 727594, 'alfab': 0.52},
            'Cuando Cubango': {'pop': 510369, 'alfab': 0.48},
            'Namibe': {'pop': 471613, 'alfab': 0.68},
            'Cunene': {'pop': 965288, 'alfab': 0.50},
            'Bengo': {'pop': 351579, 'alfab': 0.60}
        }
    },
    2024: {
        'total_pop': 36604681,
        'alfab_nacional': 0.711,
        'provincias': {
            'Luanda': {'pop': 10100000, 'alfab': 0.85},
            'Huíla': {'pop': 3300000, 'alfab': 0.68},
            'Benguela': {'pop': 2600000, 'alfab': 0.72},
            'Huambo': {'pop': 2500000, 'alfab': 0.70},
            'Cuanza Sul': {'pop': 2340000, 'alfab': 0.65},
            'Bié': {'pop': 2270000, 'alfab': 0.62},
            'Uíge': {'pop': 1900000, 'alfab': 0.60},
            'Malanje': {'pop': 1400000, 'alfab': 0.64},
            'Lunda Norte': {'pop': 1200000, 'alfab': 0.58},
            'Cuanza Norte': {'pop': 650000, 'alfab': 0.66},
            'Cabinda': {'pop': 900000, 'alfab': 0.82},
            'Zaire': {'pop': 800000, 'alfab': 0.75},
            'Lunda Sul': {'pop': 750000, 'alfab': 0.63},
            'Moxico': {'pop': 1100000, 'alfab': 0.59},
            'Cuando Cubango': {'pop': 700000, 'alfab': 0.55},
            'Namibe': {'pop': 650000, 'alfab': 0.74},
            'Cunene': {'pop': 1300000, 'alfab': 0.57},
            'Bengo': {'pop': 500000, 'alfab': 0.67}
        }
    }
}

def generate_census_data(num_records, year):
    filename = f'census_data_{year}.csv'
    year_data = CENSUS_HISTORY[year]
    
    with open(filename, 'w', newline='') as csvfile:
        fieldnames = ['PROVINCIA', 'MUNICIPIO', 'POPULACAO_TOTAL', 'HOMENS', 'MULHERES', 'ALFABETIZADOS']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        provincias = list(year_data['provincias'].keys())
        
        for i in range(num_records):
            prov = random.choice(provincias)
            data = year_data['provincias'][prov]
            
            # Dividir a população da província em "blocos"
            bloco_pop = int(data['pop'] / (num_records / len(provincias)) * random.uniform(0.8, 1.2))
            
            # Gênero
            mulheres = int(bloco_pop * random.uniform(0.50, 0.52))
            homens = bloco_pop - mulheres
            
            # Alfabetização
            alfabetizados = int(bloco_pop * data['alfab'] * random.uniform(0.95, 1.05))
            alfabetizados = min(alfabetizados, bloco_pop)
            
            writer.writerow({
                'PROVINCIA': prov,
                'MUNICIPIO': f"Mun_{year}_{i:04d}",
                'POPULACAO_TOTAL': bloco_pop,
                'HOMENS': homens,
                'MULHERES': mulheres,
                'ALFABETIZADOS': alfabetizados
            })

    print(f"Gerados {num_records} registros demográficos de {year} em {filename}")

if __name__ == "__main__":
    count = 5000
    year = 2024
    if len(sys.argv) > 1:
        count = int(sys.argv[1])
    if len(sys.argv) > 2:
        year = int(sys.argv[2])
    generate_census_data(count, year)
