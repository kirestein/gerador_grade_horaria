// Gerenciador da página de geração de grade com turnos
class GerarGradeTurnosManager {
    constructor() {
        this.initializeEventListeners();
        this.loadData();
    }

    initializeEventListeners() {
        // Botões de gerar grade
        document.getElementById('btn-gerar-manha').addEventListener('click', () => {
            this.gerarGrade('manha');
        });

        document.getElementById('btn-gerar-tarde').addEventListener('click', () => {
            this.gerarGrade('tarde');
        });

        // Botões de validar
        document.getElementById('btn-validar-manha').addEventListener('click', () => {
            this.validarDados('manha');
        });

        document.getElementById('btn-validar-tarde').addEventListener('click', () => {
            this.validarDados('tarde');
        });

        // Botão visualizar grade no modal
        document.getElementById('btn-visualizar-grade').addEventListener('click', () => {
            window.location.href = '/visualizar-grade';
        });

        // Listener para dados carregados
        document.addEventListener('dataLoaded', (e) => {
            this.updateUI(e.detail);
        });
    }

    async loadData() {
        await DataManager.loadAll();
    }

    updateUI(data) {
        this.atualizarContadores(data);
        this.verificarStatusGrades();
    }

    atualizarContadores(data) {
        // Contar turmas por turno
        const turmasManha = data.turmas.filter(t => t.turno === 'manha').length;
        const turmasTarde = data.turmas.filter(t => t.turno === 'tarde').length;

        document.getElementById('count-turmas-manha').textContent = turmasManha;
        document.getElementById('count-turmas-tarde').textContent = turmasTarde;

        // Contar associações por turno
        const associacoesManha = data.associacoes.filter(a => {
            const turma = data.turmas.find(t => t.id === a.turma_id);
            return turma && turma.turno === 'manha';
        }).length;

        const associacoesTarde = data.associacoes.filter(a => {
            const turma = data.turmas.find(t => t.id === a.turma_id);
            return turma && turma.turno === 'tarde';
        }).length;

        document.getElementById('count-associacoes-manha').textContent = associacoesManha;
        document.getElementById('count-associacoes-tarde').textContent = associacoesTarde;
    }

    async verificarStatusGrades() {
        try {
            // Verificar grade da manhã
            const gradeManha = await Utils.request('/api/grade/manha');
            if (gradeManha && Object.keys(gradeManha).length > 0) {
                this.atualizarStatusGrade('manha', 'gerada');
            } else {
                this.atualizarStatusGrade('manha', 'nao-gerada');
            }
        } catch (error) {
            this.atualizarStatusGrade('manha', 'nao-gerada');
        }

        try {
            // Verificar grade da tarde
            const gradeTarde = await Utils.request('/api/grade/tarde');
            if (gradeTarde && Object.keys(gradeTarde).length > 0) {
                this.atualizarStatusGrade('tarde', 'gerada');
            } else {
                this.atualizarStatusGrade('tarde', 'nao-gerada');
            }
        } catch (error) {
            this.atualizarStatusGrade('tarde', 'nao-gerada');
        }
    }

    atualizarStatusGrade(turno, status) {
        const statusElement = document.getElementById(`status-text-${turno}`);
        
        statusElement.className = 'badge';
        
        switch (status) {
            case 'gerada':
                statusElement.classList.add('bg-success');
                statusElement.textContent = 'Grade Gerada';
                break;
            case 'gerando':
                statusElement.classList.add('bg-warning');
                statusElement.textContent = 'Gerando...';
                break;
            case 'erro':
                statusElement.classList.add('bg-danger');
                statusElement.textContent = 'Erro na Geração';
                break;
            default:
                statusElement.classList.add('bg-secondary');
                statusElement.textContent = 'Não Gerada';
        }
    }

