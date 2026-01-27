document.addEventListener('DOMContentLoaded', () => {
    fetchData();
    
    // Listener para download
    document.getElementById('btn-download').addEventListener('click', () => {
        const activeNav = document.querySelector('.nav-btn.active').dataset.target;
        if (activeNav === 'election-dashboard' && window.fullData && window.currentYear) {
            downloadJSON(window.fullData[window.currentYear], `centro_dados_eleicoes_${window.currentYear}.json`);
        } else if (activeNav === 'census-dashboard' && window.fullData && window.fullData.census) {
            downloadJSON(window.fullData.census, 'centro_dados_senso_2024.json');
        }
    });

    // Seletor de Anos (Eleições)
    document.querySelectorAll('.year-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            const year = e.target.dataset.year;
            switchYear(year);
        });
    });

    // Seletor de Anos (Censo)
    document.querySelectorAll('.census-year-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            const year = e.target.dataset.year;
            switchCensusYear(year);
        });
    });

    // Navegação Principal (Tabs)
    document.querySelectorAll('.nav-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            const target = e.target.dataset.target;
            switchDashboard(target);
        });
    });
});

async function fetchData() {
    try {
        const response = await fetch('../data.json');
        if (!response.ok) throw new Error('Falha ao carregar data.json');
        const data = await response.json();
        window.fullData = data;
        const activeNav = document.querySelector('.nav-btn.active').dataset.target;
        if (activeNav === 'census-dashboard') {
            switchCensusYear('2024');
        } else {
            switchYear('2022');
        }
    } catch (error) {
        console.error('Erro ao carregar dados:', error);
        showError();
    }
}

function switchDashboard(targetId) {
    document.querySelectorAll('.nav-btn').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.target === targetId);
    });
    document.querySelectorAll('.dashboard-view').forEach(view => {
        view.classList.toggle('active', view.id === targetId);
    });

    if (targetId === 'census-dashboard') {
        switchCensusYear(window.currentCensusYear || '2024');
    } else if (targetId === 'election-dashboard' && window.currentYear) {
        switchYear(window.currentYear);
    }
}

function switchCensusYear(year) {
    window.currentCensusYear = year;
    document.querySelectorAll('.census-year-btn').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.year === year);
    });
    const key = `census_${year}`;
    if (window.fullData[key]) {
        renderCensus(window.fullData[key]);
    }
}

function switchYear(year) {
    window.currentYear = year;
    document.querySelectorAll('.year-btn').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.year === year);
    });
    if (window.fullData[year]) {
        renderDashboard(window.fullData[year]);
    }
}

function renderDashboard(data) {
    animateValue('card-registados', data.nacional.registados);
    animateValue('card-votos', data.nacional.votos);
    document.querySelector('#card-abstencao .value').textContent = `${data.nacional.abstencao.toFixed(2)}%`;

    const rankingList = document.getElementById('ranking-list');
    rankingList.innerHTML = '';
    data.ranking.forEach(item => {
        const div = document.createElement('div');
        div.className = 'ranking-item';
        div.innerHTML = `
            <div class="ranking-info"><span>${item.partido}</span><span>${item.percentagem.toFixed(2)}%</span></div>
            <div class="progress-bar"><div class="progress-fill" style="width: 0%"></div></div>
        `;
        rankingList.appendChild(div);
        setTimeout(() => { div.querySelector('.progress-fill').style.width = `${item.percentagem}%`; }, 100);
    });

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

function renderCensus(data) {
    if (!data || !data.nacional) {
        console.error('Dados do censo inválidos:', data);
        return;
    }
    animateValue('census-pop', data.nacional.populacao || 0);
    document.querySelector('#census-alfab .value').textContent = `${(data.nacional.alfabetizacao || 0).toFixed(1)}%`;
    document.querySelector('#census-gender .value').textContent = `H: ${(data.nacional.homens_perc || 0).toFixed(1)}% | M: ${(data.nacional.mulheres_perc || 0).toFixed(1)}%`;

    const tableBody = document.getElementById('census-table-body');
    tableBody.innerHTML = '';
    data.provincias.forEach(prov => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${prov.nome}</td>
            <td>${prov.populacao.toLocaleString()}</td>
            <td>${prov.alfabetizacao.toFixed(1)}%</td>
            <td>${prov.mulheres_perc.toFixed(1)}%</td>
        `;
        tableBody.appendChild(tr);
    });
}

function downloadJSON(data, filename) {
    const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(data, null, 4));
    const downloadAnchorNode = document.createElement('a');
    downloadAnchorNode.setAttribute("href", dataStr);
    downloadAnchorNode.setAttribute("download", filename);
    document.body.appendChild(downloadAnchorNode);
    downloadAnchorNode.click();
    downloadAnchorNode.remove();
}

function animateValue(id, endValue) {
    const element = document.querySelector(`#${id} .value`);
    if (!element) return;
    let startValue = 0;
    const duration = 1000;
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
    const div = document.createElement('div');
    div.style = "position: fixed; top: 20px; right: 20px; background: #e31b23; color: white; padding: 1rem; border-radius: 8px; z-index: 1000;";
    div.textContent = "Aviso: Dados não encontrados. Execute o script run_cne.sh.";
    document.body.appendChild(div);
}
