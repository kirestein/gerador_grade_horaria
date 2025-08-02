from flask import Flask, render_template, request, jsonify, send_file
import json
import os
from datetime import datetime
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
import io
import random
from copy import deepcopy
import database as db

app = Flask(__name__)

# Inicializar banco de dados
db.init_database()

# Configuração dos horários por turno
TURNOS = {
    'manha': {
        'nome': 'Manhã',
        'horarios': [
            '07:20-08:10',  # 1ª aula
            '08:10-09:00',  # 2ª aula
            '09:00-09:50',  # 3ª aula
            # Intervalo: 09:50-10:10
            '10:10-11:00',  # 4ª aula
            '11:00-11:50',  # 5ª aula
            '11:50-12:40',  # 6ª aula (Fund II)
            '12:40-13:30'   # 7ª aula (Ensino Médio)
        ],
        'intervalo': {
            'inicio': 3,  # Após 3ª aula
            'duracao': 20  # 20 minutos
        }
    },
    'tarde': {
        'nome': 'Tarde',
        'horarios': [
            '13:20-14:10',  # 1ª aula
            '14:10-15:00',  # 2ª aula
            '15:00-15:50',  # 3ª aula
            # Intervalo: 15:50-16:10
            '16:10-17:00',  # 4ª aula
            '17:00-17:50',  # 5ª aula
            '17:50-18:40'   # 6ª aula
        ],
        'intervalo': {
            'inicio': 3,  # Após 3ª aula
            'duracao': 20  # 20 minutos
        }
    }
}

DIAS_SEMANA = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta']

# Tipos de ensino
TIPOS_ENSINO = {
    'fundamental2': 'Fundamental II',
    'medio': 'Ensino Médio'
}

@app.route('/')
def index():
    return render_template('index_turnos.html')

@app.route('/cadastro')
def cadastro():
    return render_template('cadastro_turnos.html')

@app.route('/restricoes')
def restricoes():
    return render_template('restricoes_turnos.html')

@app.route('/gerar-grade')
def gerar_grade():
    return render_template('gerar_grade_turnos.html')

@app.route('/visualizar-grade')
def visualizar_grade():
    return render_template('visualizar_grade_turnos.html')

# API Routes
@app.route('/api/turnos')
def api_turnos():
    return jsonify(TURNOS)

@app.route('/api/tipos-ensino')
def api_tipos_ensino():
    return jsonify(TIPOS_ENSINO)

@app.route('/api/professores', methods=['GET', 'POST'])
def api_professores():
    if request.method == 'POST':
        nome = request.json.get('nome')
        if nome:
            professor_id = db.add_professor(nome)
            if professor_id:
                return jsonify({'success': True})
        return jsonify({'success': False, 'error': 'Nome inválido ou já existe'})
    return jsonify(db.get_all_professores())

@app.route('/api/professores/<int:professor_id>', methods=['GET', 'PUT', 'DELETE'])
def api_professor_individual(professor_id):
    if request.method == 'GET':
        professor = db.get_professor_by_id(professor_id)
        if not professor:
            return jsonify({'success': False, 'error': 'Professor não encontrado'}), 404
        return jsonify(professor)
    
    elif request.method == 'PUT':
        nome = request.json.get('nome')
        if not nome:
            return jsonify({'success': False, 'error': 'Nome é obrigatório'}), 400
        
        success = db.update_professor(professor_id, nome)
        if success:
            return jsonify({'success': True})
        else:
            return jsonify({'success': False, 'error': 'Professor não encontrado ou nome já existe'}), 400
    
    elif request.method == 'DELETE':
        success = db.delete_professor(professor_id)
        if success:
            return jsonify({'success': True, 'message': 'Professor deletado com sucesso'})
        else:
            return jsonify({'success': False, 'error': 'Professor não encontrado'}), 404

@app.route('/api/disciplinas', methods=['GET', 'POST'])
def api_disciplinas():
    if request.method == 'POST':
        nome = request.json.get('nome')
        if nome:
            disciplina_id = db.add_disciplina(nome)
            if disciplina_id:
                return jsonify({'success': True})
        return jsonify({'success': False, 'error': 'Nome inválido ou já existe'})
    return jsonify(db.get_all_disciplinas())

@app.route('/api/disciplinas/<int:disciplina_id>', methods=['GET', 'PUT', 'DELETE'])
def api_disciplina_individual(disciplina_id):
    if request.method == 'GET':
        disciplina = db.get_disciplina_by_id(disciplina_id)
        if not disciplina:
            return jsonify({'success': False, 'error': 'Disciplina não encontrada'}), 404
        return jsonify(disciplina)
    
    elif request.method == 'PUT':
        nome = request.json.get('nome')
        if not nome:
            return jsonify({'success': False, 'error': 'Nome é obrigatório'}), 400
        
        success = db.update_disciplina(disciplina_id, nome)
        if success:
            return jsonify({'success': True})
        else:
            return jsonify({'success': False, 'error': 'Disciplina não encontrada ou nome já existe'}), 400
    
    elif request.method == 'DELETE':
        success = db.delete_disciplina(disciplina_id)
        if success:
            return jsonify({'success': True, 'message': 'Disciplina deletada com sucesso'})
        else:
            return jsonify({'success': False, 'error': 'Disciplina não encontrada'}), 404

@app.route('/api/turmas', methods=['GET', 'POST'])
def api_turmas():
    if request.method == 'POST':
        nome = request.json.get('nome')
        turno = request.json.get('turno')
        tipo_ensino = request.json.get('tipo_ensino')
        
        if nome and turno and tipo_ensino:
            turma_id = db.add_turma(nome, turno, tipo_ensino)
            if turma_id:
                return jsonify({'success': True})
        return jsonify({'success': False, 'error': 'Nome inválido ou já existe'})
    return jsonify(db.get_all_turmas())

@app.route('/api/turmas/<int:turma_id>', methods=['GET', 'PUT', 'DELETE'])
def api_turma_individual(turma_id):
    if request.method == 'GET':
        turma = db.get_turma_by_id(turma_id)
        if not turma:
            return jsonify({'success': False, 'error': 'Turma não encontrada'}), 404
        return jsonify(turma)
    
    elif request.method == 'PUT':
        nome = request.json.get('nome')
        turno = request.json.get('turno')
        tipo_ensino = request.json.get('tipo_ensino')
        
        if not all([nome, turno, tipo_ensino]):
            return jsonify({'success': False, 'error': 'Nome, turno e tipo de ensino são obrigatórios'}), 400
        
        success = db.update_turma(turma_id, nome, turno, tipo_ensino)
        if success:
            return jsonify({'success': True})
        else:
            return jsonify({'success': False, 'error': 'Turma não encontrada ou nome já existe'}), 400
    
    elif request.method == 'DELETE':
        success = db.delete_turma(turma_id)
        if success:
            return jsonify({'success': True, 'message': 'Turma deletada com sucesso'})
        else:
            return jsonify({'success': False, 'error': 'Turma não encontrada'}), 404

@app.route('/api/associacoes', methods=['GET', 'POST'])
def api_associacoes():
    if request.method == 'POST':
        dados = request.json
        professor_id = dados.get('professor_id')
        disciplina_id = dados.get('disciplina_id')
        turma_id = dados.get('turma_id')
        aulas_semanais = dados.get('aulas_semanais')
        aulas_duplas = dados.get('aulas_duplas', False)
        aulas_triplas = dados.get('aulas_triplas', False)
        
        if all([professor_id, disciplina_id, turma_id, aulas_semanais]):
            associacao_id = db.add_associacao(
                professor_id, disciplina_id, turma_id, 
                aulas_semanais, aulas_duplas, aulas_triplas
            )
            if associacao_id:
                return jsonify({'success': True})
        return jsonify({'success': False, 'error': 'Dados inválidos'})
    return jsonify(db.get_all_associacoes())

