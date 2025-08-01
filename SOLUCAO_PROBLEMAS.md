# 🔧 Solução de Problemas - Sistema de Grade de Horários

## ❌ Erro: "No module named 'flask'"

### 🎯 Soluções Rápidas

#### Opção 1: Script Automático (Recomendado)
```bash
cd /home/kir3/sistema-grade-horarios
python3 instalar_dependencias.py
```

#### Opção 2: Script Shell
```bash
cd /home/kir3/sistema-grade-horarios
chmod +x instalar.sh
./instalar.sh
```

#### Opção 3: Instalação Manual
```bash
# Instalar Flask
pip3 install --user Flask==2.3.3

# Instalar ReportLab
pip3 install --user reportlab==4.0.4

# Verificar instalação
python3 -c "import flask; print('Flask OK')"
python3 -c "import reportlab; print('ReportLab OK')"
```

#### Opção 4: Usando requirements.txt
```bash
cd /home/kir3/sistema-grade-horarios
pip3 install --user -r requirements.txt
```

### 🔍 Diagnóstico Detalhado

#### 1. Verificar Python
```bash
python3 --version
# Deve mostrar Python 3.7 ou superior
```

#### 2. Verificar pip
```bash
pip3 --version
# Se não funcionar, instalar:
sudo apt update && sudo apt install python3-pip
```

#### 3. Verificar PATH do Python
```bash
which python3
which pip3
```

#### 4. Listar pacotes instalados
```bash
pip3 list | grep -i flask
pip3 list | grep -i reportlab
```

## ❌ Outros Problemas Comuns

### 🚫 Porta 5000 Ocupada
```bash
# Verificar o que está usando a porta
sudo lsof -i :5000

# Usar porta diferente
python3 -c "from app import app; app.run(port=8080)"
```

### 🔒 Erro de Permissão
```bash
# Dar permissão aos scripts
chmod +x *.py
chmod +x *.sh

# Instalar no diretório do usuário
pip3 install --user Flask reportlab
```

### 🐍 Múltiplas Versões do Python
```bash
# Usar python3 explicitamente
python3 app.py

# Ou criar alias
alias python=python3
```

### 📦 Problemas com pip
```bash
# Atualizar pip
python3 -m pip install --upgrade pip

# Reinstalar pip se necessário
sudo apt remove python3-pip
sudo apt install python3-pip
```

### 🌐 Problemas de Rede
```bash
# Instalar offline (se tiver os arquivos)
pip3 install Flask-2.3.3-py3-none-any.whl --user

# Usar mirror alternativo
pip3 install --user -i https://pypi.org/simple/ Flask==2.3.3
```

## 🛠️ Comandos de Diagnóstico

### Verificação Completa do Sistema
```bash
echo "=== DIAGNÓSTICO DO SISTEMA ==="
echo "Python: $(python3 --version)"
echo "pip: $(pip3 --version)"
echo "Diretório atual: $(pwd)"
echo "Arquivos do projeto:"
ls -la /home/kir3/sistema-grade-horarios/
echo ""
echo "=== TESTANDO IMPORTAÇÕES ==="
python3 -c "
try:
    import sys
    print(f'Python path: {sys.path}')
    import flask
    print(f'✅ Flask {flask.__version__} OK')
except ImportError as e:
    print(f'❌ Flask: {e}')

try:
    import reportlab
    print('✅ ReportLab OK')
except ImportError as e:
    print(f'❌ ReportLab: {e}')
"
```

### Limpeza e Reinstalação
```bash
# Remover instalações antigas
pip3 uninstall Flask reportlab -y

# Limpar cache
pip3 cache purge

# Reinstalar
pip3 install --user Flask==2.3.3 reportlab==4.0.4
```

## 🚀 Execução Após Instalação

### Teste Rápido
```bash
cd /home/kir3/sistema-grade-horarios
python3 -c "
import flask
import reportlab
print('✅ Todas as dependências OK!')
print('🚀 Iniciando servidor de teste...')
"
```

### Execução Normal
```bash
cd /home/kir3/sistema-grade-horarios

# Opção 1: Demonstração completa
python3 demo.py

# Opção 2: Execução simples
python3 run.py

# Opção 3: Execução direta
python3 app.py
```

## 📞 Se Nada Funcionar

### Instalação do Zero
```bash
# 1. Atualizar sistema
sudo apt update && sudo apt upgrade

# 2. Instalar Python e pip
sudo apt install python3 python3-pip python3-venv

# 3. Criar ambiente virtual (opcional)
python3 -m venv venv
source venv/bin/activate

# 4. Instalar dependências
pip install Flask==2.3.3 reportlab==4.0.4

# 5. Executar sistema
python app.py
```

### Ambiente Virtual (Recomendado para Produção)
```bash
cd /home/kir3/sistema-grade-horarios

# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Executar sistema
python app.py

# Desativar quando terminar
deactivate
```

### Verificação Final
```bash
# Testar se tudo funciona
cd /home/kir3/sistema-grade-horarios
python3 -c "
from app import app
print('✅ Aplicação carregada com sucesso!')
print('🌐 Acesse: http://localhost:5000')
"
```

## 💡 Dicas Importantes

1. **Use sempre `python3`** em vez de `python`
2. **Use `pip3`** em vez de `pip`
3. **Instale com `--user`** para evitar problemas de permissão
4. **Verifique o diretório** antes de executar
5. **Use ambiente virtual** em produção

## 📋 Checklist de Solução

- [ ] Python 3.7+ instalado
- [ ] pip3 funcionando
- [ ] Flask instalado
- [ ] ReportLab instalado
- [ ] Importações funcionando
- [ ] Diretório correto
- [ ] Porta 5000 livre
- [ ] Permissões corretas

---

**🎯 Se seguir este guia, o sistema funcionará perfeitamente!**