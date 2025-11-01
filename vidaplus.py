# --- Lista global para armazenar pacientes ---
pacientes = []

# --- Função para exibir o menu principal ---
def menu():
    print("\n--- MENU PRINCIPAL ---")
    print("1. Cadastrar paciente")
    print("2. Ver estatísticas")
    print("3. Buscar paciente")
    print("4. Listar pacientes")
    print("5. Sair")
    try:
        return int(input("Escolha uma opção: "))
    except ValueError:
        print("Erro: digite um número válido.")
        return 0

# --- Função para cadastrar paciente ---
def cadastrar_paciente():
    print("\n--- CADASTRAR PACIENTE ---")
    nome = input("Nome: ").strip()
    idade = input("Idade: ").strip()
    telefone = input("Telefone: ").strip()

    if not nome or not idade or not telefone:
        print("Erro: todos os campos são obrigatórios.")
        return

    try:
        idade = int(idade)
    except ValueError:
        print("Erro: idade deve ser um número.")
        return

    paciente = {"nome": nome, "idade": idade, "telefone": telefone}
    pacientes.append(paciente)
    print(f"Paciente {nome} cadastrado com sucesso!")

# --- Função para ver estatísticas ---
def ver_estatisticas():
    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    # Determina o paciente mais novo e mais velho
    mais_novo = min(pacientes, key=lambda p: p["idade"])
    mais_velho = max(pacientes, key=lambda p: p["idade"])
    min_idade = mais_novo["idade"]
    max_idade = mais_velho["idade"]

    print("\n--- ESTATÍSTICAS ---")
    print(f"Total de pacientes: {len(pacientes)}")
    print(f"Paciente mais novo: {mais_novo['nome']} ({min_idade} anos)")
    print(f"Paciente mais velho: {mais_velho['nome']} ({max_idade} anos)")

# --- Função para buscar paciente por nome ---
def buscar_paciente():
    nome_busca = input("\nDigite o nome do paciente: ").strip().lower()
    if not nome_busca:
        print("Erro: Nome não pode ser vazio.")
        return

    encontrados = [p for p in pacientes if p['nome'].lower() == nome_busca]
    if encontrados:
        for p in encontrados:
            print(f"\nNome: {p['nome']}")
            print(f"Idade: {p['idade']}")
            print(f"Telefone: {p['telefone']}")
            print("-" * 20)
    else:
        print

