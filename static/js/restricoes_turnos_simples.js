// Versão simplificada para teste
console.log('🔧 JavaScript de restrições carregado!');

// Aguardar DOM carregar
document.addEventListener('DOMContentLoaded', function() {
    console.log('🔧 DOM carregado, inicializando restrições...');
    
    // Teste simples de clique
    document.addEventListener('click', function(e) {
        if (e.target.classList.contains('horario-slot')) {
            console.log('🔧 Clique detectado no slot!', e.target);
            
            // Toggle simples
            if (e.target.classList.contains('disponivel')) {
                e.target.classList.remove('disponivel');
                e.target.classList.add('indisponivel');
                console.log('🔧 Mudou para indisponível');
            } else if (e.target.classList.contains('indisponivel')) {
                e.target.classList.remove('indisponivel');
                e.target.classList.add('disponivel');
                console.log('🔧 Mudou para disponível');
            }
        }
    });
    
    // Botão carregar restrições
    const btnCarregar = document.getElementById('btn-carregar-restricoes');
    if (btnCarregar) {
        btnCarregar.addEventListener('click', function() {
            console.log('🔧 Botão carregar clicado');
            
            const professor = document.getElementById('select-professor').value;
            const turno = document.getElementById('select-turno').value;
            
            if (!professor || !turno) {
                alert('Selecione professor e turno!');
                return;
            }
            
            // Mostrar área de restrições
            const area = document.getElementById('area-restricoes');
            if (area) {
                area.style.display = 'block';
                console.log('🔧 Área de restrições mostrada');
                
                // Gerar tabela simples
                gerarTabelaSimples(turno);
            }
        });
    }
});

function gerarTabelaSimples(turno) {
    console.log('🔧 Gerando tabela para turno:', turno);
    
    const tbody = document.getElementById('corpo-tabela-restricoes');
    if (!tbody) {
        console.error('🔧 Tbody não encontrado!');
        return;
    }
    
    // Horários baseados no turno
    let horarios;
    if (turno === 'manha') {
        horarios = [
            '07:20-08:10',
            '08:10-09:00',
            '09:00-09:50',
            '10:10-11:00',
            '11:00-11:50',
            '11:50-12:40',
            '12:40-13:30'
        ];
    } else {
        horarios = [
            '13:20-14:10',
            '14:10-15:00',
            '15:00-15:50',
            '16:10-17:00',
            '17:00-17:50',
            '17:50-18:40'
        ];
    }
    
    tbody.innerHTML = '';
    
    horarios.forEach((horario, h) => {
        const row = document.createElement('tr');
        
        // Coluna do horário
        const cellHorario = document.createElement('td');
        cellHorario.textContent = horario;
        cellHorario.style.fontWeight = 'bold';
        row.appendChild(cellHorario);
        
        // Colunas dos dias (Segunda a Sexta)
        for (let dia = 0; dia < 5; dia++) {
            const cell = document.createElement('td');
            cell.style.textAlign = 'center';
            
            const slot = document.createElement('div');
            slot.className = 'horario-slot disponivel';
            slot.dataset.dia = dia;
            slot.dataset.horario = h;
            slot.style.cursor = 'pointer';
            
            cell.appendChild(slot);
            row.appendChild(cell);
        }
        
        tbody.appendChild(row);
    });
    
    console.log('🔧 Tabela gerada com', horarios.length, 'horários');
}