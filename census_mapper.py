#!/usr/bin/env python3
import sys
import csv

def mapper():
    reader = csv.DictReader(sys.stdin)
    for row in reader:
        try:
            prov = row['PROVINCIA']
            pop = int(row['POPULACAO_TOTAL'])
            homens = int(row['HOMENS'])
            mulheres = int(row['MULHERES'])
            alfab = int(row['ALFABETIZADOS'])
            
            print(f"POP\t{prov}\t{pop}")
            print(f"GENERO\t{prov}|H\t{homens}")
            print(f"GENERO\t{prov}|M\t{mulheres}")
            print(f"ALFAB\t{prov}\t{alfab}")
        except:
            continue

if __name__ == "__main__":
    mapper()
