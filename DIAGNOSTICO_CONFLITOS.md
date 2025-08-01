# 🩺 Sistema de Diagnóstico de Conflitos

## 🎯 **Objetivo**
Fornecer feedback detalhado sobre problemas na geração de grades, identificando exatamente quais disciplinas estão causando conflitos e sugerindo soluções específicas.

## 🔍 **Análise Automática de Problemas**

### **1. Detecção de Conflitos por Disciplina**
O sistema agora identifica:
- 📚 **Disciplina específica** que não consegue ser alocada
- 👨‍🏫 **Professor** responsável pela disciplina
- 🏫 **Turma** afetada
- ⏱️ **Tipo de aula** (simples, dupla, tripla)
- 🔢 **Quantidade de tentativas** realizadas

### **2. Análise de Motivos de Rejeição**
Para cada conflito, o sistema analisa:

#### **📅 Disponibilidade de Horários**
- Verifica se a turma tem slots consecutivos livres
- Identifica sobrecarga de horários

#### **👨‍🏫 Conflitos de Professor**
- Detecta professores com muitos conflitos simultaneos
- Analisa sobrecarga de professores

#### **🚫 Restrições de Disponibilidade**
- Conta restrições excessivas de professores
- Identifica horários muito restritivos

#### **📊 Sobrecarga Diária**
- Detecta dias com muitas aulas para mesmo professor/turma
- Identifica distribuição inadequada

## 💡 **Sugestões Inteligentes**

### **Sugestões Específicas por Problema**

#### **🔴 Muitas Restrições**
```
➤ Reduza as restrições do Prof. [Nome] no turno [manhã/tarde]
```

#### **⚡ Professor Sobrecarregado**
```
➤ Prof. [Nome] está sobrecarregado - distribua aulas para outros professores
```

#### **🔗 Problemas com Aulas Consecutivas**
```
➤ [Disciplina]: Considere usar aulas simples ao invés de duplas/triplas
```

#### **📈 Muitas Aulas Diárias**
```
➤ [Disciplina]: Reduza aulas semanais ou distribua em mais dias
```

### **Sugestões Gerais**
- Grade muito complexa
- Professores insuficientes
- Ajuste de intervalos

## 🖥️ **Interface Visual Melhorada**

### **Exibição de Erros**
```html
🔴 DISCIPLINAS COM CONFLITOS:
• Matemática (Prof. João) - Turma 6ºA - dupla
• Português (Prof. Maria) - Turma 7ºB - simples

💡 SUGESTÕES PARA RESOLVER:
• Reduza as restrições do Prof. João no turno manhã
• Considere usar aulas simples ao invés de duplas
• Distribua aulas para outros professores
```

### **Botões de Ação Rápida**
- 🚫 **Ajustar Restrições**: Link direto para página de restrições
- ✏️ **Editar Associações**: Link para modificar carga horária
- 🔄 **Tentar Novamente**: Regenerar após ajustes

## 📊 **Estatísticas de Problemas**

O sistema fornece métricas detalhadas:
- 📊 **Total de aulas não alocadas**
- 📚 **Disciplinas afetadas**
- 🔢 **Tentativas realizadas**
- ⏱️ **Tempo de processamento**

## 🔧 **Fluxo de Resolução**

```mermaid
graph TD
    A[Erro na Geração] --> B[Análise Automática]
    B --> C[Identificar Disciplinas Problemáticas]
    C --> D[Analisar Motivos de Rejeição]
    D --> E[Gerar Sugestões Específicas]
    E --> F[Exibir Interface com Soluções]
    F --> G[Usuário Aplica Correções]
    G --> H[Nova Tentativa de Geração]
```

## 🎯 **Exemplos de Casos Resolvidos**

### **Caso 1: Professor com Muitas Restrições**
```
🔴 Problema: Matemática (Prof. João) - não consegue ser alocada
💡 Solução: Reduza restrições do Prof. João no turno manhã
✅ Resultado: Grade gerada com sucesso
```

### **Caso 2: Aulas Duplas Impossíveis**
```
🔴 Problema: Física (Prof. Carlos) - aulas duplas não cabem
💡 Solução: Use aulas simples ao invés de duplas
✅ Resultado: Mais flexibilidade na alocação
```

### **Caso 3: Professor Sobrecarregado**
```
🔴 Problema: Português (Prof. Ana) - muitos conflitos
💡 Solução: Distribua aulas para outros professores
✅ Resultado: Carga horária equilibrada
```

## 🚀 **Benefícios do Sistema**

### **Para Coordenadores**
- 🎯 **Diagnóstico Preciso**: Sabe exatamente o que corrigir
- ⚡ **Correção Rápida**: Links diretos para ajustes
- 📊 **Visão Completa**: Estatísticas detalhadas

### **Para o Sistema**
- 🔄 **Aprendizado**: Melhoria contínua do algoritmo
- 📈 **Eficiência**: Menos tentativas desnecessárias
- 🎯 **Precisão**: Sugestões baseadas em análise real

## 📝 **Log de Diagnóstico**

O sistema registra:
```
[2025-08-01 14:30] ERRO: Matemática não alocada
[2025-08-01 14:30] MOTIVO: Prof. João - 15 restrições no turno manhã
[2025-08-01 14:30] SUGESTÃO: Reduzir restrições ou redistribuir aulas
[2025-08-01 14:30] AÇÃO: Usuário direcionado para página de restrições
```

## 🔮 **Próximas Melhorias**

- 🤖 **IA Sugestiva**: Sugestões automáticas de redistribuição
- 📱 **Notificações**: Alertas proativos sobre problemas
- 🎯 **Otimização**: Sugestões de melhorias preventivas
- 📊 **Relatórios**: Análise histórica de problemas

---

✅ **Sistema de diagnóstico inteligente implementado!** 🎉

Agora, quando há problemas na geração, você recebe informações precisas sobre o que está causando o conflito e como resolver! 🔧
