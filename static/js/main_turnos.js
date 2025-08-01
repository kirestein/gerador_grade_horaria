// Utilitários globais para sistema com turnos
const Utils = {
    // Fazer requisições AJAX
    async request(url, options = {}) {
        const defaultOptions = {
            headers: {
                'Content-Type': 'application/json',
            },
        };
        
        const finalOptions = { ...defaultOptions, ...options };
        
        try {
            const response = await fetch(url, finalOptions);
            const data = await response.json();
            return data;
        } catch (error) {
            console.error('Erro na requisição:', error);
            throw error;
        }
    },

    // Mostrar notificação
    showNotification(message, type = 'info') {
        // Remover notificações existentes
        const existingNotifications = document.querySelectorAll('.notification');
        existingNotifications.forEach(notification => notification.remove());

        // Criar nova notificação
        const notification = document.createElement('div');
        notification.className = `alert alert-${type} notification position-fixed`;
        notification.style.cssText = `
            top: 20px;
            right: 20px;
            z-index: 9999;
            min-width: 300px;
            box-shadow: 0 0.5rem 1rem rgba(0, 0, 0, 0.15);
        `;
        notification.innerHTML = `
            <div class="d-flex align-items-center">
                <div class="flex-grow-1">${message}</div>
                <button type="button" class="btn-close ms-2" onclick="this.parentElement.parentElement.remove()"></button>
            </div>
        `;

        document.body.appendChild(notification);

        // Remover automaticamente após 5 segundos
        setTimeout(() => {
            if (notification.parentElement) {
                notification.remove();
            }
        }, 5000);
    },

    // Formatar texto para exibição
    formatText(text) {
        return text.charAt(0).toUpperCase() + text.slice(1).toLowerCase();
    },

    // Validar se um valor não está vazio
    isNotEmpty(value) {
        return value !== null && value !== undefined && value.toString().trim() !== '';
    },

    // Debounce para otimizar eventos
    debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    },

    // Mostrar/esconder loading
    showLoading(element, show = true) {
        if (show) {
            element.classList.add('loading');
            element.style.pointerEvents = 'none';
        } else {
            element.classList.remove('loading');
            element.style.pointerEvents = 'auto';
        }
    },

    // Confirmar ação
    async confirm(message, title = 'Confirmar') {
        return new Promise((resolve) => {
            const modal = document.createElement('div');
            modal.className = 'modal fade';
            modal.innerHTML = `
                <div class="modal-dialog">
                    <div class="modal-content">
                        <div class="modal-header">
                            <h5 class="modal-title">${title}</h5>
                            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
                        </div>
                        <div class="modal-body">
                            <p>${message}</p>
                        </div>
                        <div class="modal-footer">
                            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Cancelar</button>
                            <button type="button" class="btn btn-primary confirm-btn">Confirmar</button>
                        </div>
                    </div>
                </div>
            `;

            document.body.appendChild(modal);
            const bsModal = new bootstrap.Modal(modal);
            
            modal.querySelector('.confirm-btn').addEventListener('click', () => {
                bsModal.hide();
                resolve(true);
            });

            modal.addEventListener('hidden.bs.modal', () => {
                modal.remove();
                resolve(false);
            });

            bsModal.show();
        });
    },

    // Formatar nome do turno
    formatTurno(turno) {
        const turnos = {
            'manha': 'Manhã',
            'tarde': 'Tarde'
        };
        return turnos[turno] || turno;
    },

    // Formatar tipo de ensino
    formatTipoEnsino(tipo) {
        const tipos = {
            'fundamental2': 'Fundamental II',
            'medio': 'Ensino Médio'
        };
        return tipos[tipo] || tipo;
    },

    // Obter cor do turno
    getTurnoCor(turno) {
        const cores = {
            'manha': '#ffc107',
            'tarde': '#fd7e14'
        };
        return cores[turno] || '#6c757d';
    }
};

