#!/usr/bin/env python3
import sys
import os

def reducer():
    stats = {
        "POP": {},
        "GENERO": {},
        "ALFAB": {}
    }

    for line in sys.stdin:
        line = line.strip()
        if not line: continue
        try:
            tag, key, val = line.split("\t")
            val = int(val)
            
            if tag in ["POP", "ALFAB"]:
                stats[tag][key] = stats[tag].get(key, 0) + val
            elif tag == "GENERO":
                prov, gen = key.split("|")
                if prov not in stats["GENERO"]: stats["GENERO"][prov] = {"H": 0, "M": 0}
                stats["GENERO"][prov][gen] += val
        except:
            continue

    year = os.environ.get("CENSUS_YEAR", "2024")
    print("="*80)
    print(f"             REPÚBLICA DE ANGOLA - CENSO GERAL DA POPULAÇÃO {year}")
    print("="*80)
    
    total_pop = sum(stats["POP"].values())
    total_alfab = sum(stats["ALFAB"].values())
    total_h = sum(p["H"] for p in stats["GENERO"].values())
    total_m = sum(p["M"] for p in stats["GENERO"].values())

    print(f"\n{'PROVÍNCIA':<20} | {'POPULAÇÃO':<12} | {'ALFABET. (%)':<12} | {'MULHERES (%)':<12}")
    print("-" * 65)
    
    for prov in sorted(stats["POP"].keys()):
        pop = stats["POP"][prov]
        alfab = (stats["ALFAB"][prov] / pop * 100) if pop > 0 else 0
        mulheres_perc = (stats["GENERO"][prov]["M"] / pop * 100) if pop > 0 else 0
        print(f"{prov:<20} | {pop:<12,} | {alfab:11.2f}% | {mulheres_perc:11.2f}%")

    print("\n" + "="*80)
    print("                          RESUMO NACIONAL")
    print("="*80)
    print(f"POPULAÇÃO TOTAL:      {total_pop:,}")
    print(f"TAXA ALFABETIZAÇÃO:   {(total_alfab/total_pop*100):.2f}%")
    print(f"DISTRIBUIÇÃO GÊNERO:  Homens: {(total_h/total_pop*100):.1f}% | Mulheres: {(total_m/total_pop*100):.1f}%")
    print("="*80)

if __name__ == "__main__":
    reducer()
