// Gerenciador da página de cadastro com turnos
class CadastroTurnosManager {
    constructor() {
        this.initializeEventListeners();
        this.loadData();
    }

    initializeEventListeners() {
        // Formulário de professores
        document.getElementById('form-professor').addEventListener('submit', (e) => {
            e.preventDefault();
            this.adicionarProfessor();
        });

        // Formulário de disciplinas
        document.getElementById('form-disciplina').addEventListener('submit', (e) => {
            e.preventDefault();
            this.adicionarDisciplina();
        });

        // Formulário de turmas
        document.getElementById('form-turma').addEventListener('submit', (e) => {
            e.preventDefault();
            this.adicionarTurma();
        });

        // Formulário de associações
        document.getElementById('form-associacao').addEventListener('submit', (e) => {
            e.preventDefault();
            this.criarAssociacoes();
        });

        // Botão limpar seleção
        document.getElementById('btn-limpar-selecao').addEventListener('click', () => {
            this.limparSelecaoTurmas();
        });

        // Listener para mudanças na seleção de turmas
        document.getElementById('select-turmas').addEventListener('change', () => {
            this.atualizarTurmasSelecionadas();
        });

        // Filtro de turno
        document.getElementById('filtro-turno').addEventListener('change', () => {
            this.filtrarTurmasPorTurno();
        });

        // Botões de gerenciamento de associações
        document.getElementById('btn-selecionar-todas').addEventListener('click', () => {
            this.selecionarTodasAssociacoes();
        });

        document.getElementById('btn-deletar-selecionadas').addEventListener('click', () => {
            this.deletarAssociacoesSelecionadas();
        });

        // Listener para dados carregados
        document.addEventListener('dataLoaded', (e) => {
            this.updateUI(e.detail);
        });
    }

    async loadData() {
        await DataManager.loadAll();
    }

    async adicionarProfessor() {
        const nome = document.getElementById('nome-professor').value.trim();
        
        if (!nome) {
            Utils.showNotification('Por favor, insira o nome do professor', 'warning');
            return;
        }

        try {
            const response = await Utils.request('/api/professores', {
                method: 'POST',
                body: JSON.stringify({ nome: nome })
            });

            if (response.success) {
                Utils.showNotification('Professor adicionado com sucesso!', 'success');
                document.getElementById('nome-professor').value = '';
                await this.loadData();
            } else {
                Utils.showNotification(response.error || 'Erro ao adicionar professor', 'danger');
            }
        } catch (error) {
            Utils.showNotification('Erro ao adicionar professor', 'danger');
        }
    }

    async adicionarDisciplina() {
        const nome = document.getElementById('nome-disciplina').value.trim();
        
        if (!nome) {
            Utils.showNotification('Por favor, insira o nome da disciplina', 'warning');
            return;
        }

        try {
            const response = await Utils.request('/api/disciplinas', {
                method: 'POST',
                body: JSON.stringify({ nome: nome })
            });

            if (response.success) {
                Utils.showNotification('Disciplina adicionada com sucesso!', 'success');
                document.getElementById('nome-disciplina').value = '';
                await this.loadData();
            } else {
                Utils.showNotification(response.error || 'Erro ao adicionar disciplina', 'danger');
            }
        } catch (error) {
            Utils.showNotification('Erro ao adicionar disciplina', 'danger');
        }
    }

    async adicionarTurma() {
        const nome = document.getElementById('nome-turma').value.trim();
        const turno = document.getElementById('turno-turma').value;
        const tipoEnsino = document.getElementById('tipo-ensino-turma').value;
        
        if (!nome || !turno || !tipoEnsino) {
            Utils.showNotification('Por favor, preencha todos os campos da turma', 'warning');
            return;
        }

        try {
            const response = await Utils.request('/api/turmas', {
                method: 'POST',
                body: JSON.stringify({ 
                    nome: nome,
                    turno: turno,
                    tipo_ensino: tipoEnsino
                })
            });

            if (response.success) {
                Utils.showNotification('Turma adicionada com sucesso!', 'success');
                document.getElementById('nome-turma').value = '';
                document.getElementById('turno-turma').value = '';
                document.getElementById('tipo-ensino-turma').value = '';
                await this.loadData();
            } else {
                Utils.showNotification(response.error || 'Erro ao adicionar turma', 'danger');
            }
        } catch (error) {
            Utils.showNotification('Erro ao adicionar turma', 'danger');
        }
    }