// Gerenciador de dados globais para turnos
const DataManager = {
    data: {
        professores: [],
        disciplinas: [],
        turmas: [],
        associacoes: [],
        restricoes: {},
        grades_geradas: {
            manha: null,
            tarde: null
        },
        turnos: {},
        tipos_ensino: {}
    },

    // Carregar todos os dados
    async loadAll() {
        try {
            const [professores, disciplinas, turmas, associacoes, restricoes, turnos, tipos_ensino] = await Promise.all([
                Utils.request('/api/professores'),
                Utils.request('/api/disciplinas'),
                Utils.request('/api/turmas'),
                Utils.request('/api/associacoes'),
                Utils.request('/api/restricoes'),
                Utils.request('/api/turnos'),
                Utils.request('/api/tipos-ensino')
            ]);

            this.data.professores = professores;
            this.data.disciplinas = disciplinas;
            this.data.turmas = turmas;
            this.data.associacoes = associacoes;
            this.data.restricoes = restricoes;
            this.data.turnos = turnos;
            this.data.tipos_ensino = tipos_ensino;

            // Carregar grades se existirem
            try {
                const gradeManha = await Utils.request('/api/grade/manha');
                const gradeTarde = await Utils.request('/api/grade/tarde');
                this.data.grades_geradas.manha = gradeManha;
                this.data.grades_geradas.tarde = gradeTarde;
            } catch (error) {
                // Grades podem não existir ainda
            }

            // Disparar evento de dados carregados
            document.dispatchEvent(new CustomEvent('dataLoaded', { detail: this.data }));
        } catch (error) {
            console.error('Erro ao carregar dados:', error);
            Utils.showNotification('Erro ao carregar dados do sistema', 'danger');
        }
    },

    // Obter professor por ID
    getProfessor(id) {
        return this.data.professores.find(p => p.id === parseInt(id));
    },

    // Obter disciplina por ID
    getDisciplina(id) {
        return this.data.disciplinas.find(d => d.id === parseInt(id));
    },

    // Obter turma por ID
    getTurma(id) {
        return this.data.turmas.find(t => t.id === parseInt(id));
    },

    // Filtrar turmas por turno
    getTurmasPorTurno(turno) {
        return this.data.turmas.filter(t => t.turno === turno);
    },

    // Validar se há dados suficientes para gerar grade
    validateData(turno = null) {
        const errors = [];

        if (this.data.professores.length === 0) {
            errors.push('Nenhum professor cadastrado');
        }

        if (this.data.disciplinas.length === 0) {
            errors.push('Nenhuma disciplina cadastrada');
        }

        if (this.data.turmas.length === 0) {
            errors.push('Nenhuma turma cadastrada');
        }

        if (turno) {
            const turmasDoTurno = this.getTurmasPorTurno(turno);
            if (turmasDoTurno.length === 0) {
                errors.push(`Nenhuma turma cadastrada para o turno ${Utils.formatTurno(turno)}`);
            }

            const associacoesDoTurno = this.data.associacoes.filter(assoc => {
                const turma = this.getTurma(assoc.turma_id);
                return turma && turma.turno === turno;
            });

            if (associacoesDoTurno.length === 0) {
                errors.push(`Nenhuma associação criada para o turno ${Utils.formatTurno(turno)}`);
            }
        } else {
            if (this.data.associacoes.length === 0) {
                errors.push('Nenhuma associação professor-disciplina-turma criada');
            }
        }

        return {
            valid: errors.length === 0,
            errors: errors
        };
    }
};

// Configurações globais para turnos
const Config = {
    TURNOS: {
        'manha': 'Manhã',
        'tarde': 'Tarde'
    },
    TIPOS_ENSINO: {
        'fundamental2': 'Fundamental II',
        'medio': 'Ensino Médio'
    },
    DIAS_SEMANA: ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta']
};

// Inicialização quando o DOM estiver pronto
document.addEventListener('DOMContentLoaded', function() {
    // Carregar dados iniciais
    DataManager.loadAll();

    // Adicionar listeners globais
    document.addEventListener('click', function(e) {
        // Fechar dropdowns ao clicar fora
        if (!e.target.closest('.dropdown')) {
            const dropdowns = document.querySelectorAll('.dropdown-menu.show');
            dropdowns.forEach(dropdown => {
                dropdown.classList.remove('show');
            });
        }
    });

    // Adicionar suporte a tooltips do Bootstrap
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Adicionar suporte a popovers do Bootstrap
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
});

// Exportar para uso global
window.Utils = Utils;
window.DataManager = DataManager;
window.Config = Config;