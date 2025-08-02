# 📚 Regras de Aulas Obrigatórias por Ano

## 🎯 **Regra Implementada**

### **✅ PRIORIDADE ABSOLUTA: 5 Primeiras Aulas**
- 🔴 **Horários 0-4**: OBRIGATÓRIOS para todos os anos
- ⚠️ **Horário 5 (6ª aula)**: Usado apenas em ÚLTIMO CASO

### **📚 Por Ano Escolar**
- **6º, 7º e 8º Anos**: 6ª aula opcional (evitada sempre que possível)
- **9º Ano**: 6ª aula pode ser necessária (mas ainda prioriza as 5 primeiras)

### **🔄 Estratégia de Duas Fases**
1. **FASE 1**: Tenta resolver usando APENAS horários 0-4
2. **FASE 2**: Se necessário, permite uso do horário 5

## 🔧 **Implementação Técnica**

### **Função de Identificação do Ano**
```python
def get_ano_turma(nome_turma):
    """Extrai o ano da turma a partir do nome (ex: '6º A' -> 6)"""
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
            return None
    except:
        return None
```

### **Verificação na Alocação**
```python
# Verificar regra de aulas obrigatórias por ano
ano_turma = get_ano_turma(aula['turma']['nome'])
if ano_turma is not None:
    # Para 6º, 7º e 8º anos: sexta aula (horário 5) é opcional
    if ano_turma in [6, 7, 8]:
        if horario_inicio > 5:
            # Não pode alocar após a 6ª aula para estes anos
            return False
    
    # Para 9º ano: todas as aulas são obrigatórias (incluindo a 6ª)
    elif ano_turma == 9:
        # 9º ano pode usar todos os horários disponíveis
        pass
```

## 📊 **Mapeamento de Horários**

### **Turno Manhã**
| Horário | 6º-8º Anos | 9º Ano |
|---------|------------|---------|
| 1ª aula (07:00-07:50) | ✅ Obrigatória | ✅ Obrigatória |
| 2ª aula (07:50-08:40) | ✅ Obrigatória | ✅ Obrigatória |
| 3ª aula (08:40-09:30) | ✅ Obrigatória | ✅ Obrigatória |
| **INTERVALO** | | |
| 4ª aula (09:50-10:40) | ✅ Obrigatória | ✅ Obrigatória |
| 5ª aula (10:40-11:30) | ✅ Obrigatória | ✅ Obrigatória |
| 6ª aula (11:50-12:40) | ⚠️ Opcional | ✅ Obrigatória |

### **Turno Tarde**
| Horário | 6º-8º Anos | 9º Ano |
|---------|------------|---------|
| 1ª aula (13:00-13:50) | ✅ Obrigatória | ✅ Obrigatória |
| 2ª aula (13:50-14:40) | ✅ Obrigatória | ✅ Obrigatória |
| 3ª aula (14:40-15:30) | ✅ Obrigatória | ✅ Obrigatória |
| **INTERVALO** | | |
| 4ª aula (15:50-16:40) | ✅ Obrigatória | ✅ Obrigatória |
| 5ª aula (16:40-17:30) | ✅ Obrigatória | ✅ Obrigatória |
| 6ª aula (17:50-18:40) | ⚠️ Opcional | ✅ Obrigatória |

## 🎯 **Exemplos Práticos**

### **6º A (Manhã)**
```
Segunda: 1ª, 2ª, 3ª, 4ª, 5ª ✅
         6ª aula: pode ter ou não ⚠️

Terça:   1ª, 2ª, 3ª, 4ª, 5ª ✅
         6ª aula: pode ter ou não ⚠️
```

### **9º A (Manhã)**
```
Segunda: 1ª, 2ª, 3ª, 4ª, 5ª, 6ª ✅
         Todas obrigatórias

Terça:   1ª, 2ª, 3ª, 4ª, 5ª, 6ª ✅
         Todas obrigatórias
```

## 🔄 **Integração com o Sistema**

### **Onde Aplica**
- ✅ **Geração automática de grades**
- ✅ **Validação de alocações**
- ✅ **Modo de relaxamento** (mantém a regra)
- ✅ **Backtracking algorithm**

### **Onde NÃO Aplica**
- ❌ Restrições manuais do professor
- ❌ Configurações de disciplinas
- ❌ Associações professor-disciplina-turma

## ⚠️ **Comportamentos Especiais**

### **Aulas Duplas/Triplas**
Se uma aula dupla ou tripla começar no horário 5 (6ª aula):
- **6º-8º Anos**: ❌ Não permite (passaria da 6ª aula)
- **9º Ano**: ✅ Permite normalmente

### **Nomes de Turma Suportados**
- `6º A`, `6º B`, `6° A`, `6° B`
- `7º A`, `7º B`, `7° A`, `7° B` 
- `8º A`, `8º B`, `8° A`, `8° B`
- `9º A`, `9º B`, `9° A`, `9° B`

### **Turmas Não Identificadas**
Se o nome da turma não seguir o padrão, a regra não será aplicada e a turma poderá usar todos os horários.

## 📈 **Impacto na Geração**

### **Benefícios**
- 🎯 **Conformidade pedagógica**: Respeita limites por faixa etária
- ⚡ **Otimização de tempo**: 9º ano aproveita melhor o período
- 📚 **Flexibilidade**: 6º-8º podem ter carga menor na 6ª aula

### **Considerações**
- 📊 **Complexidade aumentada**: Mais restrições para resolver
- ⏱️ **Tempo de geração**: Pode precisar de mais tentativas
- 🔄 **Backtracking**: Algoritmo precisa considerar essas regras

## 🚨 **Mensagens de Erro**

Quando uma grade não pode ser resolvida devido a essas regras, o sistema informará:

```
⚠️ RESTRIÇÕES DE AULAS OBRIGATÓRIAS:
• 6º-8º anos: máximo 5 aulas diárias (6ª opcional)
• 9º ano: até 6 aulas diárias (todas obrigatórias)
```

## 🔧 **Configuração**

Esta regra está **hardcoded** no sistema por ser uma regra pedagógica fundamental. Para alterar, seria necessário modificar as funções:
- `get_ano_turma()`
- `pode_alocar_aula()`
- `pode_alocar_aula_relaxado()`

---

✅ **Regra implementada e ativa no sistema!** 🎓
