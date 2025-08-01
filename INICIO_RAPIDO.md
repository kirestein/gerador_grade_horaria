# 🚀 Início Rápido - Sistema de Grade de Horários

## ⚡ Execução Imediata

### ⚠️ PRIMEIRO: Instalar Dependências

#### Opção A: Script Automático (Recomendado)
```bash
cd /home/kir3/sistema-grade-horarios
python3 instalar_dependencias.py
```

#### Opção B: Instalação Manual
```bash
cd /home/kir3/sistema-grade-horarios
pip3 install --user Flask==2.3.3 reportlab==4.0.4
```

#### Opção C: Script Shell
```bash
cd /home/kir3/sistema-grade-horarios
chmod +x instalar.sh
./instalar.sh
```

### 🚀 Após Instalar as Dependências:

#### Opção 1: Demonstração Completa (Recomendado)
```bash
cd /home/kir3/sistema-grade-horarios
python3 demo.py
```
Escolha a opção **1** para uma demonstração completa com dados de exemplo.

#### Opção 2: Inicialização Simples
```bash
cd /home/kir3/sistema-grade-horarios
python3 run.py
```

#### Opção 3: Execução Direta
```bash
cd /home/kir3/sistema-grade-horarios
python3 app.py
```

## 🌐 Acesso ao Sistema
Após iniciar, acesse: **http://localhost:5000**

## 📊 Dados de Exemplo
Para carregar dados de teste automaticamente:
```bash
# Em outro terminal, com o servidor rodando:
python dados_exemplo.py
```

## 🧪 Testes
Para verificar se tudo está funcionando:
```bash
python test_sistema.py
```

## 📋 Fluxo de Uso

### 1. Cadastro (http://localhost:5000/cadastro)
- ➕ Adicione professores
- ➕ Adicione disciplinas  
- ➕ Adicione turmas
- 🔗 Crie associações professor-disciplina-turma

### 2. Restrições (http://localhost:5000/restricoes)
- 👨‍🏫 Selecione um professor
- 🚫 Marque horários indisponíveis
- 💾 Salve as restrições

### 3. Gerar Grade (http://localhost:5000/gerar-grade)
- ✅ Verifique se todos os dados estão cadastrados
- 🧠 Execute o algoritmo de geração
- ⏳ Aguarde o processamento

### 4. Visualizar (http://localhost:5000/visualizar-grade)
- 👁️ Visualize grades por professor ou turma
- 📄 Exporte relatórios em PDF
- 📦 Use exportação em lote para todos

## 🛠️ Requisitos
- Python 3.7+
- Flask
- ReportLab

Instalar dependências:
```bash
pip install -r requirements.txt
```

## ❓ Problemas Comuns

### ❌ "No module named 'flask'"
```bash
# Solução rápida:
cd /home/kir3/sistema-grade-horarios
python3 instalar_dependencias.py

# Ou manualmente:
pip3 install --user Flask==2.3.3 reportlab==4.0.4
```

### 🚫 Porta 5000 ocupada
```bash
# Use uma porta diferente
python3 -c "from app import app; app.run(port=8080)"
```

### 🔒 Erro de permissão
```bash
chmod +x *.py *.sh
```

### 🐍 Comando python não encontrado
```bash
# Use python3 em vez de python
python3 app.py
```

### 📋 Para diagnóstico completo:
```bash
# Veja o arquivo SOLUCAO_PROBLEMAS.md
cat SOLUCAO_PROBLEMAS.md
```

## 📞 Funcionalidades Principais

✅ **Cadastro Completo**
- Professores, disciplinas, turmas
- Associações com configurações

✅ **Restrições Flexíveis**  
- Horários indisponíveis por professor
- Aulas duplas e triplas

✅ **Algoritmo Inteligente**
- Evita conflitos de professor/turma
- Respeita disponibilidade
- Limita aulas diárias

✅ **Relatórios Profissionais**
- PDFs por professor
- PDFs por turma
- Exportação em lote

## 🎯 Próximos Passos
1. Execute a demonstração
2. Explore a interface web
3. Cadastre seus próprios dados
4. Gere suas grades personalizadas
5. Exporte os relatórios

---
**💡 Dica**: Use a demonstração completa primeiro para entender todas as funcionalidades!