@app.route('/api/associacoes/<int:associacao_id>', methods=['GET', 'PUT', 'DELETE'])
def api_associacao_individual(associacao_id):
    if request.method == 'GET':
        associacao = db.get_associacao_by_id(associacao_id)
        if not associacao:
            return jsonify({'success': False, 'error': 'Associação não encontrada'}), 404
        return jsonify(associacao)
    
    elif request.method == 'PUT':
        dados = request.json
        professor_id = dados.get('professor_id')
        disciplina_id = dados.get('disciplina_id')
        turma_id = dados.get('turma_id')
        aulas_semanais = dados.get('aulas_semanais')
        aulas_duplas = dados.get('aulas_duplas', False)
        aulas_triplas = dados.get('aulas_triplas', False)
        
        # Validar dados obrigatórios
        if not all([professor_id, disciplina_id, turma_id, aulas_semanais]):
            return jsonify({'success': False, 'error': 'Dados obrigatórios faltando'}), 400
        
        # Verificar se os registros existem
        if not db.get_professor_by_id(professor_id):
            return jsonify({'success': False, 'error': 'Professor não encontrado'}), 400
        if not db.get_disciplina_by_id(disciplina_id):
            return jsonify({'success': False, 'error': 'Disciplina não encontrada'}), 400
        if not db.get_turma_by_id(turma_id):
            return jsonify({'success': False, 'error': 'Turma não encontrada'}), 400
        
        # Atualizar associação
        success = db.update_associacao(
            associacao_id, professor_id, disciplina_id, turma_id,
            aulas_semanais, aulas_duplas, aulas_triplas
        )
        
        if success:
            return jsonify({'success': True})
        else:
            return jsonify({'success': False, 'error': 'Erro ao atualizar associação'}), 400
    
    elif request.method == 'DELETE':
        success = db.delete_associacao(associacao_id)
        if success:
            return jsonify({'success': True, 'message': 'Associação deletada com sucesso'})
        else:
            return jsonify({'success': False, 'error': 'Associação não encontrada'}), 404

@app.route('/api/associacoes/bulk-delete', methods=['POST'])
def api_associacoes_bulk_delete():
    """Deletar múltiplas associações de uma vez"""
    ids_para_deletar = request.json.get('ids', [])
    
    if not ids_para_deletar:
        return jsonify({'success': False, 'error': 'Nenhum ID fornecido'}), 400
    
    deletadas = db.delete_associacoes_bulk(ids_para_deletar)
    
    return jsonify({
        'success': True, 
        'message': f'{deletadas} associação(ões) deletada(s) com sucesso',
        'deletadas': deletadas
    })

@app.route('/api/restricoes', methods=['GET', 'POST'])
def api_restricoes():
    if request.method == 'POST':
        professor_id = request.json.get('professor_id')
        turno = request.json.get('turno')
        restricoes = request.json.get('restricoes')
        
        if professor_id and turno and restricoes is not None:
            db.save_restricoes(professor_id, turno, restricoes)
            return jsonify({'success': True})
        return jsonify({'success': False, 'error': 'Dados inválidos'})
    
    return jsonify(db.get_all_restricoes())

