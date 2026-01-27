import json
import re
import sys

def parse_report(file_path):
    with open(file_path, 'r') as f:
        content = f.read()

    data = {
        "nacional": {},
        "provincias": [],
        "ranking": []
    }

    # Parse Nacional
    reg_match = re.search(r"TOTAL DE ELEITORES REGISTADOS:\s+([\d,]+)", content)
    dep_match = re.search(r"TOTAL DE VOTOS DEPOSITADOS:\s+([\d,]+)", content)
    abs_match = re.search(r"TAXA DE ABSTENÇÃO NACIONAL:\s+([\d.]+)%", content)

    if reg_match: data["nacional"]["registados"] = int(reg_match.group(1).replace(',', ''))
    if dep_match: data["nacional"]["votos"] = int(dep_match.group(1).replace(',', ''))
    if abs_match: data["nacional"]["abstencao"] = float(abs_match.group(1))

    # Parse Províncias
    # Busca a seção entre o cabeçalho e a próxima linha de separação ou fim de bloco
    prov_match = re.search(r"PROVÍNCIA.*?\| ABSTENÇÃO.*?\n-+\s*\n(.*?)\n\s*=", content, re.DOTALL)
    if prov_match:
        lines = prov_match.group(1).strip().split('\n')
        for line in lines:
            if '|' in line:
                parts = [p.strip() for p in line.split('|')]
                if len(parts) >= 4:
                    try:
                        data["provincias"].append({
                            "nome": parts[0],
                            "vencedor": parts[1],
                            "votos": int(parts[2].replace(',', '')),
                            "abstencao": float(parts[3].replace('%', '').strip())
                        })
                    except ValueError: continue

    # Parse Ranking
    ranking_match = re.search(r"RANKING NACIONAL DE PARTIDOS:.*?\n(.*?)\n\s*=", content, re.DOTALL)
    if ranking_match:
        lines = ranking_match.group(1).strip().split('\n')
        for line in lines:
            # Regex mais flexível para capturar nomes com hífens ou underscores
            match = re.search(r"-\s+([\w\d_-]+)\s*:\s*([\d,]+)\s*votos\s*\(\s*([\d.]+)%\s*\)", line)
            if match:
                data["ranking"].append({
                    "partido": match.group(1),
                    "votos": int(match.group(2).replace(',', '')),
                    "percentagem": float(match.group(3))
                })

    return data

if __name__ == "__main__":
    # Suporta múltiplos arquivos: python export_json.py report_2012.txt report_2017.txt ...
    files = sys.argv[1:] if len(sys.argv) > 1 else ['report.txt']
    output_file = 'data.json'
    
    consolidated_data = {}
    
    for file_path in files:
        try:
            # Extrair ano do nome do arquivo (ex: report_2012.txt)
            year_match = re.search(r"(\d{4})", file_path)
            year = year_match.group(1) if year_match else "2022"
            
            consolidated_data[year] = parse_report(file_path)
            print(f"Processado relatório de {year}")
        except Exception as e:
            print(f"Erro ao processar {file_path}: {e}")
    
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(consolidated_data, f, indent=4, ensure_ascii=False)
        print(f"Dados consolidados exportados para {output_file}")
    except Exception as e:
        print(f"Erro ao salvar JSON: {e}")