    validarDados(turno) {
        const validacao = DataManager.validateData(turno);
        
        if (validacao.valid) {
            Utils.showNotification(`Dados do turno ${Utils.formatTurno(turno)} estão válidos!`, 'success');
        } else {
            const erros = validacao.errors.join('<br>');
            Utils.showNotification(`Problemas encontrados no turno ${Utils.formatTurno(turno)}:<br>${erros}`, 'danger');
        }
    }

    async gerarGrade(turno) {
        // Validar dados primeiro
        const validacao = DataManager.validateData(turno);
        
        if (!validacao.valid) {
            const erros = validacao.errors.join('<br>');
            Utils.showNotification(`Não é possível gerar a grade:<br>${erros}`, 'danger');
            return;
        }

        // Mostrar modal de progresso
        this.mostrarModalProgresso(turno);
        
        // Atualizar status
        this.atualizarStatusGrade(turno, 'gerando');

        try {
            // Simular progresso
            this.atualizarProgresso(20, 'Validando dados...');
            await this.delay(500);

            this.atualizarProgresso(40, 'Preparando aulas...');
            await this.delay(500);

            this.atualizarProgresso(60, 'Alocando horários...');
            await this.delay(500);

            this.atualizarProgresso(80, 'Verificando conflitos...');
            await this.delay(500);

            // Fazer requisição para gerar grade
            const response = await Utils.request(`/api/gerar-grade/${turno}`, {
                method: 'POST'
            });

            this.atualizarProgresso(100, 'Finalizando...');
            await this.delay(500);

            // Fechar modal de progresso
            this.fecharModalProgresso();

            if (response.success) {
                this.atualizarStatusGrade(turno, 'gerada');
                this.mostrarResultadoSucesso(turno, response.estatisticas || {});
            } else {
                this.atualizarStatusGrade(turno, 'erro');
                this.mostrarResultadoErro(turno, response.error);
            }

        } catch (error) {
            this.fecharModalProgresso();
            this.atualizarStatusGrade(turno, 'erro');
            this.mostrarResultadoErro(turno, 'Erro de comunicação com o servidor');
        }
    }

    mostrarModalProgresso(turno) {
        document.getElementById('progresso-texto').textContent = `Gerando grade do turno ${Utils.formatTurno(turno)}...`;
        document.getElementById('barra-progresso').style.width = '0%';
        
        const modal = new bootstrap.Modal(document.getElementById('modal-progresso'));
        modal.show();
    }

    atualizarProgresso(percentual, texto) {
        document.getElementById('progresso-texto').textContent = texto;
        document.getElementById('barra-progresso').style.width = `${percentual}%`;
    }

    fecharModalProgresso() {
        const modal = bootstrap.Modal.getInstance(document.getElementById('modal-progresso'));
        if (modal) {
            modal.hide();
        }
    }