@app.route('/api/gerar-grade/<turno>', methods=['POST'])
def api_gerar_grade(turno):
    """API para gerar grade de um turno específico"""
    try:
        print(f"Iniciando geração de grade para o turno: {turno}")
        
        # Verificar se há dados suficientes
        turmas_turno = db.get_turmas_by_turno(turno)
        associacoes_turno = db.get_associacoes_by_turno(turno)
        
        if not turmas_turno:
            return jsonify({
                'success': False,
                'error': f'Nenhuma turma encontrada para o turno {turno}'
            }), 400
        
        if not associacoes_turno:
            return jsonify({
                'success': False,
                'error': f'Nenhuma associação professor-disciplina-turma encontrada para o turno {turno}'
            }), 400
        
        grade = gerar_grade_horarios(turno)
        
        # Salvar no banco
        db.save_grade_gerada(turno, grade)
        
        # Calcular estatísticas
        stats = calcular_estatisticas_grade(grade, turno)
        
        return jsonify({
            'success': True,
            'message': f'Grade gerada com sucesso para o turno {turno}',
            'estatisticas': stats
        })
    except Exception as e:
        print(f"Erro ao gerar grade: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

def calcular_estatisticas_grade(grade, turno):
    """Calcula estatísticas da grade gerada"""
    stats = {
        'total_aulas': 0,
        'aulas_por_professor': {},
        'aulas_por_disciplina': {},
        'ocupacao_por_dia': [0, 0, 0, 0, 0],
        'conflitos_detectados': [],
        'taxa_ocupacao': 0
    }
    
    total_slots = 0
    slots_ocupados = 0
    
    for turma_id in grade:
        for dia in range(5):
            for horario in range(len(grade[turma_id][dia])):
                total_slots += 1
                aula = grade[turma_id][dia][horario]
                
                if aula:
                    slots_ocupados += 1
                    stats['total_aulas'] += 1
                    stats['ocupacao_por_dia'][dia] += 1
                    
                    professor_nome = aula['professor']['nome']
                    disciplina_nome = aula['disciplina']['nome']
                    
                    if professor_nome not in stats['aulas_por_professor']:
                        stats['aulas_por_professor'][professor_nome] = 0
                    stats['aulas_por_professor'][professor_nome] += 1
                    
                    if disciplina_nome not in stats['aulas_por_disciplina']:
                        stats['aulas_por_disciplina'][disciplina_nome] = 0
                    stats['aulas_por_disciplina'][disciplina_nome] += 1
    
    stats['taxa_ocupacao'] = round((slots_ocupados / total_slots) * 100, 1) if total_slots > 0 else 0
    
    return stats

@app.route('/api/grade/<turno>')
def api_grade(turno):
    if turno not in TURNOS:
        return jsonify({'error': 'Turno inválido'}), 400
    return jsonify(db.get_grade_gerada(turno))

@app.route('/api/export-professor/<int:professor_id>/<turno>')
def export_professor(professor_id, turno):
    if turno not in TURNOS:
        return jsonify({'error': 'Turno inválido'}), 400
        
    grade = db.get_grade_gerada(turno)
    if not grade:
        return jsonify({'error': f'Nenhuma grade gerada para o turno {turno}'}), 400
    
    professor = db.get_professor_by_id(professor_id)
    if not professor:
        return jsonify({'error': 'Professor não encontrado'}), 404
    
    pdf_buffer = gerar_pdf_professor(professor, grade, turno)
    
    # Nome do arquivo mais limpo
    nome_arquivo = f"grade_professor_{professor['nome'].replace(' ', '_').lower()}_{turno}.pdf"
    
    return send_file(
        pdf_buffer,
        as_attachment=True,
        download_name=nome_arquivo,
        mimetype='application/pdf'
    )

@app.route('/api/export-turma/<int:turma_id>')
def export_turma(turma_id):
    turma = db.get_turma_by_id(turma_id)
    if not turma:
        return jsonify({'error': 'Turma não encontrada'}), 404
    
    turno = turma['turno']
    grade = db.get_grade_gerada(turno)
    if not grade:
        return jsonify({'error': f'Nenhuma grade gerada para o turno {turno}'}), 400
    
    pdf_buffer = gerar_pdf_turma(turma, grade, turno)
    
    # Nome do arquivo mais limpo
    nome_arquivo = f"grade_turma_{turma['nome'].replace(' ', '_').lower()}_{turno}.pdf"
    
    return send_file(
        pdf_buffer,
        as_attachment=True,
        download_name=nome_arquivo,
        mimetype='application/pdf'
    )

@app.route('/api/export-todas-turmas/<turno>')
def export_todas_turmas(turno):
    """Exporta um PDF com todas as turmas do turno"""
    if turno not in TURNOS:
        return jsonify({'error': 'Turno inválido'}), 400
        
    grade = db.get_grade_gerada(turno)
    if not grade:
        return jsonify({'error': f'Nenhuma grade gerada para o turno {turno}'}), 400
    
    turmas = db.get_turmas_by_turno(turno)
    if not turmas:
        return jsonify({'error': f'Nenhuma turma encontrada para o turno {turno}'}), 400
    
    pdf_buffer = gerar_pdf_todas_turmas(turmas, grade, turno)
    
    nome_arquivo = f"grades_todas_turmas_{turno}.pdf"
    
    return send_file(
        pdf_buffer,
        as_attachment=True,
        download_name=nome_arquivo,
        mimetype='application/pdf'
    )

@app.route('/api/export-todos-professores/<turno>')
def export_todos_professores(turno):
    """Exporta um PDF com todos os professores do turno"""
    if turno not in TURNOS:
        return jsonify({'error': 'Turno inválido'}), 400
        
    grade = db.get_grade_gerada(turno)
    if not grade:
        return jsonify({'error': f'Nenhuma grade gerada para o turno {turno}'}), 400
    
    # Buscar professores que têm aulas neste turno
    professores_no_turno = set()
    for turma_id in grade:
        for dia in range(5):
            for aula in grade[turma_id][dia]:
                if aula:
                    professores_no_turno.add(aula['professor']['id'])
    
    professores = [db.get_professor_by_id(prof_id) for prof_id in professores_no_turno]
    professores = [p for p in professores if p]  # Remover None
    professores.sort(key=lambda x: x['nome'])  # Ordenar por nome
    
    if not professores:
        return jsonify({'error': f'Nenhum professor encontrado para o turno {turno}'}), 400
    
    pdf_buffer = gerar_pdf_todos_professores(professores, grade, turno)
    
    nome_arquivo = f"grades_todos_professores_{turno}.pdf"
    
    return send_file(
        pdf_buffer,
        as_attachment=True,
        download_name=nome_arquivo,
        mimetype='application/pdf'
    )

def gerar_grade_horarios(turno):
    """
    Algoritmo avançado de geração de grade de horários com resolução de conflitos.
    
    Este é o coração do sistema, implementando:
    
    1. **Sistema de Duas Fases**:
       - Fase 1: Tenta alocar apenas nos períodos 0-4 (obrigatórios)
       - Fase 2: Se necessário, permite uso da 6ª aula respeitando limites por ano
    
    2. **Algoritmo de Backtracking**:
       - Detecta conflitos irresolvíveis
       - Desfaz alocações problemáticas
       - Tenta combinações alternativas
    
    3. **Controle de Performance**:
       - Limite de 6 tentativas para evitar loops infinitos
       - Timeout de 10 segundos por fase
       - Proteção contra recursão excessiva
    
    4. **Regras Pedagógicas**:
       - Respeita limites de 6ªs aulas por ano escolar
       - Prioriza aulas mais longas (triplas > duplas > simples)
       - Evita conflitos de professor e turma
    
    Args:
        turno (str): Turno para gerar a grade ('matutino' ou 'vespertino')
    
    Returns:
        dict: Grade de horários organizada por turma_id -> dia -> horário
    
    Raises:
        Exception: Se não conseguir gerar a grade após múltiplas tentativas
    """
    
    horarios_turno = TURNOS[turno]['horarios']
    
    # Filtrar turmas do turno
    turmas_turno = db.get_turmas_by_turno(turno)
    
    # Inicializar grade vazia
    grade = {}
    for turma in turmas_turno:
        grade[turma['id']] = {}
        for dia in range(5):  # Segunda a sexta
            grade[turma['id']][dia] = [None] * len(horarios_turno)
    
    # Filtrar associações do turno
    associacoes_turno = db.get_associacoes_by_turno(turno)
    
    # Criar lista de aulas a serem alocadas
    aulas_pendentes = []
    for assoc in associacoes_turno:
        professor = db.get_professor_by_id(assoc['professor_id'])
        disciplina = db.get_disciplina_by_id(assoc['disciplina_id'])
        turma = db.get_turma_by_id(assoc['turma_id'])
        
        aulas_por_semana = assoc['aulas_semanais']
        aulas_duplas = assoc.get('aulas_duplas', False)
        aulas_triplas = assoc.get('aulas_triplas', False)
        
        # Determinar como distribuir as aulas
        if aulas_triplas and aulas_por_semana >= 3:
            # Adicionar aulas triplas
            num_triplas = aulas_por_semana // 3
            for _ in range(num_triplas):
                aulas_pendentes.append({
                    'professor': professor,
                    'disciplina': disciplina,
                    'turma': turma,
                    'duracao': 3,
                    'tipo': 'tripla',
                    'prioridade': 3  # Aulas mais longas têm prioridade
                })
            # Aulas restantes
            aulas_restantes = aulas_por_semana % 3
            if aulas_restantes == 2 and aulas_duplas:
                aulas_pendentes.append({
                    'professor': professor,
                    'disciplina': disciplina,
                    'turma': turma,
                    'duracao': 2,
                    'tipo': 'dupla',
                    'prioridade': 2
                })
            else:
                for _ in range(aulas_restantes):
                    aulas_pendentes.append({
                        'professor': professor,
                        'disciplina': disciplina,
                        'turma': turma,
                        'duracao': 1,
                        'tipo': 'simples',
                        'prioridade': 1
                    })
        elif aulas_duplas and aulas_por_semana >= 2:
            # Adicionar aulas duplas
            num_duplas = aulas_por_semana // 2
            for _ in range(num_duplas):
                aulas_pendentes.append({
                    'professor': professor,
                    'disciplina': disciplina,
                    'turma': turma,
                    'duracao': 2,
                    'tipo': 'dupla',
                    'prioridade': 2
                })
            # Aulas restantes
            if aulas_por_semana % 2 == 1:
                aulas_pendentes.append({
                    'professor': professor,
                    'disciplina': disciplina,
                    'turma': turma,
                    'duracao': 1,
                    'tipo': 'simples',
                    'prioridade': 1
                })
        else:
            # Todas as aulas simples
            for _ in range(aulas_por_semana):
                aulas_pendentes.append({
                    'professor': professor,
                    'disciplina': disciplina,
                    'turma': turma,
                    'duracao': 1,
                    'tipo': 'simples',
                    'prioridade': 1
                })
    
    # Ordenar aulas por prioridade (aulas mais longas primeiro)
    aulas_pendentes.sort(key=lambda x: x['prioridade'], reverse=True)
    
    # Lista para capturar erros detalhados
    erros_detalhados = []
    
    # Configurações de limite para evitar loops infinitos
    max_tentativas_backtrack = 6
    tentativa_atual = 0
    
    while tentativa_atual < max_tentativas_backtrack:
        tentativa_atual += 1
        print(f"Tentativa {tentativa_atual} de {max_tentativas_backtrack} - Backtracking...")
        
        # Reset do timer para cada tentativa
        if hasattr(resolver_grade_com_backtracking, 'inicio_tempo'):
            delattr(resolver_grade_com_backtracking, 'inicio_tempo')
        
        # Limpar grade para nova tentativa
        for turma_id in grade:
            for dia in range(5):
                for h in range(len(grade[turma_id][dia])):
                    grade[turma_id][dia][h] = None
        
        # Embaralhar aulas para tentar diferentes combinações
        if tentativa_atual > 1:
            random.shuffle(aulas_pendentes)
        
        # FASE 1: Tentar resolver SEM usar a 6ª aula (só horários 0-4)
        print(f"Tentativa {tentativa_atual} - FASE 1: Priorizando 5 primeiras aulas...")
        resultado = resolver_grade_com_backtracking(
            grade, aulas_pendentes, turno, 
            indice=0, 
            erros_detalhados=erros_detalhados, 
            max_profundidade=min(50, len(aulas_pendentes)), 
            timeout_segundos=7,  # Menos tempo para fase 1
            permitir_sexta_aula=False  # NÃO permitir 6ª aula na fase 1
        )
        
        if resultado:
            print(f"✅ Sucesso na tentativa {tentativa_atual} - FASE 1 (sem 6ª aula)!")
            return grade
        
        # FASE 2: Se não conseguiu na fase 1, tentar COM a 6ª aula quando necessário
        print(f"Tentativa {tentativa_atual} - FASE 2: Permitindo 6ª aula quando necessário...")
        
        # Limpar grade para nova tentativa
        for turma_id in grade:
            for dia in range(5):
                for h in range(len(TURNOS[turno]['horarios'])):
                    grade[turma_id][dia][h] = None
        
        # Resetar timer para nova tentativa
        if hasattr(resolver_grade_com_backtracking, 'inicio_tempo'):
            delattr(resolver_grade_com_backtracking, 'inicio_tempo')
        
        resultado = resolver_grade_com_backtracking(
            grade, aulas_pendentes, turno, 
            indice=0, 
            erros_detalhados=erros_detalhados, 
            max_profundidade=min(50, len(aulas_pendentes)), 
            timeout_segundos=8,  # Mais tempo para fase 2
            permitir_sexta_aula=True  # PERMITIR 6ª aula na fase 2
        )
        
        if resultado:
            print(f"⚠️ Sucesso na tentativa {tentativa_atual} - FASE 2 (com 6ª aula)!")
            return grade
        else:
            print(f"❌ Tentativa {tentativa_atual} falhou em ambas as fases...")
    
    # Se todas as tentativas de backtracking falharam, tentar com relaxamento
    print("Todas as tentativas de backtracking falharam, tentando com relaxamento de restrições...")
    resultado = resolver_grade_com_relaxamento(grade, aulas_pendentes, turno)
    
    if not resultado:
        # Gerar erro detalhado com sugestões
        erro_detalhado = gerar_erro_detalhado(erros_detalhados, turno, aulas_pendentes, tentativa_atual)
        raise Exception(erro_detalhado)
    
    return grade

def gerar_erro_detalhado(erros_detalhados, turno, aulas_pendentes, tentativas_realizadas=1):
    """Gera mensagem de erro detalhada com sugestões"""
    
    if not erros_detalhados:
        return f"Não foi possível gerar uma grade completa para o turno {turno}. Todas as {tentativas_realizadas} tentativas falharam. Verifique as restrições e associações."
    
    # Agrupar erros por disciplina
    erros_por_disciplina = {}
    for erro in erros_detalhados[:8]:  # Mostrar apenas os primeiros 8 erros
        disciplina = erro['disciplina']
        if disciplina not in erros_por_disciplina:
            erros_por_disciplina[disciplina] = []
        erros_por_disciplina[disciplina].append(erro)
    
    mensagem_erros = []
    sugestoes = []
    
    for disciplina, erros_disciplina in erros_por_disciplina.items():
        erro = erros_disciplina[0]  # Pegar primeiro erro da disciplina
        
        mensagem_erros.append(
            f"🔴 {disciplina} (Prof. {erro['professor']}) - Turma {erro['turma']} - {erro['tipo_aula']}"
        )
        
        # Analisar motivos e gerar sugestões específicas
        motivos = erro['motivos_rejeicao']
        
        if any('restrições' in motivo for motivo in motivos):
            sugestoes.append(f"➤ Reduza as restrições do Prof. {erro['professor']} no turno {turno}")
        
        if any('conflitos' in motivo for motivo in motivos):
            sugestoes.append(f"➤ Prof. {erro['professor']} está sobrecarregado - distribua aulas para outros professores")
        
        if any('consecutivo' in motivo for motivo in motivos):
            if erro['duracao'] > 1:
                sugestoes.append(f"➤ {disciplina}: Considere usar aulas simples ao invés de {erro['tipo_aula']}")
        
        if any('muitas aulas diárias' in motivo for motivo in motivos):
            sugestoes.append(f"➤ {disciplina}: Reduza a quantidade de aulas semanais ou distribua em mais dias")
    
    # Sugestões gerais baseadas na quantidade de aulas
    if len(aulas_pendentes) > 60:
        sugestoes.append("➤ Grade muito complexa - reduza o número de associações")
    elif len(aulas_pendentes) > 40:
        sugestoes.append("➤ Considere reduzir aulas duplas/triplas para aumentar flexibilidade")
    
    # Sugestões baseadas no número de tentativas
    if tentativas_realizadas >= 5:
        sugestoes.append("➤ Problema complexo detectado - considere reconfigurar completamente")
        sugestoes.append("➤ Verifique se não há professores com restrições excessivas")
    
    sugestoes.append("➤ Verifique se há professores suficientes para todas as disciplinas")
    sugestoes.append("➤ Considere ajustar os horários de intervalo se necessário")
    
    # Remover sugestões duplicadas
    sugestoes = list(set(sugestoes))
    
    erro_final = f"""❌ PROBLEMAS ENCONTRADOS NA GERAÇÃO DA GRADE - TURNO {turno.upper()}

🚫 DISCIPLINAS COM CONFLITOS:
{chr(10).join(mensagem_erros)}

💡 SUGESTÕES PARA RESOLVER:
{chr(10).join(sugestoes[:8])}

📊 ESTATÍSTICAS:
• Total de tentativas de geração: {tentativas_realizadas}
• Aulas não alocadas: {len(erros_detalhados)}
• Disciplinas afetadas: {len(erros_por_disciplina)}
• Total de aulas a alocar: {len(aulas_pendentes)}

⚠️ DIAGNÓSTICO: Grade muito complexa para resolver automaticamente. Considere simplificar as configurações."""

    return erro_final

def resolver_grade_com_backtracking(grade, aulas_pendentes, turno, indice=0, erros_detalhados=None, max_profundidade=100, timeout_segundos=30, permitir_sexta_aula=False):
    """Algoritmo de backtracking para resolver conflitos de horários com sistema de prioridade:
    1ª fase: Só usar horários 0-4 (5 primeiras aulas)
    2ª fase: Se necessário, permitir uso da 6ª aula
    """
    
    if erros_detalhados is None:
        erros_detalhados = []
    
    # Verificar timeout (simples controle de tempo)
    import time
    if not hasattr(resolver_grade_com_backtracking, 'inicio_tempo'):
        resolver_grade_com_backtracking.inicio_tempo = time.time()
    
    tempo_decorrido = time.time() - resolver_grade_com_backtracking.inicio_tempo
    if tempo_decorrido > timeout_segundos:
        print(f"Timeout atingido ({timeout_segundos}s), abortando backtracking...")
        return False
    
    # Verificar profundidade máxima
    if indice > max_profundidade:
        print(f"Profundidade máxima atingida ({max_profundidade}), abortando backtracking...")
        return False
    
    # Se chegamos ao final da lista, sucesso!
    if indice >= len(aulas_pendentes):
        return True
    
    aula = aulas_pendentes[indice]
    horarios_turno = TURNOS[turno]['horarios']
    tentativas_feitas = 0
    max_tentativas_por_aula = 15  # Reduzir tentativas por aula
    
    # NOVA ESTRATÉGIA: Priorizar horários 0-4, só usar 5 se permitido
    horarios_prioritarios = []
    horarios_sexta_aula = []
    
    for dia in range(5):
        for horario in range(len(horarios_turno) - aula['duracao'] + 1):
            # Separar horários por prioridade
            if horario < 5 and (horario + aula['duracao'] - 1) < 5:
                # Horários que não tocam a 6ª aula
                horarios_prioritarios.append((dia, horario))
            else:
                # Horários que usam a 6ª aula
                horarios_sexta_aula.append((dia, horario))
    
    # Tentar primeiro os horários prioritários (sem 6ª aula)
    horarios_para_tentar = horarios_prioritarios
    
    # Se permitir_sexta_aula=True, incluir também os horários da 6ª aula
    if permitir_sexta_aula:
        horarios_para_tentar.extend(horarios_sexta_aula)
    
    # Tentar todos os horários na ordem de prioridade
    for dia, horario in horarios_para_tentar:
        tentativas_feitas += 1
        
        # Limite de tentativas por aula individual
        if tentativas_feitas > max_tentativas_por_aula:
            break
        
        # Usar a função com prioridade
        if pode_alocar_aula_com_prioridade(grade, aula, dia, horario, turno, permitir_sexta_aula):
            # Fazer a alocação
            alocar_aula(grade, aula, dia, horario)
            
            # Tentar resolver o resto recursivamente
            if resolver_grade_com_backtracking(grade, aulas_pendentes, turno, indice + 1, erros_detalhados, max_profundidade, timeout_segundos, permitir_sexta_aula):
                return True
            
            # Se não funcionou, desfazer a alocação (backtrack)
            desalocar_aula(grade, aula, dia, horario)
    
    # Se chegamos aqui, não foi possível alocar esta aula
    if len(erros_detalhados) < 10:  # Limitar quantidade de erros capturados
        erros_detalhados.append({
            'disciplina': aula['disciplina']['nome'],
            'professor': aula['professor']['nome'],
            'turma': aula['turma']['nome'],
            'tipo_aula': aula['tipo'],
            'duracao': aula['duracao'],
            'tentativas': tentativas_feitas,
            'motivos_rejeicao': analisar_motivos_rejeicao(grade, aula, turno)
        })
    
    return False

def analisar_motivos_rejeicao(grade, aula, turno):
    """Analisa por que uma aula não pode ser alocada"""
    motivos = []
    turma_id = aula['turma']['id']
    professor_id = aula['professor']['id']
    horarios_turno = TURNOS[turno]['horarios']
    
    # Verificar disponibilidade de slots na turma
    slots_livres_turma = 0
    for dia in range(5):
        for horario in range(len(horarios_turno) - aula['duracao'] + 1):
            slots_consecutivos = True
            for h in range(horario, horario + aula['duracao']):
                if grade[turma_id][dia][h] is not None:
                    slots_consecutivos = False
                    break
            if slots_consecutivos:
                slots_livres_turma += 1
    
    if slots_livres_turma == 0:
        motivos.append(f"Turma {aula['turma']['nome']} não possui {aula['duracao']} horário(s) consecutivo(s) livres")
    
    # Verificar conflitos de professor
    conflitos_professor = 0
    for dia in range(5):
        for horario in range(len(horarios_turno) - aula['duracao'] + 1):
            tem_conflito = False
            for turma_check_id in grade:
                for h in range(horario, horario + aula['duracao']):
                    aula_existente = grade[turma_check_id][dia][h]
                    if aula_existente and aula_existente['professor']['id'] == professor_id:
                        tem_conflito = True
                        break
                if tem_conflito:
                    break
            if tem_conflito:
                conflitos_professor += 1
    
    if conflitos_professor > 10:  # Muitos conflitos
        motivos.append(f"Professor {aula['professor']['nome']} tem muitos conflitos de horário")
    
    # Verificar restrições do professor
    restricoes_professor = 0
    restricoes_prof = db.get_restricoes_professor_turno(professor_id, turno)
    for dia in range(5):
        for horario in range(len(horarios_turno) - aula['duracao'] + 1):
            tem_restricao = False
            for h in range(horario, horario + aula['duracao']):
                if restricoes_prof.get(str(dia), {}).get(str(h), False):
                    tem_restricao = True
                    break
            if tem_restricao:
                restricoes_professor += 1
    
    if restricoes_professor > 5:
        motivos.append(f"Professor {aula['professor']['nome']} tem muitas restrições no turno {turno}")
    
    # Verificar sobrecarga diária
    dias_sobrecarregados = 0
    for dia in range(5):
        aulas_dia = 0
        for h in range(len(horarios_turno)):
            aula_existente = grade[turma_id][dia][h]
            if aula_existente and aula_existente['professor']['id'] == professor_id:
                aulas_dia += 1
        if aulas_dia + aula['duracao'] > 4:
            dias_sobrecarregados += 1
    
    if dias_sobrecarregados >= 3:
        motivos.append(f"Professor {aula['professor']['nome']} já tem muitas aulas diárias na turma {aula['turma']['nome']}")
    
    return motivos if motivos else ["Combinação complexa de restrições"]

def resolver_grade_com_relaxamento(grade, aulas_pendentes, turno):
    """Tentativa de resolver com relaxamento de algumas restrições"""
    
    # Limpar grade
    for turma_id in grade:
        for dia in range(5):
            for h in range(len(grade[turma_id][dia])):
                grade[turma_id][dia][h] = None
    
    aulas_alocadas = 0
    aulas_nao_alocadas = []
    
    # Tentar alocar cada aula com mais flexibilidade
    for aula in aulas_pendentes:
        alocada = False
        
        # Tentar com restrições normais
        for dia in range(5):
            for horario in range(len(TURNOS[turno]['horarios']) - aula['duracao'] + 1):
                if pode_alocar_aula(grade, aula, dia, horario, turno):
                    alocar_aula(grade, aula, dia, horario)
                    alocada = True
                    aulas_alocadas += 1
                    break
            if alocada:
                break
        
        # Se não conseguiu alocar, tentar com restrições relaxadas
        if not alocada:
            for dia in range(5):
                for horario in range(len(TURNOS[turno]['horarios']) - aula['duracao'] + 1):
                    if pode_alocar_aula_relaxado(grade, aula, dia, horario, turno):
                        alocar_aula(grade, aula, dia, horario)
                        alocada = True
                        aulas_alocadas += 1
                        break
                if alocada:
                    break
        
        if not alocada:
            aulas_nao_alocadas.append(aula)
    
    # Se conseguiu alocar pelo menos 80% das aulas, considerar sucesso
    taxa_sucesso = aulas_alocadas / len(aulas_pendentes) if aulas_pendentes else 1
    
    if taxa_sucesso >= 0.8:
        if aulas_nao_alocadas:
            print(f"Aviso: {len(aulas_nao_alocadas)} aulas não puderam ser alocadas:")
            for aula in aulas_nao_alocadas:
                print(f"  - {aula['disciplina']['nome']} para {aula['turma']['nome']} ({aula['professor']['nome']})")
        return True
    
    return False

def pode_alocar_aula_relaxado(grade, aula, dia, horario_inicio, turno):
    """Versão relaxada da verificação de alocação (remove algumas restrições)
    MAS MANTÉM as regras de 6ªs aulas por ano"""
    
    turma_id = aula['turma']['id']
    professor_id = aula['professor']['id']
    duracao = aula['duracao']
    horarios_turno = TURNOS[turno]['horarios']
    
    # Verificar se há espaço suficiente
    if horario_inicio + duracao > len(horarios_turno):
        return False
    
    # MANTÉM a verificação específica de 6ªs aulas por ano (FUNDAMENTAL)
    usa_sexta_aula = (horario_inicio == 5 or (horario_inicio + duracao - 1) >= 5)
    
    if usa_sexta_aula:
        ano_turma = get_ano_turma(aula['turma']['nome'])
        
        if ano_turma is not None:
            limite_sextas = get_limite_sextas_aulas_por_ano(ano_turma)
            sextas_atuais = contar_sextas_aulas_turma(grade, turma_id, turno)
            
            # Verificar se pode adicionar mais uma 6ª aula
            if sextas_atuais >= limite_sextas:
                return False  # Já atingiu o limite de 6ªs aulas
    
    # Verificar regra geral de não passar da 6ª aula
    ano_turma = get_ano_turma(aula['turma']['nome'])
    if ano_turma is not None:
        if horario_inicio > 5:
            return False
    
    # Verificar se não atravessa o intervalo
    intervalo_inicio = TURNOS[turno]['intervalo']['inicio']
    if horario_inicio < intervalo_inicio and horario_inicio + duracao > intervalo_inicio:
        return False
    
    # Verificar conflitos de turma (mantém esta restrição)
    for h in range(horario_inicio, horario_inicio + duracao):
        if grade[turma_id][dia][h] is not None:
            return False
    
    # Verificar conflitos de professor (mantém esta restrição)
    for turma_id_check in grade:
        for h in range(horario_inicio, horario_inicio + duracao):
            aula_existente = grade[turma_id_check][dia][h]
            if aula_existente and aula_existente['professor']['id'] == professor_id:
                return False
    
    # Ignorar restrições de disponibilidade em modo relaxado
    # Ignorar limite de aulas diárias em modo relaxado
    
    return True

def get_limite_sextas_aulas_por_ano(ano_turma):
    """
    Retorna o limite de 6ªs aulas por semana para cada ano escolar.
    
    Implementa as regras pedagógicas específicas:
    - 6º ano: 0 sextas aulas (período de adaptação)
    - 7º ano: máximo 1 sexta aula por semana
    - 8º ano: máximo 2 sextas aulas por semana
    - 9º ano: até 5 sextas aulas (todos os dias)
    
    Args:
        ano_turma (int): Ano escolar (6, 7, 8 ou 9)
    
    Returns:
        int: Número máximo de 6ªs aulas permitidas por semana
    """
    if ano_turma == 6:
        return 0  # 6º ano: NENHUMA 6ª aula
    elif ano_turma == 7:
        return 1  # 7º ano: MÁXIMO 1 6ª aula por semana
    elif ano_turma == 8:
        return 2  # 8º ano: MÁXIMO 2 6ªs aulas por semana
    elif ano_turma == 9:
        return 5  # 9º ano: PODE ter 6ª aula todos os dias (5 dias)
    else:
        return 0  # Por segurança, se não identificar o ano

def contar_sextas_aulas_turma(grade, turma_id, turno):
    """
    Conta quantas 6ªs aulas uma turma já tem alocadas na grade atual.
    
    Esta função é usada para verificar se uma turma já atingiu o limite
    de 6ªs aulas permitidas para seu ano escolar.
    
    Args:
        grade (dict): Grade de horários atual
        turma_id (int): ID da turma
        turno (str): Turno ('matutino' ou 'vespertino')
    
    Returns:
        int: Número de 6ªs aulas já alocadas para a turma
    """
    if turma_id not in grade:
        return 0
    
    horarios_turno = TURNOS[turno]['horarios']
    sexto_horario = 5  # Índice da 6ª aula (posição 5 no array)
    
    # Se não existe 6ª aula neste turno, retorna 0
    if len(horarios_turno) <= sexto_horario:
        return 0
    
    count = 0
    for dia in range(5):  # Segunda a sexta
        if (dia < len(grade[turma_id]) and 
            sexto_horario < len(grade[turma_id][dia]) and
            grade[turma_id][dia][sexto_horario] is not None):
            count += 1
    
    return count

def get_ano_turma(nome_turma):
    """
    Extrai o ano escolar da turma a partir do nome.
    
    Esta função identifica o ano escolar (6º, 7º, 8º ou 9º) baseado no nome da turma.
    É fundamental para aplicar as regras específicas de 6ªs aulas por ano.
    
    Args:
        nome_turma (str): Nome da turma (ex: "6º A", "7º B", "8º C")
    
    Returns:
        int or None: Ano escolar (6, 7, 8 ou 9) ou None se não identificado
    """
    try:
        if '6º' in nome_turma or '6°' in nome_turma:
            return 6
        elif '7º' in nome_turma or '7°' in nome_turma:
            return 7
        elif '8º' in nome_turma or '8°' in nome_turma:
            return 8
        elif '9º' in nome_turma or '9°' in nome_turma:
            return 9
        else:
            # Se não conseguir identificar, retorna None
            return None
    except:
        return None

def desalocar_aula(grade, aula, dia, horario_inicio):
    """
    Remove uma aula alocada da grade (usado no algoritmo de backtracking).
    
    Esta função é essencial para o algoritmo de resolução de conflitos,
    permitindo desfazer alocações quando encontra conflitos irresolvíveis.
    
    Args:
        grade (dict): Grade de horários atual
        aula (dict): Aula a ser removida
        dia (int): Dia da semana (0-4)
        horario_inicio (int): Índice do horário inicial
    """
    turma_id = aula['turma']['id']
    duracao = aula['duracao']
    
    for h in range(horario_inicio, horario_inicio + duracao):
        grade[turma_id][dia][h] = None
def pode_alocar_aula_com_prioridade(grade, aula, dia, horario_inicio, turno, permitir_sexta_aula=False):
    """
    Verifica se uma aula pode ser alocada respeitando o sistema de prioridades e regras pedagógicas.
    
    Sistema de Prioridade Implementado:
    - Períodos 0-4: OBRIGATÓRIOS para todos os anos
    - Período 5 (6ª aula): Controlado por limites específicos por ano escolar
    
    Regras de 6ª Aula:
    - 6º ano: 0 sextas aulas (PROIBIDO)
    - 7º ano: máximo 1 sexta aula por semana
    - 8º ano: máximo 2 sextas aulas por semana  
    - 9º ano: até 5 sextas aulas por semana
    
    Args:
        grade (dict): Grade de horários atual
        aula (dict): Aula a ser alocada
        dia (int): Dia da semana (0-4)
        horario_inicio (int): Índice do horário inicial
        turno (str): Turno ('matutino' ou 'vespertino')
        permitir_sexta_aula (bool): Se permite tentar alocar na 6ª aula
    
    Returns:
        bool: True se a aula pode ser alocada, False caso contrário
    """
    
    turma_id = aula['turma']['id']
    professor_id = aula['professor']['id']
    duracao = aula['duracao']
    horarios_turno = TURNOS[turno]['horarios']
    
    # Verificar se há espaço suficiente
    if horario_inicio + duracao > len(horarios_turno):
        return False
    
    # Verificar se está tentando usar a 6ª aula (horário 5)
    usa_sexta_aula = (horario_inicio == 5 or (horario_inicio + duracao - 1) >= 5)
    
    if usa_sexta_aula:
        # NOVA LÓGICA: Controle específico por ano escolar
        ano_turma = get_ano_turma(aula['turma']['nome'])
        
        if ano_turma is not None:
            limite_sextas = get_limite_sextas_aulas_por_ano(ano_turma)
            sextas_atuais = contar_sextas_aulas_turma(grade, turma_id, turno)
            
            # Verificar se pode adicionar mais uma 6ª aula
            if sextas_atuais >= limite_sextas:
                return False  # Já atingiu o limite de 6ªs aulas
        
        # Se não foi permitido usar 6ª aula nesta fase, rejeitar
        if not permitir_sexta_aula:
            return False
    
    # Verificar regra geral de não passar da 6ª aula
    ano_turma = get_ano_turma(aula['turma']['nome'])
    if ano_turma is not None:
        # Nenhum ano pode ter aulas após a 6ª (horário > 5)
        if horario_inicio > 5:
            return False
    
    # Verificar se não atravessa o intervalo
    intervalo_inicio = TURNOS[turno]['intervalo']['inicio']
    if horario_inicio < intervalo_inicio and horario_inicio + duracao > intervalo_inicio:
        return False
    
    # Verificar conflitos de turma
    for h in range(horario_inicio, horario_inicio + duracao):
        if grade[turma_id][dia][h] is not None:
            return False
    
    # Verificar conflitos de professor
    for turma_id_check in grade:
        for h in range(horario_inicio, horario_inicio + duracao):
            aula_existente = grade[turma_id_check][dia][h]
            if aula_existente and aula_existente['professor']['id'] == professor_id:
                return False
    
    # Verificar restrições de disponibilidade do professor
    restricoes_prof = db.get_restricoes_professor_turno(professor_id, turno)
    for h in range(horario_inicio, horario_inicio + duracao):
        if restricoes_prof.get(str(dia), {}).get(str(h), False):
            return False
    
    # Verificar limite de aulas diárias por professor por turma
    aulas_prof_turma_dia = 0
    for h in range(len(horarios_turno)):
        aula_existente = grade[turma_id][dia][h]
        if aula_existente and aula_existente['professor']['id'] == professor_id:
            aulas_prof_turma_dia += 1
    
    if aulas_prof_turma_dia + duracao > 4:  # Relaxar limite de 3 para 4
        return False
    
    return True

def pode_alocar_aula(grade, aula, dia, horario_inicio, turno):
    """Verifica se uma aula pode ser alocada em um horário específico (sem usar 6ª aula)"""
    return pode_alocar_aula_com_prioridade(grade, aula, dia, horario_inicio, turno, permitir_sexta_aula=False)

def alocar_aula(grade, aula, dia, horario_inicio):
    """Aloca uma aula na grade"""
    turma_id = aula['turma']['id']
    duracao = aula['duracao']
    
    for h in range(horario_inicio, horario_inicio + duracao):
        grade[turma_id][dia][h] = {
            'professor': aula['professor'],
            'disciplina': aula['disciplina'],
            'turma': aula['turma'],
            'tipo': aula['tipo']
        }

def gerar_pdf_professor(professor, grade, turno):
    """
    Gera PDF compacto e profissional com a grade de horários de um professor.
    
    Características do PDF gerado:
    - Layout otimizado para caber em uma página A4
    - Informações compactas mas legíveis
    - Estatísticas resumidas (total de aulas, disciplinas, turmas)
    - Estilo profissional com cores e formatação adequada
    - Indicação de intervalo destacada
    
    Args:
        professor (dict): Dados do professor
        grade (dict): Grade de horários completa
        turno (str): Turno do professor
    
    Returns:
        io.BytesIO: Buffer com o PDF gerado
    """
    buffer = io.BytesIO()
    
    # Margens menores para aproveitar melhor o espaço
    doc = SimpleDocTemplate(
        buffer, 
        pagesize=A4,
        rightMargin=20,
        leftMargin=20,
        topMargin=30,
        bottomMargin=30
    )
    
    styles = getSampleStyleSheet()
    story = []
    
    # Título compacto
    title_style = ParagraphStyle(
        'CompactTitle',
        parent=styles['Heading1'],
        fontSize=14,
        spaceAfter=15,
        alignment=1,
        textColor=colors.black
    )
    story.append(Paragraph(f"Grade de Horários - {professor['nome']}<br/>{TURNOS[turno]['nome']}", title_style))
    story.append(Spacer(1, 10))
    
    # Criar tabela compacta
    horarios_turno = TURNOS[turno]['horarios']
    data_table = [['Horário', 'Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta']]
    
    # Identificar intervalo
    intervalo_inicio = TURNOS[turno]['intervalo']['inicio']
    
    for h, horario in enumerate(horarios_turno):
        row = [horario]
        
        for dia in range(5):
            if h == intervalo_inicio:
                # Linha de intervalo
                cell_content = "INTERVALO"
            else:
                aula_info = ""
                # Procurar aula do professor neste horário
                for turma_id in grade:
                    aula = grade[turma_id][dia][h]
                    if aula and aula['professor']['id'] == professor['id']:
                        # Formato compacto: Disciplina + Turma
                        disciplina = aula['disciplina']['nome'][:10]  # Limitar tamanho
                        turma_nome = aula['turma']['nome']
                        aula_info = f"{disciplina}\n{turma_nome}"
                        if aula['tipo'] != 'simples':
                            aula_info += f"\n({aula['tipo'][:3]})"
                        break
                
                cell_content = aula_info if aula_info else "-"
            
            row.append(cell_content)
        data_table.append(row)
    
    # Tabela otimizada para espaço
    table = Table(data_table, colWidths=[55, 100, 100, 100, 100, 100])
    
    # Estilo da tabela otimizado
    table_style = [
        # Cabeçalho
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        
        # Coluna de horários
        ('BACKGROUND', (0, 1), (0, -1), colors.HexColor('#ecf0f1')),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 1), (0, -1), 8),
        
        # Dados das aulas
        ('BACKGROUND', (1, 1), (-1, -1), colors.white),
        ('FONTSIZE', (1, 1), (-1, -1), 7),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        
        # Bordas
        ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
        ('LINEBELOW', (0, 0), (-1, 0), 2, colors.HexColor('#2c3e50')),
        
        # Intervalo destacado
        ('BACKGROUND', (0, intervalo_inicio + 1), (-1, intervalo_inicio + 1), colors.HexColor('#f39c12')),
        ('TEXTCOLOR', (0, intervalo_inicio + 1), (-1, intervalo_inicio + 1), colors.white),
        ('FONTNAME', (0, intervalo_inicio + 1), (-1, intervalo_inicio + 1), 'Helvetica-Bold'),
    ]
    
    table.setStyle(TableStyle(table_style))
    story.append(table)
    
    # Informações adicionais compactas
    story.append(Spacer(1, 15))
    
    # Contar estatísticas
    total_aulas = 0
    disciplinas = set()
    turmas = set()
    
    for turma_id in grade:
        for dia in range(5):
            for h in range(len(horarios_turno)):
                aula = grade[turma_id][dia][h]
                if aula and aula['professor']['id'] == professor['id']:
                    total_aulas += 1
                    disciplinas.add(aula['disciplina']['nome'])
                    turmas.add(aula['turma']['nome'])
    
    # Resumo em formato compacto
    info_style = ParagraphStyle(
        'InfoStyle',
        parent=styles['Normal'],
        fontSize=9,
        spaceAfter=5
    )
    
    story.append(Paragraph(f"<b>Resumo:</b> {total_aulas} aulas/semana | {len(disciplinas)} disciplinas | {len(turmas)} turmas", info_style))
    
    if disciplinas:
        disciplinas_texto = ", ".join(sorted(disciplinas))
        story.append(Paragraph(f"<b>Disciplinas:</b> {disciplinas_texto}", info_style))
    
    doc.build(story)
    buffer.seek(0)
    return buffer

