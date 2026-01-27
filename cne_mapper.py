#!/usr/bin/env python3
import sys
import csv

def mapper():
    # O CSV tem cabeçalho: PROVINCIA, MUNICIPIO, ASSEMBLEIA_ID, ELEITORES_REGISTADOS, PARTIDO_A, PARTIDO_B, PARTIDO_C, PARTIDO_D, PARTIDO_E, VOTOS_BRANCOS, VOTOS_NULOS
    reader = csv.DictReader(sys.stdin)
    
    for row in reader:
        try:
            provincia = row['PROVINCIA']
            registados = int(row['ELEITORES_REGISTADOS'])
            brancos = int(row['VOTOS_BRANCOS'])
            nulos = int(row['VOTOS_NULOS'])
            
            # 1. Total de Eleitores e Votos Válidos por Província
            print(f"REGISTADOS\t{provincia}\t{registados}")
            print(f"BRANCOS\t{provincia}\t{brancos}")
            print(f"NULOS\t{provincia}\t{nulos}")
            
            # 2. Votos por Partido
            votos_totais_assembleia = 0
            for partido in ['MPLA', 'UNITA', 'CASA_CE', 'PRS', 'FNLA', 'PHA']:
                votos = int(row[partido])
                print(f"VOTOS\t{provincia}|{partido}\t{votos}")
                votos_totais_assembleia += votos
            
            # 3. Total de Votos Depositados (para cálculo de abstenção)
            depositados = votos_totais_assembleia + brancos + nulos
            print(f"DEPOSITADOS\t{provincia}\t{depositados}")
            
        except (ValueError, KeyError):
            continue

if __name__ == "__main__":
    mapper()
