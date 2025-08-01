# 📚 Guia de Setup do Banco de Dados - Sistema de Grade de Horários

## 🚀 Como Iniciar o Sistema

### 1. **Pré-requisitos**
```bash
# Certifique-se de ter Python 3.7+ instalado
python3 --version

# Instale as dependências
pip install -r requirements.txt
```

### 2. **Configuração do Banco de Dados**

#### **Primeira execução (Criar banco):**
```bash
# Inicializar o banco de dados SQLite
python3 database.py
```
✅ Isso criará o arquivo `escola_turnos.db` com todas as tabelas necessárias.

#### **Verificar se o banco foi criado:**
```bash
ls -la *.db
# Deve mostrar: escola_turnos.db
```

### 3. **Iniciar o Servidor**
```bash
# Iniciar o servidor Flask
python3 app_turnos.py
```
🌐 O sistema estará disponível em: `http://localhost:5000`

### 4. **Popular com Dados de Exemplo (Opcional)**
```bash
# Com o servidor rodando em outro terminal:
python3 dados_exemplo.py
```

---

## 🗄️ Estrutura do Banco de Dados

### **Tabelas Criadas:**

1. **`professores`**
   - `id` (INTEGER PRIMARY KEY)
   - `nome` (TEXT UNIQUE)

2. **`disciplinas`**
   - `id` (INTEGER PRIMARY KEY)
   - `nome` (TEXT UNIQUE)

3. **`turmas`**
   - `id` (INTEGER PRIMARY KEY)
   - `nome` (TEXT UNIQUE)
   - `turno` (TEXT: 'manha' ou 'tarde')
   - `tipo_ensino` (TEXT: 'fundamental2' ou 'medio')

4. **`associacoes`**
   - `id` (INTEGER PRIMARY KEY)
   - `professor_id` (FOREIGN KEY)
   - `disciplina_id` (FOREIGN KEY)
   - `turma_id` (FOREIGN KEY)
   - `aulas_semanais` (INTEGER)
   - `aulas_duplas` (BOOLEAN)
   - `aulas_triplas` (BOOLEAN)

5. **`restricoes`**
   - `id` (INTEGER PRIMARY KEY)
   - `professor_id` (FOREIGN KEY)
   - `turno` (TEXT)
   - `restricoes_json` (TEXT - JSON das restrições)

6. **`grades_geradas`**
   - `id` (INTEGER PRIMARY KEY)
   - `turno` (TEXT UNIQUE)
   - `grade_json` (TEXT - JSON da grade)
   - `data_geracao` (DATETIME)

---

## 📋 CRUD - Operações Disponíveis

### **📚 Professores**
- ✅ **Criar**: `POST /api/professores`
- ✅ **Listar**: `GET /api/professores`
- ✅ **Buscar**: `GET /api/professores/{id}`
- ✅ **Editar**: `PUT /api/professores/{id}`
- ✅ **Deletar**: `DELETE /api/professores/{id}`

### **📖 Disciplinas**
- ✅ **Criar**: `POST /api/disciplinas`
- ✅ **Listar**: `GET /api/disciplinas`
- ✅ **Buscar**: `GET /api/disciplinas/{id}`
- ✅ **Editar**: `PUT /api/disciplinas/{id}`
- ✅ **Deletar**: `DELETE /api/disciplinas/{id}`

### **👥 Turmas**
- ✅ **Criar**: `POST /api/turmas`
- ✅ **Listar**: `GET /api/turmas`
- ✅ **Buscar**: `GET /api/turmas/{id}`
- ✅ **Editar**: `PUT /api/turmas/{id}`
- ✅ **Deletar**: `DELETE /api/turmas/{id}`

### **🔗 Associações**
- ✅ **Criar**: `POST /api/associacoes`
- ✅ **Listar**: `GET /api/associacoes`
- ✅ **Buscar**: `GET /api/associacoes/{id}`
- ✅ **Editar**: `PUT /api/associacoes/{id}`
- ✅ **Deletar**: `DELETE /api/associacoes/{id}`
- ✅ **Deletar múltiplas**: `POST /api/associacoes/bulk-delete`

---

## 🧪 Testando as APIs

### **Exemplos com CURL:**

#### **Criar Professor:**
```bash
curl -X POST http://localhost:5000/api/professores \
  -H "Content-Type: application/json" \
  -d '{"nome": "Maria Silva"}'
```

#### **Listar Professores:**
```bash
curl -X GET http://localhost:5000/api/professores
```

#### **Editar Professor:**
```bash
curl -X PUT http://localhost:5000/api/professores/1 \
  -H "Content-Type: application/json" \
  -d '{"nome": "Maria Silva Santos"}'
```

#### **Deletar Professor:**
```bash
curl -X DELETE http://localhost:5000/api/professores/1
```

---

## ⚠️ Importantes

### **Backup do Banco:**
```bash
# Fazer backup
cp escola_turnos.db backup_escola_turnos_$(date +%Y%m%d).db
```

### **Resetar Banco (CUIDADO - Apaga tudo!):**
```bash
rm escola_turnos.db
python3 database.py
```

### **Arquivos Ignorados pelo Git:**
- `escola_turnos.db` - Banco de dados
- `__pycache__/` - Cache Python
- `*.log` - Logs do sistema
- `.env` - Variáveis de ambiente

---

## 🐛 Solução de Problemas

### **Erro: "Database is locked"**
```bash
# Parar o servidor
# Aguardar alguns segundos
# Reiniciar o servidor
```

### **Erro: "Table doesn't exist"**
```bash
# Recriar o banco
python3 database.py
```

### **Erro: "Port 5000 is in use"**
```bash
# Matar processo na porta 5000
kill -9 $(lsof -ti:5000)
# Ou usar outra porta no app_turnos.py
```

---

## 📱 Interface Web

Após iniciar o servidor, acesse:

- **🏠 Página Inicial**: `http://localhost:5000/`
- **➕ Cadastro**: `http://localhost:5000/cadastro`
- **🚫 Restrições**: `http://localhost:5000/restricoes`
- **⚙️ Gerar Grade**: `http://localhost:5000/gerar-grade`
- **👁️ Visualizar Grade**: `http://localhost:5000/visualizar-grade`

---

## 🎯 Fluxo Recomendado

1. **Cadastrar Professores** (Página de Cadastro)
2. **Cadastrar Disciplinas** (Página de Cadastro)
3. **Cadastrar Turmas** (Página de Cadastro)
4. **Criar Associações** (Página de Cadastro)
5. **Definir Restrições** (Página de Restrições)
6. **Gerar Grade** (Página de Gerar Grade)
7. **Visualizar/Exportar** (Página de Visualizar Grade)

✅ **Sistema pronto para uso!** 🎉