    async criarAssociacoes() {
        const professorId = document.getElementById('select-professor').value;
        const disciplinaId = document.getElementById('select-disciplina').value;
        const turmasSelect = document.getElementById('select-turmas');
        const turmasSelecionadas = Array.from(turmasSelect.selectedOptions).map(option => option.value);
        const aulasSemanais = document.getElementById('aulas-semanais').value;
        const aulasDuplas = document.getElementById('aulas-duplas').checked;
        const aulasTriplas = document.getElementById('aulas-triplas').checked;

        if (!professorId || !disciplinaId || turmasSelecionadas.length === 0 || !aulasSemanais) {
            Utils.showNotification('Por favor, preencha todos os campos obrigatórios e selecione pelo menos uma turma', 'warning');
            return;
        }

        // Verificar se todas as turmas selecionadas são do mesmo turno
        const turmas = turmasSelecionadas.map(id => DataManager.getTurma(parseInt(id)));
        const turnos = [...new Set(turmas.map(t => t.turno))];
        
        if (turnos.length > 1) {
            Utils.showNotification('Todas as turmas selecionadas devem ser do mesmo turno', 'warning');
            return;
        }

        let sucessos = 0;
        let erros = 0;

        // Criar uma associação para cada turma selecionada
        for (const turmaId of turmasSelecionadas) {
            const associacao = {
                professor_id: parseInt(professorId),
                disciplina_id: parseInt(disciplinaId),
                turma_id: parseInt(turmaId),
                aulas_semanais: parseInt(aulasSemanais),
                aulas_duplas: aulasDuplas,
                aulas_triplas: aulasTriplas
            };

            try {
                const response = await Utils.request('/api/associacoes', {
                    method: 'POST',
                    body: JSON.stringify(associacao)
                });

                if (response.success) {
                    sucessos++;
                } else {
                    erros++;
                }
            } catch (error) {
                erros++;
            }
        }

        // Mostrar resultado
        if (sucessos > 0 && erros === 0) {
            Utils.showNotification(`${sucessos} associação(ões) criada(s) com sucesso!`, 'success');
        } else if (sucessos > 0 && erros > 0) {
            Utils.showNotification(`${sucessos} associação(ões) criada(s), ${erros} erro(s)`, 'warning');
        } else {
            Utils.showNotification('Erro ao criar associações', 'danger');
        }

        if (sucessos > 0) {
            this.limparFormularioAssociacao();
            await this.loadData();
        }
    }

    limparFormularioAssociacao() {
        document.getElementById('select-professor').value = '';
        document.getElementById('select-disciplina').value = '';
        document.getElementById('filtro-turno').value = '';
        document.getElementById('select-turmas').selectedIndex = -1;
        document.getElementById('aulas-semanais').value = '';
        document.getElementById('aulas-duplas').checked = false;
        document.getElementById('aulas-triplas').checked = false;
        this.atualizarTurmasSelecionadas();
        this.filtrarTurmasPorTurno();
    }

    limparSelecaoTurmas() {
        const turmasSelect = document.getElementById('select-turmas');
        turmasSelect.selectedIndex = -1;
        this.atualizarTurmasSelecionadas();
        Utils.showNotification('Seleção de turmas limpa', 'info');
    }

    filtrarTurmasPorTurno() {
        const filtroTurno = document.getElementById('filtro-turno').value;
        const selectTurmas = document.getElementById('select-turmas');
        
        // Limpar seleção atual
        selectTurmas.selectedIndex = -1;
        this.atualizarTurmasSelecionadas();
        
        // Recriar opções filtradas
        this.updateSelectsTurmas(DataManager.data.turmas, filtroTurno);
    }

    updateUI(data) {
        this.updateListaProfessores(data.professores);
        this.updateListaDisciplinas(data.disciplinas);
        this.updateListaTurmas(data.turmas);
        this.updateSelectsProfessores(data.professores);
        this.updateSelectsDisciplinas(data.disciplinas);
        this.updateSelectsTurmas(data.turmas);
        this.updateListaAssociacoes(data.associacoes, data.professores, data.disciplinas, data.turmas);
    }

    updateListaProfessores(professores) {
        const container = document.getElementById('lista-professores');
        
        if (professores.length === 0) {
            container.innerHTML = '<p class="text-muted">Nenhum professor cadastrado.</p>';
            return;
        }

        container.innerHTML = professores.map(professor => `
            <div class="item-lista">
                <span>${professor.nome}</span>
                <small class="text-muted">ID: ${professor.id}</small>
            </div>
        `).join('');
    }

