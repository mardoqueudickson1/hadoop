import json
import re
import sys

def parse_report(file_path):
    with open(file_path, 'r') as f:
        content = f.read()

    # Detectar se é relatório de Eleições ou Senso
    if "CENSO GERAL DA POPULAÇÃO" in content:
        return parse_census(content)
    else:
        return parse_election(content)

def parse_census(content):
    data = {"nacional": {}, "provincias": []}
    
    # Nacional
    pop_match = re.search(r"POPULAÇÃO TOTAL:\s+([\d,]+)", content)
    alf_match = re.search(r"TAXA ALFABETIZAÇÃO:\s+([\d.]+)%", content)
    gen_match = re.search(r"Homens:\s+([\d.]+)%\s+\|\s+Mulheres:\s+([\d.]+)%", content)
    
    if pop_match: data["nacional"]["populacao"] = int(pop_match.group(1).replace(',', ''))
    if alf_match: data["nacional"]["alfabetizacao"] = float(alf_match.group(1))
    if gen_match:
        data["nacional"]["homens_perc"] = float(gen_match.group(1))
        data["nacional"]["mulheres_perc"] = float(gen_match.group(2))

    # Províncias
    prov_match = re.search(r"PROVÍNCIA.*?MULHERES \(%\).*?\n-+\s*\n(.*?)\n\s*=", content, re.DOTALL)
    if prov_match:
        lines = prov_match.group(1).strip().split('\n')
        for line in lines:
            parts = [p.strip() for p in line.split('|')]
            if len(parts) >= 4:
                data["provincias"].append({
                    "nome": parts[0],
                    "populacao": int(parts[1].replace(',', '')),
                    "alfabetizacao": float(parts[2].replace('%', '')),
                    "mulheres_perc": float(parts[3].replace('%', ''))
                })
    return data

def parse_election(content):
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
            # Extrair ano ou tipo do nome do arquivo
            year_match = re.search(r"(\d{4})", file_path)
            year = year_match.group(1) if year_match else "2024"
            
            if "census" in file_path:
                key = f"census_{year}"
            else:
                key = year
            
            consolidated_data[key] = parse_report(file_path)
            print(f"Processado relatório de {key}")
        except Exception as e:
            print(f"Erro ao processar {file_path}: {e}")
    
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(consolidated_data, f, indent=4, ensure_ascii=False)
        print(f"Dados consolidados exportados para {output_file}")
    except Exception as e:
        print(f"Erro ao salvar JSON: {e}")
