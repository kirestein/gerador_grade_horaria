# 📚 Sistema de Grade de Horários Escolares

## 🎯 Visão Geral

Sistema web avançado para geração automática de grades de horários escolares, desenvolvido em Flask com algoritmo inteligente de resolução de conflitos e regras pedagógicas específicas.

## ✨ Características Principais

### 🧠 Algoritmo Inteligente
- **Sistema de Duas Fases**: Primeiro tenta alocar apenas nos períodos obrigatórios (0-4), depois permite 6ª aula conforme regras
- **Backtracking Avançado**: Detecta e resolve conflitos automaticamente
- **Controle de Performance**: Limite de tentativas e timeouts para evitar loops infinitos
- **Priorização**: Aulas mais longas (triplas > duplas > simples) têm prioridade na alocação

### 📏 Regras Pedagógicas por Ano Escolar

#### 6ª Aula (Período 5) - Limites por Ano:
- **6º ano**: 0 sextas aulas (NENHUMA permitida - período de adaptação)
- **7º ano**: máximo 1 sexta aula por semana
- **8º ano**: máximo 2 sextas aulas por semana
- **9º ano**: até 5 sextas aulas por semana (todos os dias)

### 📊 Funcionalidades Completas
- ✅ Cadastro de professores, disciplinas e turmas
- ✅ Configuração de associações professor-disciplina-turma
- ✅ Sistema de restrições por professor (horários indisponíveis)
- ✅ Geração automática de grades com resolução de conflitos
- ✅ Exportação profissional em PDF (individual, lote e consolidado)
- ✅ Visualização interativa das grades
- ✅ Estatísticas detalhadas de utilização

## 🏗️ Arquitetura do Sistema

### Backend (Flask)
```
app_turnos.py
├── Rotas Web (/cadastro, /gerar-grade, /visualizar, etc.)
├── API REST (/api/*)
├── Algoritmo de Geração de Grade
├── Sistema de PDF (ReportLab)
└── Camada de Dados (SQLite)
```

### Frontend (JavaScript + Bootstrap)
```
static/js/
├── main_turnos.js           # Navegação principal
├── cadastro_turnos.js       # Formulários de cadastro
├── gerar_grade_turnos.js    # Interface de geração
├── visualizar_grade_turnos.js # Visualização e PDFs
└── restricoes_turnos.js     # Configuração de restrições
```

### Templates (Jinja2)
```
templates/
├── base_turnos.html         # Layout base
├── index_turnos.html        # Página inicial
├── cadastro_turnos.html     # Formulários
├── gerar_grade_turnos.html  # Geração de grades
├── visualizar_grade_turnos.html # Visualização
└── restricoes_turnos.html   # Restrições
```

## 🔧 Algoritmo de Geração de Grade

### Fase 1: Alocação Obrigatória (Períodos 0-4)
```python
def gerar_grade_horarios(turno):
    """
    1. Inicializa grade vazia
    2. Cria lista de aulas pendentes (triplas > duplas > simples)
    3. Tenta alocar nos períodos 0-4 apenas
    4. Se não conseguir, vai para Fase 2
    """
```

### Fase 2: Alocação com 6ªs Aulas (Período 5)
```python
def pode_alocar_aula_com_prioridade():
    """
    1. Verifica regras específicas por ano escolar
    2. Conta 6ªs aulas já alocadas
    3. Permite alocação se dentro do limite
    4. Mantém restrições mesmo no modo relaxado
    """
```

### Sistema de Backtracking
```python
def desalocar_aula():
    """
    1. Remove aula conflitante da grade
    2. Libera espaços para nova tentativa
    3. Permite explorar combinações alternativas
    """
```

## 📊 Regras de Negócio Implementadas

### 1. Limites de 6ªs Aulas
```python
def get_limite_sextas_aulas_por_ano(ano_turma):
    """
    Retorna limites específicos:
    - 6º ano: 0 (período de adaptação)
    - 7º ano: 1 (introdução gradual)
    - 8º ano: 2 (preparação)
    - 9º ano: 5 (preparação para ensino médio)
    """
```