    updateListaDisciplinas(disciplinas) {
        const container = document.getElementById('lista-disciplinas');
        
        if (disciplinas.length === 0) {
            container.innerHTML = '<p class="text-muted">Nenhuma disciplina cadastrada.</p>';
            return;
        }

        container.innerHTML = disciplinas.map(disciplina => `
            <div class="item-lista">
                <span>${disciplina.nome}</span>
                <small class="text-muted">ID: ${disciplina.id}</small>
            </div>
        `).join('');
    }

    updateListaTurmas(turmas) {
        const container = document.getElementById('lista-turmas');
        
        if (turmas.length === 0) {
            container.innerHTML = '<p class="text-muted">Nenhuma turma cadastrada.</p>';
            return;
        }

        container.innerHTML = turmas.map(turma => `
            <div class="item-lista">
                <div>
                    <span>${turma.nome}</span>
                    <span class="badge turno-${turma.turno} ms-2">${Utils.formatTurno(turma.turno)}</span>
                    <br>
                    <small class="text-muted">${Utils.formatTipoEnsino(turma.tipo_ensino)} | ID: ${turma.id}</small>
                </div>
            </div>
        `).join('');
    }

    updateSelectsProfessores(professores) {
        const select = document.getElementById('select-professor');
        select.innerHTML = '<option value="">Selecione...</option>';
        
        professores.forEach(professor => {
            const option = document.createElement('option');
            option.value = professor.id;
            option.textContent = professor.nome;
            select.appendChild(option);
        });
    }

    updateSelectsDisciplinas(disciplinas) {
        const select = document.getElementById('select-disciplina');
        select.innerHTML = '<option value="">Selecione...</option>';
        
        disciplinas.forEach(disciplina => {
            const option = document.createElement('option');
            option.value = disciplina.id;
            option.textContent = disciplina.nome;
            select.appendChild(option);
        });
    }

    updateSelectsTurmas(turmas, filtroTurno = '') {
        const select = document.getElementById('select-turmas');
        select.innerHTML = '';
        
        const turmasFiltradas = filtroTurno ? 
            turmas.filter(t => t.turno === filtroTurno) : 
            turmas;
        
        turmasFiltradas.forEach(turma => {
            const option = document.createElement('option');
            option.value = turma.id;
            option.textContent = `${turma.nome} (${Utils.formatTurno(turma.turno)})`;
            option.dataset.turno = turma.turno;
            option.dataset.nome = turma.nome;
            select.appendChild(option);
        });
        
        // Limpar seleção visual
        this.atualizarTurmasSelecionadas();
    }

    atualizarTurmasSelecionadas() {
        const select = document.getElementById('select-turmas');
        const infoDiv = document.getElementById('turmas-selecionadas-info');
        const tagsDiv = document.getElementById('turmas-tags');
        const selectedOptions = Array.from(select.selectedOptions);
        
        if (selectedOptions.length === 0) {
            infoDiv.style.display = 'none';
            return;
        }
        
        // Mostrar div de informações
        infoDiv.style.display = 'block';
        
        // Criar tags para cada turma selecionada
        tagsDiv.innerHTML = '';
        selectedOptions.forEach(option => {
            const turno = option.dataset.turno;
            const tag = document.createElement('span');
            tag.className = `turma-tag turno-${turno}`;
            tag.innerHTML = `
                ${option.textContent}
                <span class="remove" onclick="this.parentElement.parentElement.parentElement.parentElement.querySelector('#select-turmas option[value=\"${option.value}\"]').selected = false; window.cadastroTurnosManager.atualizarTurmasSelecionadas();">×</span>
            `;
            tagsDiv.appendChild(tag);
        });
    }