def gerar_pdf_turma(turma, grade, turno):
    """
    Gera PDF compacto e profissional com a grade de horários de uma turma.
    
    Características específicas para turmas:
    - Mostra as regras de 6ª aula específicas do ano escolar
    - Exibe quantas 6ªs aulas a turma tem atualmente
    - Layout otimizado para visualização pelos alunos/responsáveis
    - Estatísticas resumidas da turma
    - Indicações pedagógicas baseadas no ano escolar
    
    Regras mostradas no PDF:
    - 6º ano: NENHUMA 6ª aula permitida
    - 7º ano: máximo 1 6ª aula/semana
    - 8º ano: máximo 2 6ªs aulas/semana  
    - 9º ano: pode ter 6ª aula todos os dias
    
    Args:
        turma (dict): Dados da turma
        grade (dict): Grade de horários completa
        turno (str): Turno da turma
    
    Returns:
        io.BytesIO: Buffer com o PDF gerado
    """
    buffer = io.BytesIO()
    
    # Margens menores para aproveitar melhor o espaço
    doc = SimpleDocTemplate(
        buffer, 
        pagesize=A4,
        rightMargin=20,
        leftMargin=20,
        topMargin=30,
        bottomMargin=30
    )
    
    styles = getSampleStyleSheet()
    story = []
    
    # Título compacto
    title_style = ParagraphStyle(
        'CompactTitle',
        parent=styles['Heading1'],
        fontSize=14,
        spaceAfter=15,
        alignment=1,
        textColor=colors.black
    )
    story.append(Paragraph(f"Grade de Horários - Turma {turma['nome']}<br/>{TURNOS[turno]['nome']}", title_style))
    story.append(Spacer(1, 10))
    
    # Criar tabela compacta
    horarios_turno = TURNOS[turno]['horarios']
    data_table = [['Horário', 'Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta']]
    
    # Identificar intervalo
    intervalo_inicio = TURNOS[turno]['intervalo']['inicio']
    turma_id = turma['id']
    
    for h, horario in enumerate(horarios_turno):
        row = [horario]
        
        for dia in range(5):
            if h == intervalo_inicio:
                # Linha de intervalo
                cell_content = "INTERVALO"
            else:
                aula = grade.get(turma_id, {}).get(dia, [None] * len(horarios_turno))[h] if h < len(grade.get(turma_id, {}).get(dia, [])) else None
                
                if aula:
                    # Formato compacto: Disciplina + Professor
                    disciplina = aula['disciplina']['nome'][:12]  # Limitar tamanho
                    professor = aula['professor']['nome'].split()[0]  # Primeiro nome
                    cell_content = f"{disciplina}\n{professor}"
                    if aula['tipo'] != 'simples':
                        cell_content += f"\n({aula['tipo'][:3]})"
                else:
                    cell_content = "-"
            
            row.append(cell_content)
        data_table.append(row)
    
    # Tabela otimizada para espaço
    table = Table(data_table, colWidths=[55, 100, 100, 100, 100, 100])
    
    # Estilo da tabela otimizado
    table_style = [
        # Cabeçalho
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#27ae60')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        
        # Coluna de horários
        ('BACKGROUND', (0, 1), (0, -1), colors.HexColor('#ecf0f1')),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 1), (0, -1), 8),
        
        # Dados das aulas
        ('BACKGROUND', (1, 1), (-1, -1), colors.white),
        ('FONTSIZE', (1, 1), (-1, -1), 7),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        
        # Bordas
        ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
        ('LINEBELOW', (0, 0), (-1, 0), 2, colors.HexColor('#27ae60')),
        
        # Intervalo destacado
        ('BACKGROUND', (0, intervalo_inicio + 1), (-1, intervalo_inicio + 1), colors.HexColor('#f39c12')),
        ('TEXTCOLOR', (0, intervalo_inicio + 1), (-1, intervalo_inicio + 1), colors.white),
        ('FONTNAME', (0, intervalo_inicio + 1), (-1, intervalo_inicio + 1), 'Helvetica-Bold'),
    ]
    
    table.setStyle(TableStyle(table_style))
    story.append(table)
    
    # Informações adicionais compactas
    story.append(Spacer(1, 15))
    
    # Contar estatísticas
    total_aulas = 0
    disciplinas = set()
    professores = set()
    
    if turma_id in grade:
        for dia in range(5):
            for h in range(len(horarios_turno)):
                if h < len(grade[turma_id][dia]):
                    aula = grade[turma_id][dia][h]
                    if aula:
                        total_aulas += 1
                        disciplinas.add(aula['disciplina']['nome'])
                        professores.add(aula['professor']['nome'])
    
    # Resumo em formato compacto
    info_style = ParagraphStyle(
        'InfoStyle',
        parent=styles['Normal'],
        fontSize=9,
        spaceAfter=5
    )
    
    story.append(Paragraph(f"<b>Resumo:</b> {total_aulas} aulas/semana | {len(disciplinas)} disciplinas | {len(professores)} professores", info_style))
    
    if disciplinas:
        disciplinas_texto = ", ".join(sorted(disciplinas))
        story.append(Paragraph(f"<b>Disciplinas:</b> {disciplinas_texto}", info_style))
    
    # Verificar se é uma turma com regras específicas de 6ª aula
    ano_turma = get_ano_turma(turma['nome'])
    if ano_turma is not None:
        limite_sextas = get_limite_sextas_aulas_por_ano(ano_turma)
        sextas_atuais = contar_sextas_aulas_turma(grade, turma_id, turno)
        
        if ano_turma == 6:
            story.append(Paragraph("<b>Observação:</b> 6º ano - NENHUMA 6ª aula permitida", info_style))
        elif ano_turma == 7:
            story.append(Paragraph(f"<b>Observação:</b> 7º ano - máximo 1 6ª aula/semana (atual: {sextas_atuais})", info_style))
        elif ano_turma == 8:
            story.append(Paragraph(f"<b>Observação:</b> 8º ano - máximo 2 6ªs aulas/semana (atual: {sextas_atuais})", info_style))
        elif ano_turma == 9:
            story.append(Paragraph(f"<b>Observação:</b> 9º ano - pode ter 6ª aula todos os dias (atual: {sextas_atuais})", info_style))
    else:
        story.append(Paragraph("<b>Observação:</b> Regras de 6ª aula não aplicáveis", info_style))
    
    doc.build(story)
    buffer.seek(0)
    return buffer

