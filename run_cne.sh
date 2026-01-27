#!/bin/bash

# Configuração do Projeto CNE Hadoop
HADOOP_STREAMING_JAR="/usr/local/hadoop/share/hadoop/tools/lib/hadoop-streaming-3.4.0.jar"
INPUT_PATH="/user/cne/cne_data.csv"
OUTPUT_PATH="/user/cne/result"

# Loop para as últimas 3 eleições
for YEAR in 2012 2017 2022; do
    echo "--- Processando Eleições de $YEAR ---"
    
    # Definir escala de eleitores (2012: 9.7M, 2017: 9.3M, 2022: 14.4M)
    if [ "$YEAR" == "2012" ]; then RECS=18000; elif [ "$YEAR" == "2017" ]; then RECS=17000; else RECS=26000; fi

    # 1. Gerar Dados
    echo "[1/5] Gerando dados eleitorais de $YEAR ($RECS registros)..."
    python3 cne_generator.py $RECS $YEAR
    
    INPUT_FILE="cne_data_$YEAR.csv"
    HDFS_INPUT="/user/cne/cne_data_$YEAR.csv"

    # 2. Limpar saída anterior no HDFS
    hadoop fs -rm -r -f $OUTPUT_PATH 2>/dev/null

    # 3. Carregar dados para o HDFS
    hadoop fs -put -f $INPUT_FILE $HDFS_INPUT

    # 4. Executar Job MapReduce
    hadoop jar $HADOOP_STREAMING_JAR \
        -input $HDFS_INPUT \
        -output $OUTPUT_PATH \
        -mapper "python3 cne_mapper.py" \
        -reducer "python3 cne_reducer.py" \
        -file cne_mapper.py \
        -file cne_reducer.py

    # 5. Salvar Relatório
    hadoop fs -cat $OUTPUT_PATH/part-00000 > "report_$YEAR.txt"
    echo "Relatório de $YEAR concluído."
done

# 6. Exportar JSON consolidado
echo "--- Gerando Dashboard Histórico ---"
python3 export_json.py report_2012.txt report_2017.txt report_2022.txt
echo "Dashboard pronto! Abra cne_analysis/dashboard/index.html"