    mostrarResultadoSucesso(turno, estatisticas) {
        const titulo = document.getElementById('resultado-titulo');
        const conteudo = document.getElementById('resultado-conteudo');
        
        titulo.innerHTML = `<i class="fas fa-check-circle text-success me-2"></i>Grade do ${Utils.formatTurno(turno)} Gerada com Sucesso!`;
        
        // Criar HTML das estatísticas
        let htmlEstatisticas = '';
        
        if (estatisticas && Object.keys(estatisticas).length > 0) {
            // Estatísticas por professor
            let htmlProfessores = '';
            if (estatisticas.aulas_por_professor) {
                for (const [professor, aulas] of Object.entries(estatisticas.aulas_por_professor)) {
                    htmlProfessores += `<li><i class="fas fa-user-tie me-1"></i>${professor}: ${aulas} aulas</li>`;
                }
            }
            
            // Estatísticas por disciplina
            let htmlDisciplinas = '';
            if (estatisticas.aulas_por_disciplina) {
                for (const [disciplina, aulas] of Object.entries(estatisticas.aulas_por_disciplina)) {
                    htmlDisciplinas += `<li><i class="fas fa-book me-1"></i>${disciplina}: ${aulas} aulas</li>`;
                }
            }
            
            // Ocupação por dia
            let htmlDias = '';
            if (estatisticas.ocupacao_por_dia) {
                const dias = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta'];
                estatisticas.ocupacao_por_dia.forEach((aulas, index) => {
                    htmlDias += `<li><i class="fas fa-calendar-day me-1"></i>${dias[index]}: ${aulas} aulas</li>`;
                });
            }
            
            htmlEstatisticas = `
                <div class="row mt-3">
                    <div class="col-md-4">
                        <h6><i class="fas fa-chart-bar me-2"></i>Resumo Geral</h6>
                        <ul class="list-unstyled">
                            <li><i class="fas fa-clock me-1"></i>Total de aulas: ${estatisticas.total_aulas || 0}</li>
                            <li><i class="fas fa-percentage me-1"></i>Taxa de ocupação: ${estatisticas.taxa_ocupacao || 0}%</li>
                        </ul>
                    </div>
                    <div class="col-md-4">
                        <h6><i class="fas fa-users me-2"></i>Por Professor</h6>
                        <ul class="list-unstyled small">
                            ${htmlProfessores}
                        </ul>
                    </div>
                    <div class="col-md-4">
                        <h6><i class="fas fa-book me-2"></i>Por Disciplina</h6>
                        <ul class="list-unstyled small">
                            ${htmlDisciplinas}
                        </ul>
                    </div>
                </div>
                <div class="row mt-2">
                    <div class="col-12">
                        <h6><i class="fas fa-calendar-week me-2"></i>Distribuição Semanal</h6>
                        <ul class="list-unstyled">
                            ${htmlDias}
                        </ul>
                    </div>
                </div>
            `;
        }

        conteudo.innerHTML = `
            <div class="alert alert-success">
                <h5><i class="fas fa-trophy me-2"></i>Geração Concluída!</h5>
                <p class="mb-0">A grade de horários do turno ${Utils.formatTurno(turno)} foi gerada com sucesso!</p>
            </div>
            
            ${htmlEstatisticas}
                    </ul>
                </div>
                <div class="col-md-6">
                    <h6>Próximos Passos:</h6>
                    <ul class="list-unstyled">
                        <li><i class="fas fa-eye me-2"></i>Visualizar a grade gerada</li>
                        <li><i class="fas fa-download me-2"></i>Exportar relatórios em PDF</li>
                        <li><i class="fas fa-edit me-2"></i>Fazer ajustes se necessário</li>
                    </ul>
                </div>
            </div>
        `;
        
        const modal = new bootstrap.Modal(document.getElementById('modal-resultado'));
        modal.show();
    }

