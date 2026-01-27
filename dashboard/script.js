document.addEventListener('DOMContentLoaded', () => {
    fetchData();
    
    document.getElementById('btn-download').addEventListener('click', () => {
        if (window.fullData && window.currentYear) {
            downloadJSON(window.fullData[window.currentYear]);
        }
    });

    // Seletor de Anos
    document.querySelectorAll('.year-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            const year = e.target.dataset.year;
            switchYear(year);
        });
    });
});

async function fetchData() {
    try {
        const response = await fetch('../data.json');
        if (!response.ok) throw new Error('Falha ao carregar data.json');
        const data = await response.json();
        window.fullData = data;
        switchYear('2022'); // Ano padrão
    } catch (error) {
        console.error('Erro ao carregar dados:', error);
        showError();
    }
}

function switchYear(year) {
    window.currentYear = year;
    
    // Atualizar UI do seletor
    document.querySelectorAll('.year-btn').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.year === year);
    });

    if (window.fullData[year]) {
        renderDashboard(window.fullData[year]);
    }
}

function downloadJSON(data) {
    const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(data, null, 4));
    const downloadAnchorNode = document.createElement('a');
    downloadAnchorNode.setAttribute("href", dataStr);
    downloadAnchorNode.setAttribute("download", "cne_resultados_2026.json");
    document.body.appendChild(downloadAnchorNode);
    downloadAnchorNode.click();
    downloadAnchorNode.remove();
}

function renderDashboard(data) {
    // 1. Atualizar Cards Principais
    animateValue('card-registados', data.nacional.registados);
    animateValue('card-votos', data.nacional.votos);
    document.querySelector('#card-abstencao .value').textContent = `${data.nacional.abstencao.toFixed(2)}%`;

    // 2. Renderizar Ranking
    const rankingList = document.getElementById('ranking-list');
    rankingList.innerHTML = '';
    
    data.ranking.forEach(item => {
        const div = document.createElement('div');
        div.className = 'ranking-item';
        div.innerHTML = `
            <div class="ranking-info">
                <span>${item.partido}</span>
                <span>${item.percentagem.toFixed(2)}%</span>
            </div>
            <div class="progress-bar">
                <div class="progress-fill" style="width: 0%"></div>
            </div>
        `;
        rankingList.appendChild(div);
        
        // Trigger animação da barra
        setTimeout(() => {
            div.querySelector('.progress-fill').style.width = `${item.percentagem}%`;
        }, 100);
    });

    // 3. Renderizar Tabela
    const tableBody = document.getElementById('prov-table-body');
    tableBody.innerHTML = '';
    
    data.provincias.forEach(prov => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${prov.nome}</td>
            <td><span class="vencedor-tag">${prov.vencedor}</span></td>
            <td>${prov.votos.toLocaleString()}</td>
            <td>${prov.abstencao.toFixed(2)}%</td>
        `;
        tableBody.appendChild(tr);
    });
}

function animateValue(id, endValue) {
    const element = document.querySelector(`#${id} .value`);
    let startValue = 0;
    const duration = 1500;
    const stepTime = 20;
    const steps = duration / stepTime;
    const increment = endValue / steps;

    const timer = setInterval(() => {
        startValue += increment;
        if (startValue >= endValue) {
            element.textContent = endValue.toLocaleString();
            clearInterval(timer);
        } else {
            element.textContent = Math.floor(startValue).toLocaleString();
        }
    }, stepTime);
}

function showError() {
    document.body.innerHTML += `
        <div style="position: fixed; top: 20px; right: 20px; background: #e31b23; color: white; padding: 1rem; border-radius: 8px; z-index: 1000;">
            Aviso: Arquivo data.json não encontrado. Execute o script run_cne.sh primeiro.
        </div>
    `;
}