    updateListaAssociacoes(associacoes, professores, disciplinas, turmas) {
        const container = document.getElementById('lista-associacoes');
        
        if (associacoes.length === 0) {
            container.innerHTML = '<p class="text-muted">Nenhuma associação criada.</p>';
            this.atualizarBotoesSelecionadas();
            return;
        }

        // Agrupar por turno
        const associacoesPorTurno = {
            manha: [],
            tarde: []
        };

        associacoes.forEach(assoc => {
            const turma = turmas.find(t => t.id === assoc.turma_id);
            if (turma) {
                associacoesPorTurno[turma.turno].push(assoc);
            }
        });

        let html = '';

        Object.keys(associacoesPorTurno).forEach(turno => {
            const associacoesTurno = associacoesPorTurno[turno];
            if (associacoesTurno.length > 0) {
                html += `
                    <h6 class="mt-3">
                        <i class="fas fa-${turno === 'manha' ? 'sun' : 'moon'} me-2"></i>
                        ${Utils.formatTurno(turno)}
                        <span class="badge turno-${turno} ms-2">${associacoesTurno.length} associações</span>
                    </h6>
                `;

                associacoesTurno.forEach(assoc => {
                    const professor = professores.find(p => p.id === assoc.professor_id);
                    const disciplina = disciplinas.find(d => d.id === assoc.disciplina_id);
                    const turma = turmas.find(t => t.id === assoc.turma_id);

                    const configuracoes = [];
                    if (assoc.aulas_duplas) configuracoes.push('Duplas');
                    if (assoc.aulas_triplas) configuracoes.push('Triplas');

                    html += `
                        <div class="associacao-item" data-id="${assoc.id}">
                            <input type="checkbox" class="form-check-input associacao-checkbox" data-id="${assoc.id}">
                            <div class="associacao-info">
                                <div>
                                    <strong>${professor?.nome || 'Professor não encontrado'}</strong> | 
                                    ${disciplina?.nome || 'Disciplina não encontrada'} | 
                                    ${turma?.nome || 'Turma não encontrada'}
                                    <span class="badge turno-${turma?.turno} ms-2">${Utils.formatTurno(turma?.turno)}</span>
                                </div>
                                <div class="associacao-detalhes">
                                    ${assoc.aulas_semanais} aulas/semana
                                    ${configuracoes.length > 0 ? ` | ${configuracoes.join(', ')}` : ''}
                                    | ${Utils.formatTipoEnsino(turma?.tipo_ensino)}
                                </div>
                                <div class="associacao-acoes">
                                    <button type="button" class="btn btn-outline-primary btn-acao" onclick="window.cadastroTurnosManager.editarAssociacao(${assoc.id})">
                                        <i class="fas fa-edit me-1"></i>Editar
                                    </button>
                                    <button type="button" class="btn btn-outline-danger btn-acao" onclick="window.cadastroTurnosManager.deletarAssociacao(${assoc.id})">
                                        <i class="fas fa-trash me-1"></i>Deletar
                                    </button>
                                </div>
                            </div>
                        </div>
                    `;
                });
            }
        });

        container.innerHTML = html || '<p class="text-muted">Nenhuma associação criada.</p>';
        
        // Adicionar listeners para checkboxes
        this.adicionarListenersCheckboxes();
        this.atualizarBotoesSelecionadas();
    }

    adicionarListenersCheckboxes() {
        const checkboxes = document.querySelectorAll('.associacao-checkbox');
        checkboxes.forEach(checkbox => {
            checkbox.addEventListener('change', () => {
                const item = checkbox.closest('.associacao-item');
                if (checkbox.checked) {
                    item.classList.add('selecionada');
                } else {
                    item.classList.remove('selecionada');
                }
                this.atualizarBotoesSelecionadas();
            });
        });
    }

    atualizarBotoesSelecionadas() {
        const checkboxes = document.querySelectorAll('.associacao-checkbox');
        const selecionadas = document.querySelectorAll('.associacao-checkbox:checked');
        const btnDeletar = document.getElementById('btn-deletar-selecionadas');
        const btnSelecionar = document.getElementById('btn-selecionar-todas');
        
        if (selecionadas.length > 0) {
            btnDeletar.style.display = 'inline-block';
            btnDeletar.textContent = `Deletar ${selecionadas.length} Selecionada${selecionadas.length > 1 ? 's' : ''}`;
        } else {
            btnDeletar.style.display = 'none';
        }
        
        if (checkboxes.length > 0) {
            btnSelecionar.innerHTML = selecionadas.length === checkboxes.length ? 
                '<i class="fas fa-square me-1"></i>Desmarcar Todas' : 
                '<i class="fas fa-check-square me-1"></i>Selecionar Todas';
        }
    }

