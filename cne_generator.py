#!/usr/bin/env python3
import csv
import random
import sys
import os

# Configurações da CNE (Exemplo Angola)
PROVINCIAS = [
    'Luanda', 'Bengo', 'Benguela', 'Bié', 'Cabinda', 'Cuando Cubango', 
    'Cuanza Norte', 'Cuanza Sul', 'Cunene', 'Huambo', 'Huíla', 'Lunda Norte', 
    'Lunda Sul', 'Malanje', 'Moxico', 'Namibe', 'Uíge', 'Zaire'
]

PARTIDOS = ['MPLA', 'UNITA', 'CASA_CE', 'PRS', 'FNLA', 'PHA']

def generate_cne_data(num_records, year):
    filename = f'cne_data_{year}.csv'
    # Criar diretório se não existir
    os.makedirs(os.path.dirname(os.path.abspath(filename)) if os.path.dirname(filename) else '.', exist_ok=True)
    
    with open(filename, 'w', newline='') as csvfile:
        fieldnames = ['PROVINCIA', 'MUNICIPIO', 'ASSEMBLEIA_ID', 'ELEITORES_REGISTADOS'] + PARTIDOS + ['VOTOS_BRANCOS', 'VOTOS_NULOS']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for i in range(num_records):
            provincia = random.choice(PROVINCIAS)
            municipio = f"Municipio_{random.randint(1, 10)}"
            assembleia_id = f"ASS_{year}_{i:06d}"
            
            # Número de eleitores na assembleia (mais realista: 300 a 800)
            registados = random.randint(300, 800)
            
            # Pesos REAIS por ano
            if year == 2012:
                pesos_base = {'MPLA': 0.7184, 'UNITA': 0.1866, 'CASA_CE': 0.0600, 'PRS': 0.0170, 'FNLA': 0.0113, 'PHA': 0.0001}
                afluencia_base = 0.6276 # 37.24% abstenção
            elif year == 2017:
                pesos_base = {'MPLA': 0.6107, 'UNITA': 0.2667, 'CASA_CE': 0.0944, 'PRS': 0.0135, 'FNLA': 0.0090, 'PHA': 0.0001}
                afluencia_base = 0.76 # ~24% abstenção
            else: # 2022
                pesos_base = {'MPLA': 0.5117, 'UNITA': 0.4395, 'PRS': 0.0114, 'FNLA': 0.0106, 'PHA': 0.0102, 'CASA_CE': 0.0076}
                afluencia_base = 0.4482 # 55.18% abstenção
                # Ajustes por Província em 2022
                if provincia == 'Luanda':
                    pesos_base = {'MPLA': 0.33, 'UNITA': 0.62, 'PRS': 0.01, 'FNLA': 0.01, 'PHA': 0.02, 'CASA_CE': 0.01}
                elif provincia == 'Cabinda':
                    pesos_base = {'MPLA': 0.26, 'UNITA': 0.68, 'PRS': 0.02, 'FNLA': 0.01, 'PHA': 0.02, 'CASA_CE': 0.01}
                elif provincia == 'Zaire':
                    pesos_base = {'MPLA': 0.36, 'UNITA': 0.52, 'PRS': 0.03, 'FNLA': 0.06, 'PHA': 0.01, 'CASA_CE': 0.02}
            
            # Simular afluência
            votantes = int(registados * afluencia_base * random.uniform(0.9, 1.1))
            
            votos_disponiveis = votantes
            votos_partidos = {}
            
            # Reservar ~2.8% para brancos e nulos
            votos_para_partidos = int(votos_disponiveis * 0.972)
            
            votos_acumulados = 0
            partidos_lista = list(pesos_base.keys())
            soma_pesos = sum(pesos_base.values())
            
            for j, partido in enumerate(partidos_lista):
                if j == len(partidos_lista) - 1:
                    votos = votos_para_partidos - votos_acumulados
                else:
                    peso_variado = pesos_base[partido] * random.uniform(0.95, 1.05)
                    votos = int(votos_para_partidos * (peso_variado / soma_pesos))
                
                votos_partidos[partido] = max(0, votos)
                votos_acumulados += votos
            
            votos_restantes = votos_disponiveis - votos_acumulados
            brancos = int(votos_restantes * 0.59)
            nulos = votos_restantes - brancos
            
            row = {
                'PROVINCIA': provincia,
                'MUNICIPIO': municipio,
                'ASSEMBLEIA_ID': assembleia_id,
                'ELEITORES_REGISTADOS': registados,
                'VOTOS_BRANCOS': brancos,
                'VOTOS_NULOS': nulos
            }
            row.update(votos_partidos)
            writer.writerow(row)

    print(f"Gerados {num_records} registros eleitorais de {year} em {filename}")

if __name__ == "__main__":
    count = 10000
    year = 2022
    if len(sys.argv) > 1:
        count = int(sys.argv[1])
    if len(sys.argv) > 2:
        year = int(sys.argv[2])
    generate_cne_data(count, year)
