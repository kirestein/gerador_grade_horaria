# 📋 API CRUD - Sistema de Grade de Horários

## 🎯 Endpoints CRUD Disponíveis

### 📚 **PROFESSORES**

#### **Listar Todos**
```http
GET /api/professores
```
**Resposta:**
```json
[
  {"id": 1, "nome": "Maria Silva"},
  {"id": 2, "nome": "João Santos"}
]
```

#### **Buscar por ID**
```http
GET /api/professores/{id}
```
**Resposta:**
```json
{"id": 1, "nome": "Maria Silva"}
```

#### **Criar Novo**
```http
POST /api/professores
Content-Type: application/json

{
  "nome": "Ana Costa"
}
```
**Resposta:**
```json
{"success": true}
```

#### **Editar**
```http
PUT /api/professores/{id}
Content-Type: application/json

{
  "nome": "Ana Costa Silva"
}
```
**Resposta:**
```json
{"success": true}
```

#### **Deletar**
```http
DELETE /api/professores/{id}
```
**Resposta:**
```json
{
  "success": true,
  "message": "Professor deletado com sucesso"
}
```

---

### 📖 **DISCIPLINAS**

#### **Listar Todas**
```http
GET /api/disciplinas
```

#### **Buscar por ID**
```http
GET /api/disciplinas/{id}
```

#### **Criar Nova**
```http
POST /api/disciplinas
Content-Type: application/json

{
  "nome": "Matemática"
}
```

#### **Editar**
```http
PUT /api/disciplinas/{id}
Content-Type: application/json

{
  "nome": "Matemática Avançada"
}
```

#### **Deletar**
```http
DELETE /api/disciplinas/{id}
```

---

### 👥 **TURMAS**

#### **Listar Todas**
```http
GET /api/turmas
```

#### **Buscar por ID**
```http
GET /api/turmas/{id}
```

#### **Criar Nova**
```http
POST /api/turmas
Content-Type: application/json

{
  "nome": "6º A",
  "turno": "manha",
  "tipo_ensino": "fundamental2"
}
```

**Valores permitidos:**
- `turno`: `"manha"` ou `"tarde"`
- `tipo_ensino`: `"fundamental2"` ou `"medio"`

#### **Editar**
```http
PUT /api/turmas/{id}
Content-Type: application/json

{
  "nome": "6º A - Matutino",
  "turno": "manha",
  "tipo_ensino": "fundamental2"
}
```

#### **Deletar**
```http
DELETE /api/turmas/{id}
```

---

### 🔗 **ASSOCIAÇÕES**

#### **Listar Todas (com dados relacionados)**
```http
GET /api/associacoes
```
**Resposta:**
```json
[
  {
    "id": 1,
    "professor_id": 1,
    "disciplina_id": 1,
    "turma_id": 1,
    "aulas_semanais": 5,
    "aulas_duplas": false,
    "aulas_triplas": false,
    "professor_nome": "Maria Silva",
    "disciplina_nome": "Matemática",
    "turma_nome": "6º A"
  }
]
```

#### **Buscar por ID**
```http
GET /api/associacoes/{id}
```

#### **Criar Nova**
```http
POST /api/associacoes
Content-Type: application/json

{
  "professor_id": 1,
  "disciplina_id": 1,
  "turma_id": 1,
  "aulas_semanais": 5,
  "aulas_duplas": false,
  "aulas_triplas": false
}
```

#### **Editar**
```http
PUT /api/associacoes/{id}
Content-Type: application/json

{
  "professor_id": 1,
  "disciplina_id": 1,
  "turma_id": 1,
  "aulas_semanais": 4,
  "aulas_duplas": true,
  "aulas_triplas": false
}
```

#### **Deletar**
```http
DELETE /api/associacoes/{id}
```

#### **Deletar Múltiplas**
```http
POST /api/associacoes/bulk-delete
Content-Type: application/json

{
  "ids": [1, 2, 3]
}
```

---

## 🧪 **Exemplos com CURL**

### **Fluxo Completo:**

```bash
# 1. Criar Professor
curl -X POST http://localhost:5000/api/professores \
  -H "Content-Type: application/json" \
  -d '{"nome": "Maria Silva"}'

# 2. Criar Disciplina
curl -X POST http://localhost:5000/api/disciplinas \
  -H "Content-Type: application/json" \
  -d '{"nome": "Matemática"}'

# 3. Criar Turma
curl -X POST http://localhost:5000/api/turmas \
  -H "Content-Type: application/json" \
  -d '{"nome": "6º A", "turno": "manha", "tipo_ensino": "fundamental2"}'

# 4. Criar Associação
curl -X POST http://localhost:5000/api/associacoes \
  -H "Content-Type: application/json" \
  -d '{
    "professor_id": 1,
    "disciplina_id": 1,
    "turma_id": 1,
    "aulas_semanais": 5,
    "aulas_duplas": false,
    "aulas_triplas": false
  }'

# 5. Editar Professor
curl -X PUT http://localhost:5000/api/professores/1 \
  -H "Content-Type: application/json" \
  -d '{"nome": "Maria Silva Santos"}'

# 6. Deletar Professor
curl -X DELETE http://localhost:5000/api/professores/1
```

---

## ⚠️ **Códigos de Erro**

### **400 - Bad Request**
- Dados obrigatórios faltando
- Nome já existe (para professores/disciplinas/turmas)

### **404 - Not Found**
- Registro não encontrado

### **Exemplos de Erro:**
```json
{
  "success": false,
  "error": "Nome é obrigatório"
}
```

```json
{
  "success": false,
  "error": "Professor não encontrado"
}
```

---

## 🔄 **Regras de Integridade**

### **Antes de Deletar:**
⚠️ **Importante**: Certifique-se de que não há dependências!

- **Professor**: Verifique se não há associações
- **Disciplina**: Verifique se não há associações  
- **Turma**: Verifique se não há associações

### **Restrições do Banco:**
- Nomes de professores, disciplinas e turmas devem ser únicos
- Associações devem referenciar registros existentes

---

## 📱 **Interface Web**

O sistema também fornece interface web completa em:
- **Cadastro**: `http://localhost:5000/cadastro`
- **Restrições**: `http://localhost:5000/restricoes`
- **Gerar Grade**: `http://localhost:5000/gerar-grade`
- **Visualizar**: `http://localhost:5000/visualizar-grade`

✅ **CRUD completo implementado e testado!** 🎉
