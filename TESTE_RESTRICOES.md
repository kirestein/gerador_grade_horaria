# 🔧 Teste de Restrições - Debug

## 🐛 Problema Identificado

O problema com os cliques nas restrições pode estar relacionado a:

1. **JavaScript não carregado** corretamente
2. **Eventos não sendo anexados** aos elementos
3. **CSS interferindo** nos cliques
4. **Dados dos turnos** não carregados

## 🧪 Como Testar

### **1. Abra o Console do Navegador**
- Pressione `F12` ou `Ctrl+Shift+I`
- Vá na aba "Console"

### **2. Execute o Sistema**
```bash
cd /home/kir3/sistema-grade-horarios
python3 app_turnos.py
```

### **3. Acesse Restrições**
- Vá para: http://localhost:5000/restricoes
- Selecione um professor e turno
- Clique em "Carregar Restrições"

### **4. Teste os Cliques**
- Clique nos quadrados da grade
- Verifique se aparecem mensagens no console:
  - `MouseDown no slot: X Y`
  - `Click no slot: X Y isDragging: false`
  - `ToggleSlot chamado, classes atuais: ...`

## 🔍 Verificações

### **Se não aparecer nada no console:**
1. **JavaScript não carregou** - Verifique se o arquivo existe
2. **Erro de JavaScript** - Procure erros vermelhos no console
3. **DataManager não inicializado** - Verifique se main_turnos.js carregou

### **Se aparecer no console mas não mudar visualmente:**
1. **Problema de CSS** - Classes não aplicadas corretamente
2. **Elementos não criados** - Problema na geração da tabela

### **Se aparecer erro de DataManager:**
1. **main_turnos.js não carregado** - Verificar ordem de carregamento
2. **API não respondendo** - Verificar se servidor está funcionando

## 🛠️ Soluções Implementadas

### **1. Horários Hardcoded**
- Removida dependência de `DataManager.data.turnos`
- Horários definidos diretamente no JavaScript

### **2. CSS Melhorado**
- Adicionados ícones visuais (✓ e ×)
- Melhor feedback visual no hover
- `user-select: none` para evitar seleção de texto

### **3. Logs de Debug**
- Console.log para rastrear eventos
- Verificação de estados dos elementos

### **4. Eventos Melhorados**
- `preventDefault()` e `stopPropagation()`
- Melhor tratamento de mouse events

## 🎯 Próximos Passos

1. **Teste com console aberto**
2. **Verifique se logs aparecem**
3. **Se não funcionar, reporte os erros do console**
4. **Se funcionar, remova os console.log**

## 📋 Checklist de Teste

- [ ] Sistema inicia sem erros
- [ ] Página de restrições carrega
- [ ] Console não mostra erros vermelhos
- [ ] Professor e turno podem ser selecionados
- [ ] Tabela de restrições aparece
- [ ] Cliques nos quadrados geram logs no console
- [ ] Quadrados mudam de cor ao clicar
- [ ] Botão salvar funciona

---

**💡 Execute o teste e me informe o que aparece no console!**