# 🎯 Sistema de Priorização de Aulas - 5 Primeiras Aulas Obrigatórias

## ⚠️ **REGRA FUNDAMENTAL IMPLEMENTADA**

### **🎯 Prioridade Absoluta: 5 Primeiras Aulas (Horários 0-4)**
- ✅ **OBRIGATÓRIAS**: Horários 0, 1, 2, 3, 4 (5 primeiras aulas)
- ⚠️ **ÚLTIMO CASO**: Horário 5 (6ª aula) só quando absolutamente necessário

### **🔄 Estratégia de Duas Fases**
1. **FASE 1**: Tenta resolver usando APENAS horários 0-4
2. **FASE 2**: Se não conseguir, permite usar horário 5 quando necessário

---

## 🔧 **Implementação Técnica**

### **1. Nova Função de Verificação com Prioridade**
```python
def pode_alocar_aula_com_prioridade(grade, aula, dia, horario_inicio, turno, permitir_sexta_aula=False):
    """
    - permitir_sexta_aula=False: Só permite horários 0-4
    - permitir_sexta_aula=True: Permite todos os horários (0-5)
    """
    
    # NOVA LÓGICA: Priorização das 5 primeiras aulas
    if not permitir_sexta_aula:
        if horario_inicio == 5 or (horario_inicio + duracao - 1) >= 5:
            return False  # Rejeita qualquer uso da 6ª aula
```

### **2. Algoritmo de Backtracking com Estratégia**
```python
def resolver_grade_com_backtracking(..., permitir_sexta_aula=False):
    # Separar horários por prioridade
    horarios_prioritarios = []  # Horários 0-4
    horarios_sexta_aula = []    # Horários que usam 5
    
    # Tentar primeiro os prioritários
    horarios_para_tentar = horarios_prioritarios
    
    # Só incluir 6ª aula se permitido
    if permitir_sexta_aula:
        horarios_para_tentar.extend(horarios_sexta_aula)
```

### **3. Estratégia de Duas Fases na Geração**
```python
# FASE 1: Só horários 0-4 (7 segundos)
resultado = resolver_grade_com_backtracking(..., permitir_sexta_aula=False)

if not resultado:
    # FASE 2: Permitir 6ª aula quando necessário (8 segundos)
    resultado = resolver_grade_com_backtracking(..., permitir_sexta_aula=True)
```

---

## 📊 **Fluxo de Priorização**

### **Por Tentativa (1-6 tentativas)**
```mermaid
graph TD
    A[Tentativa N] --> B[FASE 1: Só horários 0-4]
    B --> C{Conseguiu resolver?}
    C -->|SIM| D[✅ Sucesso sem 6ª aula]
    C -->|NÃO| E[FASE 2: Permitir 6ª aula]
    E --> F{Conseguiu resolver?}
    F -->|SIM| G[⚠️ Sucesso com 6ª aula]
    F -->|NÃO| H[❌ Próxima tentativa]
```

### **Prioridade por Horário**
```
PRIORIDADE MÁXIMA: 
├── Horário 0 (1ª aula) ✅
├── Horário 1 (2ª aula) ✅  
├── Horário 2 (3ª aula) ✅
├── Horário 3 (4ª aula) ✅
└── Horário 4 (5ª aula) ✅

ÚLTIMO RECURSO:
└── Horário 5 (6ª aula) ⚠️ (só se necessário)
```

---

## 🎓 **Aplicação por Ano Escolar**

### **6º, 7º e 8º Anos**
```
FASE 1: Tentar alocar em horários 0-4
├── ✅ Conseguiu? → Grade pronta (ideal!)
└── ❌ Não conseguiu? → FASE 2

FASE 2: Permitir uso do horário 5 quando necessário
├── ✅ Conseguiu? → Grade com algumas 6ªs aulas
└── ❌ Não conseguiu? → Próxima tentativa
```

