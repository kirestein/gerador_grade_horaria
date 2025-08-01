# 🌅🌆 Sistema de Turnos Separados - NOVA VERSÃO

## 🎯 O que mudou?

O sistema agora suporta **turnos separados** com horários específicos para manhã e tarde, exatamente como solicitado!

## ⏰ Configuração dos Horários

### 🌅 Turno da Manhã (07:20 - 13:30)
- **1ª aula:** 07:20 - 08:10
- **2ª aula:** 08:10 - 09:00  
- **3ª aula:** 09:00 - 09:50
- **🍎 Intervalo:** 09:50 - 10:10 (20 minutos)
- **4ª aula:** 10:10 - 11:00
- **5ª aula:** 11:00 - 11:50
- **6ª aula:** 11:50 - 12:40 (Fundamental II)
- **7ª aula:** 12:40 - 13:30 (Ensino Médio)

### 🌆 Turno da Tarde (13:20 - 18:40)
- **1ª aula:** 13:20 - 14:10
- **2ª aula:** 14:10 - 15:00
- **3ª aula:** 15:00 - 15:50
- **🍎 Intervalo:** 15:50 - 16:10 (20 minutos)
- **4ª aula:** 16:10 - 17:00
- **5ª aula:** 17:00 - 17:50
- **6ª aula:** 17:50 - 18:40

## 🚀 Como usar o novo sistema:

### 1. **Execute a nova versão**
```bash
cd /home/kir3/sistema-grade-horarios
python3 app_turnos.py
```

### 2. **Acesse**: http://localhost:5000

### 3. **Cadastre turmas com turnos**
- Vá em **Cadastro**
- Ao criar turmas, selecione:
  - **Turno**: Manhã ou Tarde
  - **Tipo de Ensino**: Fundamental II ou Ensino Médio

### 4. **Crie associações por turno**
- Selecione múltiplas turmas do **mesmo turno**
- O sistema valida automaticamente

### 5. **Defina restrições por turno**
- Configure horários indisponíveis por professor
- Separado para manhã e tarde

### 6. **Gere grades independentes**
- Gere grade da manhã separadamente
- Gere grade da tarde separadamente

## 🎨 Funcionalidades Implementadas

### ✅ **Turnos Separados**
- Manhã e tarde funcionam independentemente
- Horários específicos para cada turno
- Intervalos automáticos respeitados

### ✅ **Tipos de Ensino**
- Fundamental II (até 6ª aula na manhã)
- Ensino Médio (até 7ª aula na manhã)
- Configuração automática por turma

### ✅ **Interface Atualizada**
- Badges coloridos para identificar turnos
- Filtros por turno nas associações
- Visualização clara de manhã/tarde

### ✅ **Validações Inteligentes**
- Não permite misturar turnos nas associações
- Valida dados por turno antes de gerar grade
- Restrições específicas por turno

### ✅ **Relatórios Separados**
- PDFs identificam claramente o turno
- Horários corretos para cada turno
- Exportação individual por turno

## 📁 Arquivos do Sistema de Turnos

### 🆕 **Novos arquivos criados:**
- `app_turnos.py` - Aplicação principal com turnos
- `templates/base_turnos.html` - Template base
- `templates/index_turnos.html` - Página inicial
- `templates/cadastro_turnos.html` - Cadastro com turnos
- `static/js/main_turnos.js` - JavaScript principal
- `static/js/cadastro_turnos.js` - JavaScript do cadastro

### 📋 **Arquivos de documentação:**
- `SISTEMA_TURNOS.md` - Este arquivo
- `COMPARACAO_VERSOES.md` - Comparação entre versões

## 🔄 Diferenças da Versão Anterior

| Aspecto | Versão Anterior | Nova Versão (Turnos) |
|---------|----------------|----------------------|
| **Horários** | Fixos únicos | Separados por turno |
| **Turmas** | Sem turno | Com turno e tipo de ensino |
| **Geração** | Uma grade única | Grades independentes |
| **Restrições** | Globais | Por professor e turno |
| **Relatórios** | Genéricos | Específicos por turno |

## 🧪 Exemplo de Uso Completo

### **Passo 1: Cadastrar Turmas**
```
6º A - Manhã - Fundamental II
6º B - Manhã - Fundamental II  
7º A - Tarde - Fundamental II
1º EM - Manhã - Ensino Médio
2º EM - Tarde - Ensino Médio
```

### **Passo 2: Criar Associações**
```
Prof. Maria - Matemática - [6º A, 6º B] (Manhã)
Prof. João - História - [7º A] (Tarde)
Prof. Ana - Física - [1º EM, 2º EM] (Manhã e Tarde separadas)
```

### **Passo 3: Definir Restrições**
```
Prof. Maria:
- Manhã: Não disponível nas sextas após 4ª aula
- Tarde: Não trabalha

Prof. João:
- Manhã: Não trabalha  
- Tarde: Disponível todos os horários
```

### **Passo 4: Gerar Grades**
```
1. Gerar Grade da Manhã (6º A, 6º B, 1º EM)
2. Gerar Grade da Tarde (7º A, 2º EM)
```

### **Passo 5: Visualizar e Exportar**
```
- PDF Prof. Maria (Manhã)
- PDF Prof. João (Tarde)  
- PDF Turma 6º A (Manhã)
- PDF Turma 7º A (Tarde)
```

## 🎯 Vantagens do Sistema de Turnos

### ⚡ **Flexibilidade**
- Horários reais da escola
- Fundamental II vs Ensino Médio
- Professores podem trabalhar em ambos os turnos

### 🎯 **Precisão**
- Intervalos automáticos
- Horários exatos
- Validações específicas

### 🔄 **Independência**
- Grades não se interferem
- Geração separada
- Modificações isoladas

### 📊 **Organização**
- Interface clara por turno
- Relatórios específicos
- Identificação visual

## 🚀 Para Testar Agora

1. **Execute o sistema de turnos:**
   ```bash
   cd /home/kir3/sistema-grade-horarios
   python3 app_turnos.py
   ```

2. **Acesse**: http://localhost:5000

3. **Siga o fluxo:**
   - Cadastro → Turmas com turnos
   - Associações → Por turno
   - Restrições → Por turno  
   - Gerar → Separadamente
   - Visualizar → Por turno

## 🎉 Resultado

Agora você tem um sistema **completamente separado por turnos** que atende exatamente aos requisitos:

- ✅ Manhã: 07:20 - 13:30 (Fund II até 12:40, EM até 13:30)
- ✅ Tarde: 13:20 - 18:40
- ✅ Intervalos: 09:50-10:10 (manhã) e 15:50-16:10 (tarde)
- ✅ Geração independente de grades
- ✅ Horários específicos respeitados

**🎓 Sistema de turnos implementado com sucesso!** 🌅🌆