### 2. Detecção de Ano Escolar
```python
def get_ano_turma(nome_turma):
    """
    Identifica ano a partir do nome:
    - "6º A", "6° B", "6 ano C" → 6
    - "7º A", "7° B", "7 ano C" → 7
    - etc.
    """
```

### 3. Validação em Tempo Real
```python
def contar_sextas_aulas_turma(grade, turma_id, turno):
    """
    Conta 6ªs aulas já alocadas para verificar
    se ainda pode alocar mais conforme limite do ano
    """
```

## 📄 Sistema de PDFs

### Características dos PDFs
- **Layout Compacto**: Otimizado para A4, máximo aproveitamento de espaço
- **Informações Pedagógicas**: Mostra regras de 6ªs aulas específicas
- **Estatísticas**: Total de aulas, disciplinas, turmas por documento
- **Estilo Profissional**: Cores institucionais, formatação clara

### Tipos de PDF Disponíveis
1. **Individual Professor**: Grade personalizada com disciplinas e turmas
2. **Individual Turma**: Grade com regras específicas do ano escolar
3. **Lote Professores**: Todos os professores em um arquivo
4. **Lote Turmas**: Todas as turmas em um arquivo
5. **Consolidado**: Visão geral completa do turno

## 🚀 Melhorias Implementadas

### v2.0 - Sistema de Regras Pedagógicas
- ✅ Implementação de limites específicos por ano escolar
- ✅ Algoritmo de duas fases para otimização
- ✅ Controle inteligente de 6ªs aulas
- ✅ PDFs com informações pedagógicas

### v1.9 - Sistema de PDFs Profissionais
- ✅ Redesign completo dos PDFs
- ✅ Layout compacto e otimizado
- ✅ Múltiplos formatos de exportação
- ✅ Downloads garantidos via fetch API

### v1.8 - Algoritmo de Backtracking
- ✅ Resolução automática de conflitos
- ✅ Sistema de tentativas múltiplas
- ✅ Controle de performance e timeouts
- ✅ Diagnósticos detalhados de erros

## 🔄 Fluxo de Uso

1. **Configuração Inicial**
   - Cadastrar professores
   - Cadastrar disciplinas
   - Cadastrar turmas por turno

2. **Associações**
   - Definir professor-disciplina-turma
   - Configurar quantidade de aulas semanais
   - Definir aulas duplas/triplas

3. **Restrições (Opcional)**
   - Configurar horários indisponíveis por professor

4. **Geração**
   - Selecionar turno
   - Executar geração automática
   - Aguardar resolução de conflitos

5. **Visualização e Exportação**
   - Visualizar grades geradas
   - Exportar PDFs individuais ou em lote
   - Análise de estatísticas

## 🧪 Testes e Validação

O sistema foi testado com:
- ✅ Múltiplas configurações de turmas
- ✅ Diferentes combinações de professores e disciplinas
- ✅ Cenários de conflito complexos
- ✅ Limites extremos de alocação
- ✅ Validação das regras pedagógicas

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python Flask 3.0+
- **Frontend**: JavaScript ES6, Bootstrap 5
- **Banco de Dados**: SQLite com SQL puro
- **PDFs**: ReportLab com layouts customizados
- **Algoritmos**: Backtracking, Constraint Satisfaction

## 📈 Performance

- **Geração de Grade**: < 10 segundos para turno completo
- **Resolução de Conflitos**: Máximo 6 tentativas com timeout
- **PDFs**: Geração instantânea, download garantido
- **Interface**: Responsiva e otimizada para desktop/mobile

---

## 👨‍💻 Desenvolvedor

Sistema desenvolvido com foco em robustez, performance e usabilidade pedagógica.
**Data da última atualização**: Agosto 2025
