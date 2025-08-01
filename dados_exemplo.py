#!/usr/bin/env python3
"""
Script para carregar dados de exemplo no sistema
Execute este script após iniciar o servidor para popular o sistema com dados de teste
"""

import requests
import json

# URL base da API
BASE_URL = "http://localhost:5000/api"

def adicionar_professores():
    """Adiciona professores de exemplo"""
    professores = [
        "Maria Silva",
        "João Santos",
        "Ana Costa",
        "Pedro Oliveira",
        "Carla Souza",
        "Roberto Lima",
        "Fernanda Alves",
        "Carlos Pereira"
    ]
    
    print("📚 Adicionando professores...")
    for nome in professores:
        response = requests.post(f"{BASE_URL}/professores", 
                               json={"nome": nome})
        if response.json().get("success"):
            print(f"  ✅ {nome}")
        else:
            print(f"  ❌ {nome}")

def adicionar_disciplinas():
    """Adiciona disciplinas de exemplo"""
    disciplinas = [
        "Matemática",
        "Português",
        "História",
        "Geografia",
        "Ciências",
        "Inglês",
        "Educação Física",
        "Artes",
        "Filosofia",
        "Física",
        "Química",
        "Biologia"
    ]
    
    print("📖 Adicionando disciplinas...")
    for nome in disciplinas:
        response = requests.post(f"{BASE_URL}/disciplinas", 
                               json={"nome": nome})
        if response.json().get("success"):
            print(f"  ✅ {nome}")
        else:
            print(f"  ❌ {nome}")

def adicionar_turmas():
    """Adiciona turmas de exemplo"""
    turmas = [
        "6º A",
        "6º B",
        "7º A",
        "7º B",
        "8º A",
        "8º B",
        "9º A",
        "9º B"
    ]
    
    print("👥 Adicionando turmas...")
    for nome in turmas:
        response = requests.post(f"{BASE_URL}/turmas", 
                               json={"nome": nome})
        if response.json().get("success"):
            print(f"  ✅ {nome}")
        else:
            print(f"  ❌ {nome}")

def criar_associacoes():
    """Cria associações de exemplo"""
    # Primeiro, obter os IDs dos dados cadastrados
    professores = requests.get(f"{BASE_URL}/professores").json()
    disciplinas = requests.get(f"{BASE_URL}/disciplinas").json()
    turmas = requests.get(f"{BASE_URL}/turmas").json()
    
    # Criar mapeamentos por nome
    prof_map = {p["nome"]: p["id"] for p in professores}
    disc_map = {d["nome"]: d["id"] for d in disciplinas}
    turma_map = {t["nome"]: t["id"] for t in turmas}
    
    # Definir associações de exemplo
    associacoes = [
        # 6º A
        ("Maria Silva", "Matemática", "6º A", 5, False, False),
        ("João Santos", "Português", "6º A", 5, False, False),
        ("Ana Costa", "História", "6º A", 3, False, False),
        ("Pedro Oliveira", "Geografia", "6º A", 3, False, False),
        ("Carla Souza", "Ciências", "6º A", 4, True, False),  # Aulas duplas
        ("Roberto Lima", "Inglês", "6º A", 2, False, False),
        ("Fernanda Alves", "Educação Física", "6º A", 2, False, False),
        ("Carlos Pereira", "Artes", "6º A", 2, False, False),
        
        # 6º B
        ("Maria Silva", "Matemática", "6º B", 5, False, False),
        ("João Santos", "Português", "6º B", 5, False, False),
        ("Ana Costa", "História", "6º B", 3, False, False),
        ("Pedro Oliveira", "Geografia", "6º B", 3, False, False),
        ("Carla Souza", "Ciências", "6º B", 4, True, False),
        ("Roberto Lima", "Inglês", "6º B", 2, False, False),
        ("Fernanda Alves", "Educação Física", "6º B", 2, False, False),
        
        # 7º A
        ("Maria Silva", "Matemática", "7º A", 5, False, False),
        ("João Santos", "Português", "7º A", 5, False, False),
        ("Ana Costa", "História", "7º A", 3, False, False),
        ("Pedro Oliveira", "Geografia", "7º A", 3, False, False),
        ("Carla Souza", "Ciências", "7º A", 4, True, False),
        ("Roberto Lima", "Inglês", "7º A", 3, False, False),
        ("Fernanda Alves", "Educação Física", "7º A", 2, False, False),
        
        # 8º A
        ("Maria Silva", "Matemática", "8º A", 5, False, False),
        ("João Santos", "Português", "8º A", 5, False, False),
        ("Ana Costa", "História", "8º A", 3, False, False),
        ("Pedro Oliveira", "Geografia", "8º A", 3, False, False),
        ("Carla Souza", "Física", "8º A", 3, True, False),  # Física para 8º ano
        ("Roberto Lima", "Inglês", "8º A", 3, False, False),
        ("Fernanda Alves", "Educação Física", "8º A", 2, False, False),
    ]
    
    print("🔗 Criando associações...")
    for prof_nome, disc_nome, turma_nome, aulas, duplas, triplas in associacoes:
        if (prof_nome in prof_map and 
            disc_nome in disc_map and 
            turma_nome in turma_map):
            
            associacao = {
                "professor_id": prof_map[prof_nome],
                "disciplina_id": disc_map[disc_nome],
                "turma_id": turma_map[turma_nome],
                "aulas_semanais": aulas,
                "aulas_duplas": duplas,
                "aulas_triplas": triplas
            }
            
            response = requests.post(f"{BASE_URL}/associacoes", json=associacao)
            if response.json().get("success"):
                print(f"  ✅ {prof_nome} | {disc_nome} | {turma_nome}")
            else:
                print(f"  ❌ {prof_nome} | {disc_nome} | {turma_nome}")

