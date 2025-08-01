// Gerenciador da página de restrições com turnos
class RestricoesTurnosManager {
    constructor() {
        this.professorAtual = null;
        this.turnoAtual = null;
        this.restricoesAtuais = {};
        this.isDragging = false;
        this.dragMode = null; // 'disponivel' ou 'indisponivel'
        
        this.initializeEventListeners();
        this.loadData();
    }

    initializeEventListeners() {
        // Botão carregar restrições
        document.getElementById('btn-carregar-restricoes').addEventListener('click', () => {
            this.carregarRestricoes();
        });

        // Botão salvar restrições
        document.getElementById('btn-salvar-restricoes').addEventListener('click', () => {
            this.mostrarModalConfirmacao();
        });

        // Botão limpar restrições
        document.getElementById('btn-limpar-restricoes').addEventListener('click', () => {
            this.limparTodasRestricoes();
        });

        // Botão confirmar salvar no modal
        document.getElementById('btn-confirmar-salvar').addEventListener('click', () => {
            this.salvarRestricoes();
        });

        // Listener para dados carregados
        document.addEventListener('dataLoaded', (e) => {
            this.updateUI(e.detail);
        });

        // Eventos de mouse para drag
        document.addEventListener('mouseup', () => {
            // Delay antes de resetar o drag para evitar conflito com click
            setTimeout(() => {
                this.isDragging = false;
                this.dragMode = null;
            }, 50);
        });
    }

    async loadData() {
        await DataManager.loadAll();
    }

    updateUI(data) {
        this.updateSelectProfessores(data.professores);
    }

    updateSelectProfessores(professores) {
        const select = document.getElementById('select-professor');
        select.innerHTML = '<option value="">Selecione um professor...</option>';
        
        professores.forEach(professor => {
            const option = document.createElement('option');
            option.value = professor.id;
            option.textContent = professor.nome;
            select.appendChild(option);
        });
    }

    carregarRestricoes() {
        const professorId = document.getElementById('select-professor').value;
        const turno = document.getElementById('select-turno').value;

        if (!professorId || !turno) {
            Utils.showNotification('Por favor, selecione um professor e um turno', 'warning');
            return;
        }

        this.professorAtual = DataManager.getProfessor(parseInt(professorId));
        this.turnoAtual = turno;

        if (!this.professorAtual) {
            Utils.showNotification('Professor não encontrado', 'danger');
            return;
        }

        // Atualizar interface
        document.getElementById('professor-nome').textContent = this.professorAtual.nome;
        document.getElementById('turno-nome').textContent = Utils.formatTurno(turno);
        
        // Carregar restrições existentes
        this.carregarRestricoesProfessor();
        
        // Mostrar área de restrições
        document.getElementById('area-restricoes').style.display = 'block';
        
        // Gerar tabela
        this.gerarTabelaRestricoes();
    }

    async carregarRestricoesProfessor() {
        try {
            const response = await Utils.request('/api/restricoes');
            const restricoesProfessor = response[this.professorAtual.id.toString()];
            
            if (restricoesProfessor && restricoesProfessor[this.turnoAtual]) {
                this.restricoesAtuais = restricoesProfessor[this.turnoAtual];
            } else {
                this.restricoesAtuais = {};
            }
        } catch (error) {
            console.error('Erro ao carregar restrições:', error);
            this.restricoesAtuais = {};
        }
    }