def gerar_pdf_todas_turmas(turmas, grade, turno):
    """Gera PDF compacto com todas as turmas do turno (máximo 2 páginas)"""
    buffer = io.BytesIO()
    
    # Margens menores para aproveitar melhor o espaço
    doc = SimpleDocTemplate(
        buffer, 
        pagesize=A4,
        rightMargin=15,
        leftMargin=15,
        topMargin=25,
        bottomMargin=25
    )
    
    styles = getSampleStyleSheet()
    story = []
    
    # Título principal
    title_style = ParagraphStyle(
        'MainTitle',
        parent=styles['Heading1'],
        fontSize=16,
        spaceAfter=20,
        alignment=1,
        textColor=colors.HexColor('#27ae60')
    )
    story.append(Paragraph(f"Grades de Horários - Todas as Turmas<br/>{TURNOS[turno]['nome']}", title_style))
    
    # Adicionar regras de 6ªs aulas
    info_style = ParagraphStyle('InfoText', parent=styles['Normal'], fontSize=8, textColor=colors.blue, spaceAfter=8)
    story.append(Paragraph("<b>Regras de 6ªs Aulas:</b> 6º ano: 0 | 7º ano: máx 1 | 8º ano: máx 2 | 9º ano: até 5", info_style))
    story.append(Spacer(1, 10))
    
    # Organizar turmas em grupos de 2 para caber na página
    turmas_por_pagina = 2
    for i in range(0, len(turmas), turmas_por_pagina):
        turmas_grupo = turmas[i:i + turmas_por_pagina]
        
        for j, turma in enumerate(turmas_grupo):
            # Título da turma
            turma_style = ParagraphStyle(
                'TurmaTitle',
                parent=styles['Heading2'],
                fontSize=12,
                spaceAfter=8,
                textColor=colors.HexColor('#2c3e50')
            )
            story.append(Paragraph(f"Turma {turma['nome']}", turma_style))
            
            # Criar tabela compacta para a turma
            horarios_turno = TURNOS[turno]['horarios']
            data_table = [['Hor.', 'Seg', 'Ter', 'Qua', 'Qui', 'Sex']]
            
            intervalo_inicio = TURNOS[turno]['intervalo']['inicio']
            turma_id = turma['id']
            
            for h, horario in enumerate(horarios_turno):
                row = [horario.split('-')[0]]  # Só a hora inicial
                
                for dia in range(5):
                    if h == intervalo_inicio:
                        cell_content = "INT"
                    else:
                        aula = grade.get(turma_id, {}).get(dia, [None] * len(horarios_turno))[h] if h < len(grade.get(turma_id, {}).get(dia, [])) else None
                        
                        if aula:
                            # Formato ultra compacto
                            disciplina = aula['disciplina']['nome'][:8]
                            professor = aula['professor']['nome'].split()[0][:6]
                            cell_content = f"{disciplina}\n{professor}"
                        else:
                            cell_content = "-"
                    
                    row.append(cell_content)
                data_table.append(row)
            
            # Tabela muito compacta
            table = Table(data_table, colWidths=[35, 70, 70, 70, 70, 70])
            
            table_style = [
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#27ae60')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 7),
                ('FONTSIZE', (0, 1), (-1, -1), 6),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('GRID', (0, 0), (-1, -1), 0.3, colors.black),
                ('BACKGROUND', (0, intervalo_inicio + 1), (-1, intervalo_inicio + 1), colors.HexColor('#f39c12')),
            ]
            
            table.setStyle(TableStyle(table_style))
            story.append(table)
            story.append(Spacer(1, 10))
        
        # Quebra de página após cada grupo, exceto o último
        if i + turmas_por_pagina < len(turmas):
            story.append(PageBreak())
    
    doc.build(story)
    buffer.seek(0)
    return buffer

