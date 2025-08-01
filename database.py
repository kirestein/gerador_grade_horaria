import sqlite3
import json
import os
from contextlib import contextmanager

DATABASE_PATH = 'escola_turnos.db'

def init_database():
    """Inicializa o banco de dados e cria as tabelas"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Tabela de professores
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS professores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL UNIQUE
        )
    ''')
    
    # Tabela de disciplinas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS disciplinas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL UNIQUE
        )
    ''')
    
    # Tabela de turmas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS turmas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL UNIQUE,
            turno TEXT NOT NULL,
            tipo_ensino TEXT NOT NULL
        )
    ''')
    
    # Tabela de associações professor-disciplina-turma
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS associacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            professor_id INTEGER NOT NULL,
            disciplina_id INTEGER NOT NULL,
            turma_id INTEGER NOT NULL,
            aulas_semanais INTEGER NOT NULL,
            aulas_duplas BOOLEAN DEFAULT FALSE,
            aulas_triplas BOOLEAN DEFAULT FALSE,
            FOREIGN KEY (professor_id) REFERENCES professores (id),
            FOREIGN KEY (disciplina_id) REFERENCES disciplinas (id),
            FOREIGN KEY (turma_id) REFERENCES turmas (id)
        )
    ''')
    
    # Tabela de restrições de horário
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS restricoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            professor_id INTEGER NOT NULL,
            turno TEXT NOT NULL,
            restricoes_json TEXT NOT NULL,
            FOREIGN KEY (professor_id) REFERENCES professores (id),
            UNIQUE(professor_id, turno)
        )
    ''')
    
    # Tabela de grades geradas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS grades_geradas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            turno TEXT NOT NULL UNIQUE,
            grade_json TEXT NOT NULL,
            data_geracao DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

@contextmanager
def get_db_connection():
    """Context manager para conexões com o banco"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row  # Para acessar colunas por nome
    try:
        yield conn
    finally:
        conn.close()

# Funções para Professores
def get_all_professores():
    """Retorna todos os professores"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM professores ORDER BY nome')
        return [dict(row) for row in cursor.fetchall()]

def add_professor(nome):
    """Adiciona um novo professor"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        try:
            cursor.execute('INSERT INTO professores (nome) VALUES (?)', (nome,))
            conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            return None

def get_professor_by_id(professor_id):
    """Retorna um professor pelo ID"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM professores WHERE id = ?', (professor_id,))
        row = cursor.fetchone()
        return dict(row) if row else None

def update_professor(professor_id, nome):
    """Atualiza um professor"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        try:
            cursor.execute('UPDATE professores SET nome = ? WHERE id = ?', (nome, professor_id))
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.IntegrityError:
            return False

def delete_professor(professor_id):
    """Deleta um professor"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM professores WHERE id = ?', (professor_id,))
        conn.commit()
        return cursor.rowcount > 0

# Funções para Disciplinas
def get_all_disciplinas():
    """Retorna todas as disciplinas"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM disciplinas ORDER BY nome')
        return [dict(row) for row in cursor.fetchall()]

def add_disciplina(nome):
    """Adiciona uma nova disciplina"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        try:
            cursor.execute('INSERT INTO disciplinas (nome) VALUES (?)', (nome,))
            conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            return None

def get_disciplina_by_id(disciplina_id):
    """Retorna uma disciplina pelo ID"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM disciplinas WHERE id = ?', (disciplina_id,))
        row = cursor.fetchone()
        return dict(row) if row else None

def update_disciplina(disciplina_id, nome):
    """Atualiza uma disciplina"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        try:
            cursor.execute('UPDATE disciplinas SET nome = ? WHERE id = ?', (nome, disciplina_id))
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.IntegrityError:
            return False

def delete_disciplina(disciplina_id):
    """Deleta uma disciplina"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM disciplinas WHERE id = ?', (disciplina_id,))
        conn.commit()
        return cursor.rowcount > 0

# Funções para Turmas
def get_all_turmas():
    """Retorna todas as turmas"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM turmas ORDER BY nome')
        return [dict(row) for row in cursor.fetchall()]

def add_turma(nome, turno, tipo_ensino):
    """Adiciona uma nova turma"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        try:
            cursor.execute(
                'INSERT INTO turmas (nome, turno, tipo_ensino) VALUES (?, ?, ?)', 
                (nome, turno, tipo_ensino)
            )
            conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            return None

def get_turma_by_id(turma_id):
    """Retorna uma turma pelo ID"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM turmas WHERE id = ?', (turma_id,))
        row = cursor.fetchone()
        return dict(row) if row else None

def update_turma(turma_id, nome, turno, tipo_ensino):
    """Atualiza uma turma"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        try:
            cursor.execute(
                'UPDATE turmas SET nome = ?, turno = ?, tipo_ensino = ? WHERE id = ?',
                (nome, turno, tipo_ensino, turma_id)
            )
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.IntegrityError:
            return False

def delete_turma(turma_id):
    """Deleta uma turma"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM turmas WHERE id = ?', (turma_id,))
        conn.commit()
        return cursor.rowcount > 0

def get_turmas_by_turno(turno):
    """Retorna turmas de um turno específico"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM turmas WHERE turno = ? ORDER BY nome', (turno,))
        return [dict(row) for row in cursor.fetchall()]

