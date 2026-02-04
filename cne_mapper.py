#!/usr/bin/env python3
import sys
import csv

def mapper():
    reader = csv.DictReader(sys.stdin)
    
    for row in reader:
        try:
            provincia = row['PROVINCIA']
            registados = int(row['ELEITORES_REGISTADOS'])
            brancos = int(row['VOTOS_BRANCOS'])
            nulos = int(row['VOTOS_NULOS'])
            
            print(f"REGISTADOS\t{provincia}\t{registados}")
            print(f"BRANCOS\t{provincia}\t{brancos}")
            print(f"NULOS\t{provincia}\t{nulos}")
            
            votos_totais_assembleia = 0
            for partido in ['MPLA', 'UNITA', 'CASA_CE', 'PRS', 'FNLA', 'PHA']:
                votos = int(row[partido])
                print(f"VOTOS\t{provincia}|{partido}\t{votos}")
                votos_totais_assembleia += votos
            
            depositados = votos_totais_assembleia + brancos + nulos
            print(f"DEPOSITADOS\t{provincia}\t{depositados}")
            
        except (ValueError, KeyError):
            continue

if __name__ == "__main__":
    mapper()