    mostrarResultadoErro(turno, erro) {
        const titulo = document.getElementById('resultado-titulo');
        const conteudo = document.getElementById('resultado-conteudo');
        
        titulo.innerHTML = `<i class="fas fa-exclamation-triangle text-danger me-2"></i>Erro na Geração da Grade`;
        
        // Processar erro detalhado se estiver no formato específico
        let htmlErroDetalhado = '';
        
        if (erro.includes('DISCIPLINAS COM CONFLITOS:')) {
            const partes = erro.split('\n');
            let disciplinasProblema = [];
            let sugestoes = [];
            let estatisticas = '';
            
            let secaoAtual = '';
            
            partes.forEach(linha => {
                linha = linha.trim();
                if (linha.includes('DISCIPLINAS COM CONFLITOS:')) {
                    secaoAtual = 'disciplinas';
                } else if (linha.includes('SUGESTÕES PARA RESOLVER:')) {
                    secaoAtual = 'sugestoes';
                } else if (linha.includes('ESTATÍSTICAS:')) {
                    secaoAtual = 'estatisticas';
                } else if (linha.startsWith('🔴')) {
                    disciplinasProblema.push(linha.replace('🔴 ', ''));
                } else if (linha.startsWith('➤')) {
                    sugestoes.push(linha.replace('➤ ', ''));
                } else if (linha.startsWith('•') && secaoAtual === 'estatisticas') {
                    estatisticas += `<li>${linha.replace('• ', '')}</li>`;
                }
            });
            
            htmlErroDetalhado = `
                <div class="row">
                    <div class="col-md-6">
                        <h6><i class="fas fa-exclamation-circle text-danger me-2"></i>Disciplinas com Problemas:</h6>
                        <div class="list-group mb-3">
                            ${disciplinasProblema.map(disc => 
                                `<div class="list-group-item list-group-item-danger">
                                    <i class="fas fa-times-circle me-2"></i>${disc}
                                </div>`
                            ).join('')}
                        </div>
                    </div>
                    <div class="col-md-6">
                        <h6><i class="fas fa-lightbulb text-warning me-2"></i>Sugestões de Solução:</h6>
                        <div class="list-group mb-3">
                            ${sugestoes.map(sug => 
                                `<div class="list-group-item list-group-item-warning">
                                    <i class="fas fa-arrow-right me-2"></i>${sug}
                                </div>`
                            ).join('')}
                        </div>
                    </div>
                </div>
                
                ${estatisticas ? `
                    <div class="alert alert-info">
                        <h6><i class="fas fa-chart-bar me-2"></i>Estatísticas do Problema:</h6>
                        <ul class="mb-0">${estatisticas}</ul>
                    </div>
                ` : ''}
            `;
        }
        
        conteudo.innerHTML = `
            <div class="alert alert-danger">
                <h5><i class="fas fa-times-circle me-2"></i>Falha na Geração</h5>
                <p>Não foi possível gerar a grade do turno ${Utils.formatTurno(turno)}.</p>
                ${htmlErroDetalhado ? '' : `<p><strong>Erro:</strong> ${erro}</p>`}
            </div>
            
            ${htmlErroDetalhado || `
                <div class="alert alert-info">
                    <h6><i class="fas fa-lightbulb me-2"></i>Possíveis Soluções:</h6>
                    <ul class="mb-0">
                        <li>Verifique se há associações suficientes para o turno</li>
                        <li>Reduza as restrições de horários dos professores</li>
                        <li>Ajuste a quantidade de aulas semanais</li>
                        <li>Verifique se há conflitos nas configurações</li>
                    </ul>
                </div>
            `}
            
            ${htmlErroDetalhado}
            
            <div class="alert alert-primary">
                <h6><i class="fas fa-tools me-2"></i>Próximos Passos:</h6>
                <div class="d-grid gap-2 d-md-flex">
                    <button class="btn btn-outline-primary btn-sm" onclick="window.location.href='/restricoes'">
                        <i class="fas fa-ban me-1"></i>Ajustar Restrições
                    </button>
                    <button class="btn btn-outline-primary btn-sm" onclick="window.location.href='/cadastro'">
                        <i class="fas fa-edit me-1"></i>Editar Associações
                    </button>
                    <button class="btn btn-outline-success btn-sm" onclick="gerarGradeTurnosManager.gerarGrade('${turno}')">
                        <i class="fas fa-redo me-1"></i>Tentar Novamente
                    </button>
                </div>
            </div>
        `;
        
        // Esconder botão de visualizar
        document.getElementById('btn-visualizar-grade').style.display = 'none';
        
        const modal = new bootstrap.Modal(document.getElementById('modal-resultado'));
        modal.show();
        
        // Mostrar botão novamente quando modal fechar
        document.getElementById('modal-resultado').addEventListener('hidden.bs.modal', () => {
            document.getElementById('btn-visualizar-grade').style.display = 'inline-block';
        }, { once: true });
    }

    delay(ms) {
        return new Promise(resolve => setTimeout(resolve, ms));
    }
}

// Inicializar quando o DOM estiver pronto
document.addEventListener('DOMContentLoaded', function() {
    window.gerarGradeTurnosManager = new GerarGradeTurnosManager();
});