    gerarTabelaRestricoes() {
        const tbody = document.getElementById('corpo-tabela-restricoes');
        
        // Definir horários baseado no turno
        let horarios;
        if (this.turnoAtual === 'manha') {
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
            cellHorario.className = 'horario-label';
            cellHorario.textContent = horario;
            row.appendChild(cellHorario);

            // Colunas dos dias
            for (let dia = 0; dia < 5; dia++) {
                const cell = document.createElement('td');
                const slot = document.createElement('div');
                
                slot.className = 'horario-slot';
                slot.dataset.dia = dia;
                slot.dataset.horario = h;
                
                // Verificar se está restrito
                const isRestrito = this.restricoesAtuais[dia] && this.restricoesAtuais[dia][h];
                slot.classList.add(isRestrito ? 'indisponivel' : 'disponivel');
                
                // Eventos de mouse
                slot.addEventListener('mousedown', (e) => {
                    e.preventDefault();
                    console.log('MouseDown no slot:', dia, h);
                    this.iniciarDrag(slot);
                });
                
                slot.addEventListener('mouseenter', () => {
                    if (this.isDragging) {
                        this.aplicarDragMode(slot);
                    }
                });
                
                slot.addEventListener('click', (e) => {
                    e.preventDefault();
                    e.stopPropagation();
                    console.log('Click no slot:', dia, h, 'isDragging:', this.isDragging);
                    // Pequeno delay para evitar conflito com drag
                    setTimeout(() => {
                        if (!this.isDragging) {
                            this.toggleSlot(slot);
                        }
                    }, 10);
                });

                cell.appendChild(slot);
                row.appendChild(cell);
            }

            tbody.appendChild(row);
        });
    }

    iniciarDrag(slot) {
        // Aguardar um pouco antes de ativar o drag para evitar conflito com click
        setTimeout(() => {
            this.isDragging = true;
            
            // Determinar modo baseado no estado atual do slot
            if (slot.classList.contains('disponivel')) {
                this.dragMode = 'indisponivel';
            } else {
                this.dragMode = 'disponivel';
            }
            
            this.aplicarDragMode(slot);
        }, 100);
    }

    aplicarDragMode(slot) {
        if (this.dragMode === 'indisponivel') {
            slot.classList.remove('disponivel');
            slot.classList.add('indisponivel');
        } else {
            slot.classList.remove('indisponivel');
            slot.classList.add('disponivel');
        }
    }

    toggleSlot(slot) {
        console.log('ToggleSlot chamado, classes atuais:', slot.className);
        
        // Verificar estado atual antes de remover classes
        const wasAvailable = slot.classList.contains('disponivel');
        
        // Forçar a remoção de ambas as classes primeiro
        slot.classList.remove('disponivel', 'indisponivel');
        
        // Força um reflow para garantir que as classes foram removidas
        slot.offsetHeight;
        
        // Adicionar nova classe baseada no estado anterior
        if (wasAvailable) {
            slot.classList.add('indisponivel');
            console.log('Mudou para indisponível');
        } else {
            slot.classList.add('disponivel');
            console.log('Mudou para disponível');
        }
        
        console.log('Classes finais:', slot.className);
    }

    limparTodasRestricoes() {
        const slots = document.querySelectorAll('.horario-slot');
        slots.forEach(slot => {
            slot.classList.remove('indisponivel');
            slot.classList.add('disponivel');
        });
        
        Utils.showNotification('Todas as restrições foram removidas', 'info');
    }

    mostrarModalConfirmacao() {
        if (!this.professorAtual || !this.turnoAtual) {
            Utils.showNotification('Selecione um professor e turno primeiro', 'warning');
            return;
        }

        document.getElementById('confirm-professor').textContent = this.professorAtual.nome;
        document.getElementById('confirm-turno').textContent = Utils.formatTurno(this.turnoAtual);
        
        const modal = new bootstrap.Modal(document.getElementById('modal-confirmacao'));
        modal.show();
    }

    async salvarRestricoes() {
        const restricoes = {};
        
        // Coletar restrições da tabela
        const slots = document.querySelectorAll('.horario-slot.indisponivel');
        
        slots.forEach(slot => {
            const dia = parseInt(slot.dataset.dia);
            const horario = parseInt(slot.dataset.horario);
            
            if (!restricoes[dia]) {
                restricoes[dia] = {};
            }
            
            restricoes[dia][horario] = true;
        });

        try {
            const response = await Utils.request('/api/restricoes', {
                method: 'POST',
                body: JSON.stringify({
                    professor_id: this.professorAtual.id,
                    turno: this.turnoAtual,
                    restricoes: restricoes
                })
            });

            if (response.success) {
                Utils.showNotification('Restrições salvas com sucesso!', 'success');
                
                // Fechar modal
                const modal = bootstrap.Modal.getInstance(document.getElementById('modal-confirmacao'));
                modal.hide();
                
                // Atualizar restrições atuais
                this.restricoesAtuais = restricoes;
                
            } else {
                Utils.showNotification('Erro ao salvar restrições', 'danger');
            }
        } catch (error) {
            Utils.showNotification('Erro ao salvar restrições', 'danger');
            console.error('Erro:', error);
        }
    }

    // Método para contar restrições
    contarRestricoes() {
        const slots = document.querySelectorAll('.horario-slot.indisponivel');
        return slots.length;
    }

    // Método para validar se há muitas restrições
    validarRestricoes() {
        const totalSlots = document.querySelectorAll('.horario-slot').length;
        const restricoes = this.contarRestricoes();
        const percentual = (restricoes / totalSlots) * 100;
        
        if (percentual > 80) {
            Utils.showNotification(
                'Atenção: Muitas restrições podem dificultar a geração da grade', 
                'warning'
            );
        }
        
        return percentual;
    }
}

// Inicializar quando o DOM estiver pronto
document.addEventListener('DOMContentLoaded', function() {
    window.restricoesTurnosManager = new RestricoesTurnosManager();
});