#!/usr/bin/env python3
import sys

def reducer():
    stats = {
        "REGISTADOS": {},   # {provincia: total}
        "DEPOSITADOS": {},  # {provincia: total}
        "BRANCOS": {},      # {provincia: total}
        "NULOS": {},        # {provincia: total}
        "VOTOS": {}         # {provincia: {partido: total}}
    }

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
            
        try:
            tag, key, value = line.split("\t")
            value = int(value)
        except ValueError:
            continue

        if tag in ["REGISTADOS", "DEPOSITADOS", "BRANCOS", "NULOS"]:
            stats[tag][key] = stats[tag].get(key, 0) + value
        elif tag == "VOTOS":
            provincia, partido = key.split("|")
            if provincia not in stats["VOTOS"]:
                stats["VOTOS"][provincia] = {}
            stats["VOTOS"][provincia][partido] = stats["VOTOS"][provincia].get(partido, 0) + value

    # ===== RELATÓRIO NACIONAL ELEITORAL (CNE) =====
    print("="*80)
    print("             COMISSÃO NACIONAL ELEITORAL - RELATÓRIO DE APURAÇÃO")
    print("="*80)

    total_nacional_registados = sum(stats["REGISTADOS"].values())
    total_nacional_depositados = sum(stats["DEPOSITADOS"].values())
    
    # 1. Resumo por Província
    print(f"\n{'PROVÍNCIA':<20} | {'VENCEDOR':<12} | {'VOTOS':<10} | {'ABSTENÇÃO':<10}")
    print("-" * 60)
    
    for prov in sorted(stats["REGISTADOS"].keys()):
        registados = stats["REGISTADOS"][prov]
        depositados = stats["DEPOSITADOS"][prov]
        abstencao = ((registados - depositados) / registados * 100) if registados > 0 else 0
        
        # Determinar vencedor na província
        votos_prov = stats["VOTOS"].get(prov, {})
        if votos_prov:
            vencedor = max(votos_prov, key=votos_prov.get)
            votos_vencedor = votos_prov[vencedor]
        else:
            vencedor = "N/A"
            votos_vencedor = 0
            
        print(f"{prov:<20} | {vencedor:<12} | {votos_vencedor:<10,} | {abstencao:6.2f}%")

    # 2. Consolidação Nacional
    print("\n" + "="*80)
    print("                          CONSOLIDAÇÃO NACIONAL")
    print("="*80)
    
    partidos_nacional = {}
    for prov_votos in stats["VOTOS"].values():
        for partido, votos in prov_votos.items():
            partidos_nacional[partido] = partidos_nacional.get(partido, 0) + votos
            
    print(f"\nTOTAL DE ELEITORES REGISTADOS: {total_nacional_registados:,}")
    print(f"TOTAL DE VOTOS DEPOSITADOS:    {total_nacional_depositados:,}")
    print(f"TAXA DE ABSTENÇÃO NACIONAL:    {((total_nacional_registados - total_nacional_depositados)/total_nacional_registados*100):.2f}%")
    
    print("\nRANKING NACIONAL DE PARTIDOS:")
    for partido, votos in sorted(partidos_nacional.items(), key=lambda x: x[1], reverse=True):
        perc = (votos / total_nacional_depositados * 100) if total_nacional_depositados > 0 else 0
        print(f"  - {partido:<12}: {votos:>12,} votos ({perc:6.2f}%)")

    print("\n" + "="*80)
    print("             APURAÇÃO CONCLUÍDA - SISTEMA DE MONITORIZAÇÃO CNE")
    print("="*80)

if __name__ == "__main__":
    reducer()