# Funções para Associações
def get_all_associacoes():
    """Retorna todas as associações com dados relacionados"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            SELECT a.*, p.nome as professor_nome, d.nome as disciplina_nome, t.nome as turma_nome
            FROM associacoes a
            JOIN professores p ON a.professor_id = p.id
            JOIN disciplinas d ON a.disciplina_id = d.id
            JOIN turmas t ON a.turma_id = t.id
            ORDER BY p.nome, d.nome, t.nome
        ''')
        return [dict(row) for row in cursor.fetchall()]

def add_associacao(professor_id, disciplina_id, turma_id, aulas_semanais, aulas_duplas=False, aulas_triplas=False):
    """Adiciona uma nova associação"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO associacoes 
            (professor_id, disciplina_id, turma_id, aulas_semanais, aulas_duplas, aulas_triplas)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (professor_id, disciplina_id, turma_id, aulas_semanais, aulas_duplas, aulas_triplas))
        conn.commit()
        return cursor.lastrowid

def get_associacao_by_id(associacao_id):
    """Retorna uma associação pelo ID"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM associacoes WHERE id = ?', (associacao_id,))
        row = cursor.fetchone()
        return dict(row) if row else None

def update_associacao(associacao_id, professor_id, disciplina_id, turma_id, aulas_semanais, aulas_duplas=False, aulas_triplas=False):
    """Atualiza uma associação"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE associacoes 
            SET professor_id = ?, disciplina_id = ?, turma_id = ?, 
                aulas_semanais = ?, aulas_duplas = ?, aulas_triplas = ?
            WHERE id = ?
        ''', (professor_id, disciplina_id, turma_id, aulas_semanais, aulas_duplas, aulas_triplas, associacao_id))
        conn.commit()
        return cursor.rowcount > 0

def delete_associacao(associacao_id):
    """Deleta uma associação"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM associacoes WHERE id = ?', (associacao_id,))
        conn.commit()
        return cursor.rowcount > 0

def delete_associacoes_bulk(ids):
    """Deleta múltiplas associações"""
    if not ids:
        return 0
    
    with get_db_connection() as conn:
        cursor = conn.cursor()
        placeholders = ','.join('?' * len(ids))
        cursor.execute(f'DELETE FROM associacoes WHERE id IN ({placeholders})', ids)
        conn.commit()
        return cursor.rowcount

def get_associacoes_by_turno(turno):
    """Retorna associações de um turno específico"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            SELECT a.*, p.nome as professor_nome, d.nome as disciplina_nome, t.nome as turma_nome
            FROM associacoes a
            JOIN professores p ON a.professor_id = p.id
            JOIN disciplinas d ON a.disciplina_id = d.id
            JOIN turmas t ON a.turma_id = t.id
            WHERE t.turno = ?
            ORDER BY p.nome, d.nome, t.nome
        ''', (turno,))
        return [dict(row) for row in cursor.fetchall()]

# Funções para Restrições
def get_all_restricoes():
    """Retorna todas as restrições organizadas por professor e turno"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM restricoes')
        rows = cursor.fetchall()
        
        restricoes_dict = {}
        for row in rows:
            professor_id = str(row['professor_id'])
            turno = row['turno']
            restricoes_json = json.loads(row['restricoes_json'])
            
            if professor_id not in restricoes_dict:
                restricoes_dict[professor_id] = {}
            
            restricoes_dict[professor_id][turno] = restricoes_json
        
        return restricoes_dict

def save_restricoes(professor_id, turno, restricoes):
    """Salva restrições de um professor para um turno"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        restricoes_json = json.dumps(restricoes)
        cursor.execute('''
            INSERT OR REPLACE INTO restricoes (professor_id, turno, restricoes_json)
            VALUES (?, ?, ?)
        ''', (professor_id, turno, restricoes_json))
        conn.commit()

def get_restricoes_professor_turno(professor_id, turno):
    """Retorna restrições de um professor para um turno específico"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            'SELECT restricoes_json FROM restricoes WHERE professor_id = ? AND turno = ?',
            (professor_id, turno)
        )
        row = cursor.fetchone()
        return json.loads(row['restricoes_json']) if row else {}

# Funções para Grades Geradas
def save_grade_gerada(turno, grade):
    """Salva uma grade gerada"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        grade_json = json.dumps(grade)
        cursor.execute('''
            INSERT OR REPLACE INTO grades_geradas (turno, grade_json)
            VALUES (?, ?)
        ''', (turno, grade_json))
        conn.commit()

def get_grade_gerada(turno):
    """Retorna uma grade gerada para um turno"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT grade_json FROM grades_geradas WHERE turno = ?', (turno,))
        row = cursor.fetchone()
        return json.loads(row['grade_json']) if row else None

def get_all_grades_geradas():
    """Retorna todas as grades geradas"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM grades_geradas')
        rows = cursor.fetchall()
        
        grades = {}
        for row in rows:
            grades[row['turno']] = json.loads(row['grade_json'])
        
        return grades

# Inicializar banco na importação
if __name__ == "__main__":
    init_database()
    print("Banco de dados inicializado com sucesso!")