    selecionarTodasAssociacoes() {
        const checkboxes = document.querySelectorAll('.associacao-checkbox');
        const todasSelecionadas = document.querySelectorAll('.associacao-checkbox:checked').length === checkboxes.length;
        
        checkboxes.forEach(checkbox => {
            checkbox.checked = !todasSelecionadas;
            const item = checkbox.closest('.associacao-item');
            if (checkbox.checked) {
                item.classList.add('selecionada');
            } else {
                item.classList.remove('selecionada');
            }
        });
        
        this.atualizarBotoesSelecionadas();
    }

    async deletarAssociacoesSelecionadas() {
        const selecionadas = document.querySelectorAll('.associacao-checkbox:checked');
        const ids = Array.from(selecionadas).map(cb => parseInt(cb.dataset.id));
        
        if (ids.length === 0) {
            Utils.showNotification('Nenhuma associação selecionada', 'warning');
            return;
        }
        
        const confirmado = await Utils.confirm(
            `Tem certeza que deseja deletar ${ids.length} associação(ões) selecionada(s)?`,
            'Confirmar Exclusão'
        );
        
        if (!confirmado) return;
        
        try {
            const response = await Utils.request('/api/associacoes/bulk-delete', {
                method: 'POST',
                body: JSON.stringify({ ids: ids })
            });
            
            if (response.success) {
                Utils.showNotification(response.message, 'success');
                await this.loadData();
            } else {
                Utils.showNotification(response.error || 'Erro ao deletar associações', 'danger');
            }
        } catch (error) {
            Utils.showNotification('Erro ao deletar associações', 'danger');
        }
    }

    async editarAssociacao(id) {
        try {
            // Buscar dados da associação
            const response = await Utils.request(`/api/associacoes/${id}`);
            
            if (!response.id) {
                Utils.showNotification('Associação não encontrada', 'danger');
                return;
            }
            
            this.mostrarModalEdicao(response);
        } catch (error) {
            Utils.showNotification('Erro ao carregar dados da associação', 'danger');
        }
    }

    async deletarAssociacao(id) {
        const confirmado = await Utils.confirm(
            'Tem certeza que deseja deletar esta associação?',
            'Confirmar Exclusão'
        );
        
        if (!confirmado) return;
        
        try {
            const response = await Utils.request(`/api/associacoes/${id}`, {
                method: 'DELETE'
            });
            
            if (response.success) {
                Utils.showNotification('Associação deletada com sucesso!', 'success');
                await this.loadData();
            } else {
                Utils.showNotification(response.error || 'Erro ao deletar associação', 'danger');
            }
        } catch (error) {
            Utils.showNotification('Erro ao deletar associação', 'danger');
        }
    }

    mostrarModalEdicao(associacao) {
        // Criar modal de edição
        const modal = document.createElement('div');
        modal.className = 'modal fade modal-edicao';
        modal.innerHTML = `
            <div class="modal-dialog modal-lg">
                <div class="modal-content">
                    <div class="modal-header">
                        <h5 class="modal-title">Editar Associação</h5>
                        <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
                    </div>
                    <div class="modal-body">
                        <form id="form-edicao-associacao">
                            <div class="row g-3">
                                <div class="col-md-4">
                                    <label for="edit-professor" class="form-label">Professor</label>
                                    <select class="form-select" id="edit-professor" required>
                                        <option value="">Selecione...</option>
                                    </select>
                                </div>
                                <div class="col-md-4">
                                    <label for="edit-disciplina" class="form-label">Disciplina</label>
                                    <select class="form-select" id="edit-disciplina" required>
                                        <option value="">Selecione...</option>
                                    </select>
                                </div>
                                <div class="col-md-4">
                                    <label for="edit-turma" class="form-label">Turma</label>
                                    <select class="form-select" id="edit-turma" required>
                                        <option value="">Selecione...</option>
                                    </select>
                                </div>
                                <div class="col-md-4">
                                    <label for="edit-aulas-semanais" class="form-label">Aulas/Semana</label>
                                    <input type="number" class="form-control" id="edit-aulas-semanais" min="1" max="15" required>
                                </div>
                                <div class="col-md-4">
                                    <label class="form-label">Configurações</label>
                                    <div class="form-check">
                                        <input class="form-check-input" type="checkbox" id="edit-aulas-duplas">
                                        <label class="form-check-label" for="edit-aulas-duplas">
                                            Aulas duplas
                                        </label>
                                    </div>
                                    <div class="form-check">
                                        <input class="form-check-input" type="checkbox" id="edit-aulas-triplas">
                                        <label class="form-check-label" for="edit-aulas-triplas">
                                            Aulas triplas
                                        </label>
                                    </div>
                                </div>
                            </div>
                        </form>
                    </div>
                    <div class="modal-footer">
                        <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Cancelar</button>
                        <button type="button" class="btn btn-primary" id="btn-salvar-edicao">
                            <i class="fas fa-save me-1"></i>Salvar Alterações
                        </button>
                    </div>
                </div>
            </div>
        `;
        
        document.body.appendChild(modal);
        const bsModal = new bootstrap.Modal(modal);
        
        // Preencher selects
        this.preencherSelectsEdicao();
        
        // Preencher dados atuais
        document.getElementById('edit-professor').value = associacao.professor_id;
        document.getElementById('edit-disciplina').value = associacao.disciplina_id;
        document.getElementById('edit-turma').value = associacao.turma_id;
        document.getElementById('edit-aulas-semanais').value = associacao.aulas_semanais;
        document.getElementById('edit-aulas-duplas').checked = associacao.aulas_duplas || false;
        document.getElementById('edit-aulas-triplas').checked = associacao.aulas_triplas || false;
        
        // Listener para salvar
        document.getElementById('btn-salvar-edicao').addEventListener('click', () => {
            this.salvarEdicaoAssociacao(associacao.id, bsModal);
        });
        
        // Remover modal quando fechar
        modal.addEventListener('hidden.bs.modal', () => {
            modal.remove();
        });
        
        bsModal.show();
    }