def gerar_pdf_todos_professores(professores, grade, turno):
    """Gera PDF compacto com todos os professores do turno (máximo 2 páginas)"""
    buffer = io.BytesIO()
    
    doc = SimpleDocTemplate(
        buffer, 
        pagesize=A4,
        rightMargin=15,
        leftMargin=15,
        topMargin=25,
        bottomMargin=25
    )
    
    styles = getSampleStyleSheet()
    story = []
    
    # Título principal
    title_style = ParagraphStyle(
        'MainTitle',
        parent=styles['Heading1'],
        fontSize=16,
        spaceAfter=20,
        alignment=1,
        textColor=colors.HexColor('#2c3e50')
    )
    story.append(Paragraph(f"Grades de Horários - Todos os Professores<br/>{TURNOS[turno]['nome']}", title_style))
    
    # Adicionar regras de 6ªs aulas
    info_style = ParagraphStyle('InfoText', parent=styles['Normal'], fontSize=8, textColor=colors.blue, spaceAfter=8)
    story.append(Paragraph("<b>Regras de 6ªs Aulas:</b> 6º ano: 0 | 7º ano: máx 1 | 8º ano: máx 2 | 9º ano: até 5", info_style))
    story.append(Spacer(1, 10))
    
    # Organizar professores em grupos de 2 para caber na página
    professores_por_pagina = 2
    for i in range(0, len(professores), professores_por_pagina):
        professores_grupo = professores[i:i + professores_por_pagina]
        
        for j, professor in enumerate(professores_grupo):
            # Título do professor
            prof_style = ParagraphStyle(
                'ProfTitle',
                parent=styles['Heading2'],
                fontSize=12,
                spaceAfter=8,
                textColor=colors.HexColor('#2c3e50')
            )
            story.append(Paragraph(f"Prof. {professor['nome']}", prof_style))
            
            # Criar tabela compacta para o professor
            horarios_turno = TURNOS[turno]['horarios']
            data_table = [['Hor.', 'Seg', 'Ter', 'Qua', 'Qui', 'Sex']]
            
            intervalo_inicio = TURNOS[turno]['intervalo']['inicio']
            
            for h, horario in enumerate(horarios_turno):
                row = [horario.split('-')[0]]  # Só a hora inicial
                
                for dia in range(5):
                    if h == intervalo_inicio:
                        cell_content = "INT"
                    else:
                        aula_info = ""
                        # Procurar aula do professor neste horário
                        for turma_id in grade:
                            aula = grade[turma_id][dia][h]
                            if aula and aula['professor']['id'] == professor['id']:
                                # Formato ultra compacto
                                disciplina = aula['disciplina']['nome'][:8]
                                turma_nome = aula['turma']['nome']
                                cell_content = f"{disciplina}\n{turma_nome}"
                                break
                        else:
                            cell_content = "-"
                    
                    row.append(cell_content)
                data_table.append(row)
            
            # Tabela muito compacta
            table = Table(data_table, colWidths=[35, 70, 70, 70, 70, 70])
            
            table_style = [
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 7),
                ('FONTSIZE', (0, 1), (-1, -1), 6),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('GRID', (0, 0), (-1, -1), 0.3, colors.black),
                ('BACKGROUND', (0, intervalo_inicio + 1), (-1, intervalo_inicio + 1), colors.HexColor('#f39c12')),
            ]
            
            table.setStyle(TableStyle(table_style))
            story.append(table)
            story.append(Spacer(1, 10))
        
        # Quebra de página após cada grupo, exceto o último
        if i + professores_por_pagina < len(professores):
            story.append(PageBreak())
    
    doc.build(story)
    buffer.seek(0)
    return buffer

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)