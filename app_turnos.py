from flask import Flask, render_template, request, jsonify, send_file
import json
import os
from datetime import datetime
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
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
    
    return send_file(
        pdf_buffer,
        as_attachment=True,
        download_name=f"grade_{professor['nome'].replace(' ', '_')}_{turno}.pdf",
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
    
    return send_file(
        pdf_buffer,
        as_attachment=True,
        download_name=f"grade_{turma['nome'].replace(' ', '_')}_{turno}.pdf",
        mimetype='application/pdf'
    )

def gerar_grade_horarios(turno):
    """Algoritmo avançado de geração de grade de horários com resolução de conflitos"""
    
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
    
    # Tentar resolver com backtracking
    resultado = resolver_grade_com_backtracking(grade, aulas_pendentes, turno, 0, erros_detalhados)
    
    if not resultado:
        # Se não conseguir resolver completamente, tentar com relaxamento de restrições
        print("Primeira tentativa falhou, tentando com relaxamento de restrições...")
        resultado = resolver_grade_com_relaxamento(grade, aulas_pendentes, turno)
        
        if not resultado:
            # Gerar erro detalhado com sugestões
            erro_detalhado = gerar_erro_detalhado(erros_detalhados, turno, aulas_pendentes)
            raise Exception(erro_detalhado)
    
    return grade

def gerar_erro_detalhado(erros_detalhados, turno, aulas_pendentes):
    """Gera mensagem de erro detalhada com sugestões"""
    
    if not erros_detalhados:
        return f"Não foi possível gerar uma grade completa para o turno {turno}. Verifique as restrições e associações."
    
    # Agrupar erros por disciplina
    erros_por_disciplina = {}
    for erro in erros_detalhados[:5]:  # Mostrar apenas os primeiros 5 erros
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
    
    # Sugestões gerais
    if len(aulas_pendentes) > 50:
        sugestoes.append("➤ Grade muito complexa - considere reduzir o número de associações")
    
    sugestoes.append("➤ Verifique se há professores suficientes para todas as disciplinas")
    sugestoes.append("➤ Considere ajustar os horários de intervalo se necessário")
    
    # Remover sugestões duplicadas
    sugestoes = list(set(sugestoes))
    
    erro_final = f"""❌ PROBLEMAS ENCONTRADOS NA GERAÇÃO DA GRADE - TURNO {turno.upper()}

🚫 DISCIPLINAS COM CONFLITOS:
{chr(10).join(mensagem_erros)}

💡 SUGESTÕES PARA RESOLVER:
{chr(10).join(sugestoes[:6])}

📊 ESTATÍSTICAS:
• Total de aulas não alocadas: {len(erros_detalhados)}
• Disciplinas afetadas: {len(erros_por_disciplina)}
• Tentativas realizadas: {sum(erro['tentativas'] for erro in erros_detalhados)}"""

    return erro_final

def resolver_grade_com_backtracking(grade, aulas_pendentes, turno, indice=0, erros_detalhados=None):
    """Algoritmo de backtracking para resolver conflitos de horários"""
    
    if erros_detalhados is None:
        erros_detalhados = []
    
    # Se chegamos ao final da lista, sucesso!
    if indice >= len(aulas_pendentes):
        return True
    
    aula = aulas_pendentes[indice]
    horarios_turno = TURNOS[turno]['horarios']
    tentativas_feitas = 0
    max_tentativas = 25  # 5 dias x 5 horários médios
    
    # Tentar todos os horários possíveis
    for dia in range(5):
        for horario in range(len(horarios_turno) - aula['duracao'] + 1):
            tentativas_feitas += 1
            
            if pode_alocar_aula(grade, aula, dia, horario, turno):
                # Fazer a alocação
                alocar_aula(grade, aula, dia, horario)
                
                # Tentar resolver o resto recursivamente
                if resolver_grade_com_backtracking(grade, aulas_pendentes, turno, indice + 1, erros_detalhados):
                    return True
                
                # Se não funcionou, desfazer a alocação (backtrack)
                desalocar_aula(grade, aula, dia, horario)
    
    # Se chegamos aqui, não foi possível alocar esta aula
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
    """Versão relaxada da verificação de alocação (remove algumas restrições)"""
    
    turma_id = aula['turma']['id']
    professor_id = aula['professor']['id']
    duracao = aula['duracao']
    horarios_turno = TURNOS[turno]['horarios']
    
    # Verificar se há espaço suficiente
    if horario_inicio + duracao > len(horarios_turno):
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

def desalocar_aula(grade, aula, dia, horario_inicio):
    """Remove uma aula alocada da grade (para backtracking)"""
    turma_id = aula['turma']['id']
    duracao = aula['duracao']
    
    for h in range(horario_inicio, horario_inicio + duracao):
        grade[turma_id][dia][h] = None
def pode_alocar_aula(grade, aula, dia, horario_inicio, turno):
    """Verifica se uma aula pode ser alocada em um horário específico"""
    
    turma_id = aula['turma']['id']
    professor_id = aula['professor']['id']
    duracao = aula['duracao']
    horarios_turno = TURNOS[turno]['horarios']
    
    # Verificar se há espaço suficiente
    if horario_inicio + duracao > len(horarios_turno):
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
    """Gera PDF com a grade de um professor"""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    
    # Título
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        spaceAfter=30,
        alignment=1  # Center
    )
    story.append(Paragraph(f"Grade de Horários - {professor['nome']} ({TURNOS[turno]['nome']})", title_style))
    story.append(Spacer(1, 20))
    
    # Criar tabela
    horarios_turno = TURNOS[turno]['horarios']
    data_table = [['Horário'] + DIAS_SEMANA]
    
    for h, horario in enumerate(horarios_turno):
        row = [horario]
        for dia in range(5):
            aula_info = ""
            for turma_id in grade:
                aula = grade[turma_id][dia][h]
                if aula and aula['professor']['id'] == professor['id']:
                    aula_info = f"{aula['disciplina']['nome']}\n{aula['turma']['nome']}"
                    break
            row.append(aula_info)
        data_table.append(row)
    
    table = Table(data_table)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    
    story.append(table)
    doc.build(story)
    buffer.seek(0)
    return buffer

def gerar_pdf_turma(turma, grade, turno):
    """Gera PDF com a grade de uma turma"""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    
    # Título
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        spaceAfter=30,
        alignment=1  # Center
    )
    story.append(Paragraph(f"Grade de Horários - {turma['nome']} ({TURNOS[turno]['nome']})", title_style))
    story.append(Spacer(1, 20))
    
    # Criar tabela
    horarios_turno = TURNOS[turno]['horarios']
    data_table = [['Horário'] + DIAS_SEMANA]
    
    turma_id = turma['id']
    for h, horario in enumerate(horarios_turno):
        row = [horario]
        for dia in range(5):
            aula = grade[turma_id][dia][h]
            if aula:
                aula_info = f"{aula['disciplina']['nome']}\n{aula['professor']['nome']}"
            else:
                aula_info = ""
            row.append(aula_info)
        data_table.append(row)
    
    table = Table(data_table)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    
    story.append(table)
    doc.build(story)
    buffer.seek(0)
    return buffer

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)