    preencherSelectsEdicao() {
        // Preencher professores
        const selectProfessor = document.getElementById('edit-professor');
        selectProfessor.innerHTML = '<option value="">Selecione...</option>';
        DataManager.data.professores.forEach(professor => {
            const option = document.createElement('option');
            option.value = professor.id;
            option.textContent = professor.nome;
            selectProfessor.appendChild(option);
        });
        
        // Preencher disciplinas
        const selectDisciplina = document.getElementById('edit-disciplina');
        selectDisciplina.innerHTML = '<option value="">Selecione...</option>';
        DataManager.data.disciplinas.forEach(disciplina => {
            const option = document.createElement('option');
            option.value = disciplina.id;
            option.textContent = disciplina.nome;
            selectDisciplina.appendChild(option);
        });
        
        // Preencher turmas
        const selectTurma = document.getElementById('edit-turma');
        selectTurma.innerHTML = '<option value="">Selecione...</option>';
        DataManager.data.turmas.forEach(turma => {
            const option = document.createElement('option');
            option.value = turma.id;
            option.textContent = `${turma.nome} (${Utils.formatTurno(turma.turno)})`;
            selectTurma.appendChild(option);
        });
    }

    async salvarEdicaoAssociacao(id, modal) {
        const professorId = document.getElementById('edit-professor').value;
        const disciplinaId = document.getElementById('edit-disciplina').value;
        const turmaId = document.getElementById('edit-turma').value;
        const aulasSemanais = document.getElementById('edit-aulas-semanais').value;
        const aulasDuplas = document.getElementById('edit-aulas-duplas').checked;
        const aulasTriplas = document.getElementById('edit-aulas-triplas').checked;
        
        if (!professorId || !disciplinaId || !turmaId || !aulasSemanais) {
            Utils.showNotification('Por favor, preencha todos os campos obrigatórios', 'warning');
            return;
        }
        
        const dadosAtualizacao = {
            professor_id: parseInt(professorId),
            disciplina_id: parseInt(disciplinaId),
            turma_id: parseInt(turmaId),
            aulas_semanais: parseInt(aulasSemanais),
            aulas_duplas: aulasDuplas,
            aulas_triplas: aulasTriplas
        };
        
        try {
            const response = await Utils.request(`/api/associacoes/${id}`, {
                method: 'PUT',
                body: JSON.stringify(dadosAtualizacao)
            });
            
            if (response.success) {
                Utils.showNotification('Associação atualizada com sucesso!', 'success');
                modal.hide();
                await this.loadData();
            } else {
                Utils.showNotification(response.error || 'Erro ao atualizar associação', 'danger');
            }
        } catch (error) {
            Utils.showNotification('Erro ao atualizar associação', 'danger');
        }
    }
}

// Inicializar quando o DOM estiver pronto
document.addEventListener('DOMContentLoaded', function() {
    window.cadastroTurnosManager = new CadastroTurnosManager();
});