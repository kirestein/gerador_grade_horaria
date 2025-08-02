// Gerenciador da página de visualização de grade com turnos
class VisualizarGradeTurnosManager {
    constructor() {
        this.gradeAtual = null;
        this.turnoAtual = null;
        this.tipoAtual = null;
        this.itemAtual = null;
        
        this.initializeEventListeners();
        this.loadData();
    }

    initializeEventListeners() {
        // Mudanças nos selects
        document.getElementById('select-turno').addEventListener('change', () => {
            this.onTurnoChange();
        });

        document.getElementById('select-tipo').addEventListener('change', () => {
            this.onTipoChange();
        });

        // Botão visualizar
        document.getElementById('btn-visualizar').addEventListener('click', () => {
            this.visualizarGrade();
        });

        // Botão exportar PDF individual
        document.getElementById('btn-exportar-pdf').addEventListener('click', () => {
            this.exportarPDF();
        });

        // Botão imprimir
        document.getElementById('btn-imprimir').addEventListener('click', () => {
            this.imprimirGrade();
        });

        // Botões de exportação em lote
        document.getElementById('btn-exportar-professores-manha').addEventListener('click', () => {
            this.exportarLote('professor', 'manha');
        });

        document.getElementById('btn-exportar-professores-tarde').addEventListener('click', () => {
            this.exportarLote('professor', 'tarde');
        });

        document.getElementById('btn-exportar-turmas-manha').addEventListener('click', () => {
            this.exportarLote('turma', 'manha');
        });

        document.getElementById('btn-exportar-turmas-tarde').addEventListener('click', () => {
            this.exportarLote('turma', 'tarde');
        });

        // Botões de exportação consolidada
        document.getElementById('btn-exportar-consolidado-professores-manha').addEventListener('click', () => {
            this.exportarConsolidado('professor', 'manha');
        });

        document.getElementById('btn-exportar-consolidado-professores-tarde').addEventListener('click', () => {
            this.exportarConsolidado('professor', 'tarde');
        });

        document.getElementById('btn-exportar-consolidado-turmas-manha').addEventListener('click', () => {
            this.exportarConsolidado('turma', 'manha');
        });

        document.getElementById('btn-exportar-consolidado-turmas-tarde').addEventListener('click', () => {
            this.exportarConsolidado('turma', 'tarde');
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
        this.atualizarEstatisticas();
    }

    onTurnoChange() {
        const turno = document.getElementById('select-turno').value;
        const selectItem = document.getElementById('select-item');
        
        selectItem.innerHTML = '<option value="">Primeiro selecione o tipo...</option>';
        
        if (turno) {
            this.onTipoChange();
        }
    }

    onTipoChange() {
        const turno = document.getElementById('select-turno').value;
        const tipo = document.getElementById('select-tipo').value;
        const selectItem = document.getElementById('select-item');
        
        selectItem.innerHTML = '<option value="">Selecione...</option>';
        
        if (!turno || !tipo) return;

        if (tipo === 'professor') {
            DataManager.data.professores.forEach(professor => {
                const option = document.createElement('option');
                option.value = professor.id;
                option.textContent = professor.nome;
                selectItem.appendChild(option);
            });
        } else if (tipo === 'turma') {
            const turmasDoTurno = DataManager.getTurmasPorTurno(turno);
            turmasDoTurno.forEach(turma => {
                const option = document.createElement('option');
                option.value = turma.id;
                option.textContent = `${turma.nome} (${Utils.formatTipoEnsino(turma.tipo_ensino)})`;
                selectItem.appendChild(option);
            });
        }
    }

    async visualizarGrade() {
        const turno = document.getElementById('select-turno').value;
        const tipo = document.getElementById('select-tipo').value;
        const itemId = document.getElementById('select-item').value;

        if (!turno || !tipo || !itemId) {
            Utils.showNotification('Por favor, preencha todos os campos', 'warning');
            return;
        }

        try {
            // Carregar grade do turno
            const grade = await Utils.request(`/api/grade/${turno}`);
            
            if (!grade || Object.keys(grade).length === 0) {
                Utils.showNotification(`Nenhuma grade encontrada para o turno ${Utils.formatTurno(turno)}. Gere a grade primeiro.`, 'warning');
                return;
            }

            this.gradeAtual = grade;
            this.turnoAtual = turno;
            this.tipoAtual = tipo;
            this.itemAtual = parseInt(itemId);

            // Gerar visualização
            if (tipo === 'professor') {
                this.visualizarGradeProfessor();
            } else {
                this.visualizarGradeTurma();
            }

            // Mostrar área da grade
            document.getElementById('area-grade').style.display = 'block';

        } catch (error) {
            Utils.showNotification('Erro ao carregar grade', 'danger');
            console.error('Erro:', error);
        }
    }

    visualizarGradeProfessor() {
        const professor = DataManager.getProfessor(this.itemAtual);
        if (!professor) {
            Utils.showNotification('Professor não encontrado', 'danger');
            return;
        }

        // Atualizar título
        document.getElementById('titulo-grade').innerHTML = `
            <i class="fas fa-chalkboard-teacher me-2"></i>
            Grade de ${professor.nome} - ${Utils.formatTurno(this.turnoAtual)}
        `;

        // Gerar tabela
        this.gerarTabelaGrade((dia, horario) => {
            // Procurar aula do professor neste horário
            for (const turmaId in this.gradeAtual) {
                const aula = this.gradeAtual[turmaId][dia][horario];
                if (aula && aula.professor.id === professor.id) {
                    return {
                        disciplina: aula.disciplina.nome,
                        info: aula.turma.nome,
                        tipo: aula.tipo
                    };
                }
            }
            return null;
        });

        // Informações adicionais
        this.mostrarInfoProfessor(professor);
    }

    visualizarGradeTurma() {
        const turma = DataManager.getTurma(this.itemAtual);
        if (!turma) {
            Utils.showNotification('Turma não encontrada', 'danger');
            return;
        }

        // Atualizar título
        document.getElementById('titulo-grade').innerHTML = `
            <i class="fas fa-users me-2"></i>
            Grade da ${turma.nome} - ${Utils.formatTurno(this.turnoAtual)}
        `;

        // Gerar tabela
        this.gerarTabelaGrade((dia, horario) => {
            const aula = this.gradeAtual[turma.id] && this.gradeAtual[turma.id][dia] && this.gradeAtual[turma.id][dia][horario];
            if (aula) {
                return {
                    disciplina: aula.disciplina.nome,
                    info: aula.professor.nome,
                    tipo: aula.tipo
                };
            }
            return null;
        });

        // Informações adicionais
        this.mostrarInfoTurma(turma);
    }

    gerarTabelaGrade(getAulaCallback) {
        const tbody = document.getElementById('corpo-tabela-grade');
        const horarios = DataManager.data.turnos[this.turnoAtual].horarios;
        const intervaloInicio = DataManager.data.turnos[this.turnoAtual].intervalo.inicio;
        
        tbody.innerHTML = '';

        horarios.forEach((horario, h) => {
            const row = document.createElement('tr');
            
            // Coluna do horário
            const cellHorario = document.createElement('td');
            cellHorario.className = 'horario-label fw-bold';
            cellHorario.textContent = horario;
            row.appendChild(cellHorario);

            // Colunas dos dias
            for (let dia = 0; dia < 5; dia++) {
                const cell = document.createElement('td');
                
                // Verificar se é intervalo
                if (h === intervaloInicio) {
                    cell.className = 'intervalo-cell';
                    cell.innerHTML = '<strong>INTERVALO</strong>';
                } else {
                    const aula = getAulaCallback(dia, h);
                    
                    if (aula) {
                        cell.className = 'aula-cell';
                        cell.innerHTML = `
                            <div class="aula-info">
                                <strong>${aula.disciplina}</strong><br>
                                <small>${aula.info}</small>
                                ${aula.tipo !== 'simples' ? `<br><span class="badge bg-info">${aula.tipo}</span>` : ''}
                            </div>
                        `;
                    } else {
                        cell.className = 'vazio-cell';
                        cell.innerHTML = '<span class="text-muted">-</span>';
                    }
                }
                
                row.appendChild(cell);
            }

            tbody.appendChild(row);
        });
    }

    mostrarInfoProfessor(professor) {
        const infoDiv = document.getElementById('info-adicional');
        
        // Contar aulas do professor
        let totalAulas = 0;
        const disciplinas = new Set();
        const turmas = new Set();

        for (const turmaId in this.gradeAtual) {
            for (const dia in this.gradeAtual[turmaId]) {
                this.gradeAtual[turmaId][dia].forEach(aula => {
                    if (aula && aula.professor.id === professor.id) {
                        totalAulas++;
                        disciplinas.add(aula.disciplina.nome);
                        turmas.add(aula.turma.nome);
                    }
                });
            }
        }

        infoDiv.innerHTML = `
            <div class="row">
                <div class="col-md-6">
                    <h6>Resumo do Professor:</h6>
                    <ul class="list-unstyled">
                        <li><i class="fas fa-clock me-2"></i>Total de aulas: ${totalAulas}</li>
                        <li><i class="fas fa-book me-2"></i>Disciplinas: ${disciplinas.size}</li>
                        <li><i class="fas fa-users me-2"></i>Turmas: ${turmas.size}</li>
                    </ul>
                </div>
                <div class="col-md-6">
                    <h6>Disciplinas Lecionadas:</h6>
                    <div class="d-flex flex-wrap gap-1">
                        ${Array.from(disciplinas).map(d => `<span class="badge bg-primary">${d}</span>`).join('')}
                    </div>
                </div>
            </div>
        `;
    }

    mostrarInfoTurma(turma) {
        const infoDiv = document.getElementById('info-adicional');
        
        // Contar aulas da turma
        let totalAulas = 0;
        const disciplinas = new Set();
        const professores = new Set();

        if (this.gradeAtual[turma.id]) {
            for (const dia in this.gradeAtual[turma.id]) {
                this.gradeAtual[turma.id][dia].forEach(aula => {
                    if (aula) {
                        totalAulas++;
                        disciplinas.add(aula.disciplina.nome);
                        professores.add(aula.professor.nome);
                    }
                });
            }
        }

        infoDiv.innerHTML = `
            <div class="row">
                <div class="col-md-6">
                    <h6>Resumo da Turma:</h6>
                    <ul class="list-unstyled">
                        <li><i class="fas fa-clock me-2"></i>Total de aulas: ${totalAulas}</li>
                        <li><i class="fas fa-book me-2"></i>Disciplinas: ${disciplinas.size}</li>
                        <li><i class="fas fa-chalkboard-teacher me-2"></i>Professores: ${professores.size}</li>
                        <li><i class="fas fa-graduation-cap me-2"></i>Tipo: ${Utils.formatTipoEnsino(turma.tipo_ensino)}</li>
                    </ul>
                </div>
                <div class="col-md-6">
                    <h6>Disciplinas:</h6>
                    <div class="d-flex flex-wrap gap-1">
                        ${Array.from(disciplinas).map(d => `<span class="badge bg-success">${d}</span>`).join('')}
                    </div>
                </div>
            </div>
        `;
    }

    async exportarPDF() {
        if (!this.gradeAtual || !this.turnoAtual || !this.tipoAtual || !this.itemAtual) {
            Utils.showNotification('Visualize uma grade primeiro', 'warning');
            return;
        }

        try {
            let url;
            if (this.tipoAtual === 'professor') {
                url = `/api/export-professor/${this.itemAtual}/${this.turnoAtual}`;
            } else {
                url = `/api/export-turma/${this.itemAtual}`;
            }

            // Fazer download usando fetch para melhor controle
            const response = await fetch(url);
            
            if (!response.ok) {
                throw new Error(`Erro HTTP: ${response.status}`);
            }

            const blob = await response.blob();
            
            // Criar URL temporária para o blob
            const blobUrl = window.URL.createObjectURL(blob);
            
            // Criar link temporário para download
            const link = document.createElement('a');
            link.href = blobUrl;
            
            // Definir nome do arquivo
            const contentDisposition = response.headers.get('Content-Disposition');
            let filename = 'grade.pdf';
            if (contentDisposition) {
                const matches = contentDisposition.match(/filename="(.+)"/);
                if (matches) {
                    filename = matches[1];
                }
            }
            
            link.download = filename;
            link.style.display = 'none';
            
            // Adicionar ao DOM, clicar e remover
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
            
            // Limpar URL temporária
            setTimeout(() => {
                window.URL.revokeObjectURL(blobUrl);
            }, 1000);

            Utils.showNotification('PDF exportado com sucesso!', 'success');
            
        } catch (error) {
            console.error('Erro na exportação PDF:', error);
            Utils.showNotification('Erro ao exportar PDF', 'danger');
        }
    }

    imprimirGrade() {
        if (!this.gradeAtual) {
            Utils.showNotification('Visualize uma grade primeiro', 'warning');
            return;
        }

        window.print();
    }

    async exportarLote(tipo, turno) {
        this.mostrarModalExportacao();
        
        try {
            let items = [];
            
            if (tipo === 'professor') {
                items = DataManager.data.professores;
            } else {
                items = DataManager.getTurmasPorTurno(turno);
            }

            if (items.length === 0) {
                this.fecharModalExportacao();
                Utils.showNotification(`Nenhum ${tipo} encontrado para o turno ${Utils.formatTurno(turno)}`, 'warning');
                return;
            }

            let sucessos = 0;
            let falhas = 0;

            for (let i = 0; i < items.length; i++) {
                const item = items[i];
                const progresso = ((i + 1) / items.length) * 100;
                
                this.atualizarProgressoExportacao(progresso, `Exportando ${tipo} ${i + 1}/${items.length}: ${item.nome}`);
                
                try {
                    let url;
                    if (tipo === 'professor') {
                        url = `/api/export-professor/${item.id}/${turno}`;
                    } else {
                        url = `/api/export-turma/${item.id}`;
                    }

                    // Fazer download usando fetch
                    const response = await fetch(url);
                    
                    if (!response.ok) {
                        throw new Error(`Erro HTTP: ${response.status}`);
                    }

                    const blob = await response.blob();
                    const blobUrl = window.URL.createObjectURL(blob);
                    
                    // Criar link temporário para download
                    const link = document.createElement('a');
                    link.href = blobUrl;
                    
                    // Nome do arquivo baseado no item
                    const filename = `grade_${item.nome.replace(/\s+/g, '_')}_${turno}.pdf`;
                    link.download = filename;
                    link.style.display = 'none';
                    
                    document.body.appendChild(link);
                    link.click();
                    document.body.removeChild(link);
                    
                    // Limpar URL temporária
                    setTimeout(() => {
                        window.URL.revokeObjectURL(blobUrl);
                    }, 1000);
                    
                    sucessos++;
                    
                } catch (error) {
                    console.error(`Erro ao exportar ${item.nome}:`, error);
                    falhas++;
                }

                // Delay entre downloads para evitar sobrecarga
                await this.delay(800);
            }

            this.fecharModalExportacao();
            
            if (falhas === 0) {
                Utils.showNotification(`${sucessos} PDFs exportados com sucesso!`, 'success');
            } else {
                Utils.showNotification(`${sucessos} PDFs exportados, ${falhas} falharam`, 'warning');
            }

        } catch (error) {
            this.fecharModalExportacao();
            Utils.showNotification('Erro na exportação em lote', 'danger');
            console.error('Erro:', error);
        }
    }

    imprimirGrade() {
        if (!this.gradeAtual) {
            Utils.showNotification('Visualize uma grade primeiro', 'warning');
            return;
        }

        window.print();
    }

    async exportarConsolidado(tipo, turno) {
        try {
            let url;
            if (tipo === 'professor') {
                url = `/api/export-todos-professores/${turno}`;
            } else {
                url = `/api/export-todas-turmas/${turno}`;
            }

            // Fazer download usando fetch
            const response = await fetch(url);
            
            if (!response.ok) {
                throw new Error(`Erro HTTP: ${response.status}`);
            }

            const blob = await response.blob();
            const blobUrl = window.URL.createObjectURL(blob);
            
            // Criar link temporário para download
            const link = document.createElement('a');
            link.href = blobUrl;
            
            // Nome do arquivo baseado no tipo e turno
            const filename = `grades_consolidadas_${tipo}s_${turno}.pdf`;
            link.download = filename;
            link.style.display = 'none';
            
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
            
            // Limpar URL temporária
            setTimeout(() => {
                window.URL.revokeObjectURL(blobUrl);
            }, 1000);

            Utils.showNotification(`PDF consolidado de ${tipo}s exportado com sucesso!`, 'success');
            
        } catch (error) {
            console.error('Erro na exportação consolidada:', error);
            Utils.showNotification('Erro ao exportar PDF consolidado', 'danger');
        }
    }

    mostrarModalExportacao() {
        document.getElementById('exportacao-texto').textContent = 'Preparando exportação...';
        document.getElementById('barra-exportacao').style.width = '0%';
        
        const modal = new bootstrap.Modal(document.getElementById('modal-exportacao'));
        modal.show();
    }

    atualizarProgressoExportacao(percentual, texto) {
        document.getElementById('exportacao-texto').textContent = texto;
        document.getElementById('barra-exportacao').style.width = `${percentual}%`;
    }

    fecharModalExportacao() {
        const modal = bootstrap.Modal.getInstance(document.getElementById('modal-exportacao'));
        if (modal) {
            modal.hide();
        }
    }

    async atualizarEstatisticas() {
        try {
            // Verificar grade da manhã
            const gradeManha = await Utils.request('/api/grade/manha');
            this.atualizarEstatisticaTurno('manha', gradeManha);
        } catch (error) {
            this.atualizarEstatisticaTurno('manha', null);
        }

        try {
            // Verificar grade da tarde
            const gradeTarde = await Utils.request('/api/grade/tarde');
            this.atualizarEstatisticaTurno('tarde', gradeTarde);
        } catch (error) {
            this.atualizarEstatisticaTurno('tarde', null);
        }
    }

    atualizarEstatisticaTurno(turno, grade) {
        const statusElement = document.getElementById(`status-${turno}`);
        const turmasElement = document.getElementById(`turmas-${turno}`);
        const aulasElement = document.getElementById(`aulas-${turno}`);

        if (grade && Object.keys(grade).length > 0) {
            statusElement.className = 'badge bg-success';
            statusElement.textContent = 'Gerada';

            const numTurmas = Object.keys(grade).length;
            let numAulas = 0;

            Object.values(grade).forEach(turmaGrade => {
                Object.values(turmaGrade).forEach(dia => {
                    dia.forEach(aula => {
                        if (aula) numAulas++;
                    });
                });
            });

            turmasElement.textContent = numTurmas;
            aulasElement.textContent = numAulas;
        } else {
            statusElement.className = 'badge bg-secondary';
            statusElement.textContent = 'Não Gerada';
            turmasElement.textContent = '0';
            aulasElement.textContent = '0';
        }
    }

    delay(ms) {
        return new Promise(resolve => setTimeout(resolve, ms));
    }
}

// Inicializar quando o DOM estiver pronto
document.addEventListener('DOMContentLoaded', function() {
    window.visualizarGradeTurnosManager = new VisualizarGradeTurnosManager();
});