def definir_restricoes_exemplo():
    """Define algumas restrições de exemplo"""
    professores = requests.get(f"{BASE_URL}/professores").json()
    
    print("🚫 Definindo restrições de exemplo...")
    
    # Maria Silva não trabalha nas sextas à tarde
    maria = next((p for p in professores if p["nome"] == "Maria Silva"), None)
    if maria:
        restricoes = {}
        for dia in range(5):
            restricoes[dia] = {}
            for horario in range(11):
                # Sexta-feira (dia 4) à tarde (hor��rios 6-10)
                if dia == 4 and horario >= 6:
                    restricoes[dia][horario] = True
                else:
                    restricoes[dia][horario] = False
        
        response = requests.post(f"{BASE_URL}/restricoes", 
                               json={"professor_id": maria["id"], "restricoes": restricoes})
        if response.json().get("success"):
            print(f"  ✅ Restrições para {maria['nome']}")
    
    # João Santos não trabalha nas segundas de manhã
    joao = next((p for p in professores if p["nome"] == "João Santos"), None)
    if joao:
        restricoes = {}
        for dia in range(5):
            restricoes[dia] = {}
            for horario in range(11):
                # Segunda-feira (dia 0) de manhã (horários 0-5)
                if dia == 0 and horario <= 5:
                    restricoes[dia][horario] = True
                else:
                    restricoes[dia][horario] = False
        
        response = requests.post(f"{BASE_URL}/restricoes", 
                               json={"professor_id": joao["id"], "restricoes": restricoes})
        if response.json().get("success"):
            print(f"  ✅ Restrições para {joao['nome']}")

def main():
    """Função principal"""
    print("=" * 50)
    print("�� Carregando Dados de Exemplo")
    print("=" * 50)
    print("⚠️  Certifique-se de que o servidor está rodando!")
    print()
    
    try:
        # Testar conexão
        response = requests.get(f"{BASE_URL}/professores", timeout=5)
        response.raise_for_status()
        
        # Carregar dados
        adicionar_professores()
        print()
        adicionar_disciplinas()
        print()
        adicionar_turmas()
        print()
        criar_associacoes()
        print()
        definir_restricoes_exemplo()
        
        print()
        print("✅ Dados de exemplo carregados com sucesso!")
        print("🎯 Agora você pode:")
        print("   • Ir para 'Gerar Grade' e criar uma grade")
        print("   • Ajustar restrições em 'Restrições'")
        print("   • Visualizar resultados em 'Visualizar Grade'")
        
    except requests.exceptions.ConnectionError:
        print("❌ Erro: Não foi possível conectar ao servidor")
        print("   Certifique-se de que o servidor está rodando em http://localhost:5000")
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro na requisição: {e}")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")

if __name__ == "__main__":
    main()