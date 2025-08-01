#!/usr/bin/env python3
"""
Script para iniciar o Sistema de Grade de Horários com Turnos Separados
"""

import subprocess
import sys
import os
import time

def print_banner():
    """Imprime banner do sistema com turnos"""
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║    🌅🌆 SISTEMA DE GRADE DE HORÁRIOS - TURNOS SEPARADOS 🌅🌆  ║
║                                                              ║
║    ✅ Manhã: 07:20 - 13:30 (Fund II até 12:40)              ║
║    ✅ Tarde: 13:20 - 18:40                                   ║
║    ✅ Intervalos: 09:50-10:10 e 15:50-16:10                 ║
║    ✅ Geração independente por turno                         ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
""")

def check_and_install_dependencies():
    """Verifica e instala dependências automaticamente"""
    print("🔍 Verificando dependências...")
    
    missing_deps = []
    
    # Verificar Flask
    try:
        import flask
        print(f"   ✅ Flask {flask.__version__} encontrado")
    except ImportError:
        missing_deps.append("Flask==2.3.3")
        print("   ❌ Flask não encontrado")
    
    # Verificar ReportLab
    try:
        import reportlab
        print("   ✅ ReportLab encontrado")
    except ImportError:
        missing_deps.append("reportlab==4.0.4")
        print("   ❌ ReportLab não encontrado")
    
    # Instalar dependências faltantes
    if missing_deps:
        print(f"\n📦 Instalando {len(missing_deps)} dependência(s)...")
        
        for dep in missing_deps:
            print(f"   Instalando {dep}...")
            try:
                # Tentar com --user primeiro
                subprocess.run([
                    sys.executable, "-m", "pip", "install", "--user", dep
                ], check=True, capture_output=True, text=True)
                print(f"   ✅ {dep} instalado com sucesso")
            except subprocess.CalledProcessError:
                try:
                    # Tentar sem --user
                    subprocess.run([
                        sys.executable, "-m", "pip", "install", dep
                    ], check=True, capture_output=True, text=True)
                    print(f"   ✅ {dep} instalado com sucesso")
                except subprocess.CalledProcessError as e:
                    print(f"   ❌ Erro ao instalar {dep}")
                    print(f"   Erro: {e}")
                    return False
        
        # Verificar novamente após instalação
        print("\n🧪 Verificando instalação...")
        try:
            import flask
            import reportlab
            print("   ✅ Todas as dependências instaladas com sucesso!")
        except ImportError as e:
            print(f"   ❌ Ainda há problemas: {e}")
            return False
    
    return True

def start_server():
    """Inicia o servidor Flask com turnos"""
    print("\n🚀 Iniciando servidor com turnos separados...")
    print("📍 URL: http://localhost:5000")
    print("⏹️  Para parar: Ctrl+C")
    print("-" * 60)
    
    try:
        # Importar e executar a aplicação com turnos
        from app_turnos import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except ImportError as e:
        print(f"❌ Erro ao importar aplicação: {e}")
        return False
    except Exception as e:
        print(f"❌ Erro ao iniciar servidor: {e}")
        return False

def show_menu():
    """Mostra menu de opções"""
    print("\n🎯 Escolha uma opção:")
    print("   1. Iniciar servidor com turnos (recomendado)")
    print("   2. Demonstração com dados de exemplo")
    print("   3. Apenas instalar dependências")
    print("   4. Comparar versões (original vs turnos)")
    print("   5. Sair")
    
    while True:
        try:
            choice = input("\n➤ Digite sua escolha (1-5): ").strip()
            if choice in ['1', '2', '3', '4', '5']:
                return choice
            else:
                print("❌ Opção inválida. Digite 1, 2, 3, 4 ou 5.")
        except KeyboardInterrupt:
            print("\n\n👋 Saindo...")
            return '5'

def run_demo():
    """Executa demonstração com dados de exemplo"""
    print("\n🎬 Iniciando demonstração com turnos...")
    print("📋 Esta demonstração irá:")
    print("   • Carregar dados de exemplo com turnos")
    print("   • Mostrar como funciona o sistema")
    print("   • Gerar grades separadas")
    
    # Aqui você pode adicionar lógica para carregar dados de exemplo específicos para turnos
    print("\n💡 Para demonstração completa:")
    print("   1. Execute o servidor (opção 1)")
    print("   2. Acesse http://localhost:5000")
    print("   3. Cadastre turmas com turnos diferentes")
    print("   4. Crie associações por turno")
    print("   5. Gere grades separadamente")

def show_comparison():
    """Mostra comparação entre versões"""
    print("\n📊 COMPARAÇÃO ENTRE VERSÕES")
    print("=" * 50)
    print("\n🔄 VERSÃO ORIGINAL (app.py):")
    print("   • Horários únicos: 07:00 - 18:00")
    print("   • Uma grade para todas as turmas")
    print("   • Restrições globais")
    print("   • Simples e direto")
    
    print("\n🌅🌆 VERSÃO COM TURNOS (app_turnos.py):")
    print("   • Manhã: 07:20 - 13:30 (Fund II até 12:40)")
    print("   • Tarde: 13:20 - 18:40")
    print("   • Intervalos automáticos")
    print("   • Grades independentes por turno")
    print("   • Restrições por turno")
    print("   • Tipos de ensino (Fund II / Ensino Médio)")
    
    print("\n📋 COMANDOS:")
    print("   Versão Original:  python3 app.py")
    print("   Versão Turnos:    python3 app_turnos.py")
    
    print("\n📖 Documentação completa: COMPARACAO_VERSOES.md")

def main():
    """Função principal"""
    print_banner()
    
    # Verificar se estamos no diretório correto
    if not os.path.exists("app_turnos.py"):
        print("❌ ERRO: Execute este script no diretório do projeto!")
        print("💡 Comando correto:")
        print("   cd /home/kir3/sistema-grade-horarios")
        print("   python3 iniciar_turnos.py")
        return
    
    print("✅ Diretório do projeto encontrado")
    
    # Verificar Python
    print(f"🐍 Python {sys.version.split()[0]} detectado")
    if sys.version_info < (3, 7):
        print("❌ ERRO: Python 3.7 ou superior é necessário!")
        return
    
    # Menu principal
    choice = show_menu()
    
    if choice == '1':
        # Instalar dependências e iniciar servidor
        if check_and_install_dependencies():
            start_server()
        else:
            print("\n❌ Falha na instalação das dependências")
            print("💡 Tente instalar manualmente:")
            print("   pip3 install --user Flask==2.3.3 reportlab==4.0.4")
    
    elif choice == '2':
        # Demonstração
        run_demo()
    
    elif choice == '3':
        # Apenas instalar dependências
        if check_and_install_dependencies():
            print("\n✅ Dependências instaladas com sucesso!")
            print("🚀 Agora você pode executar:")
            print("   python3 app_turnos.py")
        else:
            print("❌ Falha na instalação")
    
    elif choice == '4':
        # Comparar versões
        show_comparison()
    
    elif choice == '5':
        print("\n👋 Até logo!")
    
    print("\n" + "="*60)
    print("🌅🌆 Obrigado por usar o Sistema de Turnos Separados!")
    print("="*60)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️ Programa interrompido pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")
        print("💡 Consulte o arquivo SISTEMA_TURNOS.md para ajuda")