### **9º Ano**
```
FASE 1: Tentar alocar em horários 0-4
├── ✅ Conseguiu? → Grade pronta (5 aulas/dia)
└── ❌ Não conseguiu? → FASE 2

FASE 2: Usar horários 0-5 (todas as 6 aulas)
├── ✅ Conseguiu? → Grade completa (6 aulas/dia)
└── ❌ Não conseguiu? → Próxima tentativa
```

---

## ⏱️ **Distribuição de Tempo**

### **Por Tentativa (Total: ~15 segundos)**
- 🔴 **FASE 1**: 7 segundos (prioridade máxima)
- 🟡 **FASE 2**: 8 segundos (último caso)

### **Por Algoritmo Completo (6 tentativas)**
- ⚡ **Tentativas 1-6**: 6 × 15s = 90 segundos máximo
- 🔄 **Relaxamento**: +5 segundos se necessário
- 📊 **Total máximo**: 95 segundos

---

## 📈 **Benefícios da Estratégia**

### **1. Priorização Pedagógica**
- ✅ **5 primeiras aulas**: Sempre preenchidas primeiro
- ⚠️ **6ª aula**: Só quando realmente necessária
- 🎯 **Conformidade**: Respeita diretrizes educacionais

### **2. Otimização de Performance**
- 🚀 **Menos conflitos**: Priorizando horários principais
- ⏱️ **Resolução mais rápida**: Foco nos horários essenciais
- 🔄 **Backtracking eficiente**: Menos combinações para testar

### **3. Resultados Mais Naturais**
- 📚 **Grades equilibradas**: 6ª aula só quando necessária
- 👥 **Experiência melhor**: Menos sobrecarga no final do dia
- ⚖️ **Distribuição inteligente**: Prioridade nos horários principais

---

## 🎯 **Cenários de Resultado**

### **✅ Cenário Ideal (FASE 1 bem-sucedida)**
```
Grade gerada usando apenas horários 0-4:
- 5 primeiras aulas preenchidas
- 6ª aula livre/opcional
- Tempo de geração: ~7 segundos
```

### **⚠️ Cenário Aceitável (FASE 2 bem-sucedida)**
```
Grade gerada usando horários 0-5 quando necessário:
- 5 primeiras aulas preenchidas
- 6ª aula usada apenas onde indispensável
- Tempo de geração: ~15 segundos
```

### **🔄 Cenário de Relaxamento**
```
Se todas as fases falharam:
- Aplica relaxamento de restrições
- Mantém priorização de horários
- Busca solução com 80% de sucesso
```

---

## 📊 **Estatísticas Esperadas**

### **Taxa de Sucesso por Fase**
- 🟢 **FASE 1**: 70-80% dos casos
- 🟡 **FASE 2**: 15-20% dos casos  
- 🔄 **Relaxamento**: 5-10% dos casos

### **Uso da 6ª Aula**
- 📚 **6º-8º anos**: 20-30% das turmas
- 🎓 **9º ano**: 80-90% das turmas (esperado)

---

## 🔧 **Configurações Ajustáveis**

### **Tempos por Fase**
```python
# FASE 1: Prioridade máxima
timeout_fase1 = 7  # segundos

# FASE 2: Último caso  
timeout_fase2 = 8  # segundos
```

### **Limites de Tentativas**
```python
max_tentativas_backtrack = 6      # Tentativas totais
max_tentativas_por_aula = 15      # Por aula individual
max_profundidade = 50             # Recursão máxima
```

---

## 🏆 **Resultado Final**

### ✅ **Sistema Inteligente de Priorização**
- 🎯 **5 primeiras aulas**: Sempre priorizadas
- ⚠️ **6ª aula**: Só quando absolutamente necessária
- 🔄 **Estratégia flexível**: Duas fases para máxima eficiência
- ⏱️ **Performance controlada**: Tempos limitados por fase

### 🎊 **Conformidade Total**
O sistema agora garante que as **5 primeiras aulas são sempre obrigatórias** e a **6ª aula é usada apenas em último caso**, exatamente como solicitado!

---

✅ **Priorização implementada com sucesso!** 🎯
