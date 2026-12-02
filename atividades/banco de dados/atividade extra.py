import mysql.connector

# FAZER A CONEXÃO COM O BANCO
conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password='1234',
    database='db_aula_python'
)
# CURSOR -> Usado para fazer os comandos sql
cursor = conexao.cursor()

# --- INSERÇÃO INICIAL DE DADOS (3 alunos e 5 matrículas) ---
# Dica: Comente este bloco após a primeira execução para não duplicar registros toda vez que rodar
alunos_iniciais = [
    ("Ana Silva", "ana.silva@email.com"),
    ("Bruno Costa", "bruno.costa@email.com"),
    ("Carla Souza", "carla.souza@email.com")
]
cursor.executemany("INSERT INTO alunos (nome, email) VALUES (%s, %s);", alunos_iniciais)
conexao.commit()

# Pegando os IDs dos últimos 3 alunos inseridos para vincular nas matrículas
cursor.execute("SELECT id FROM alunos ORDER BY id DESC LIMIT 3;")
ids_alunos = [row[0] for row in cursor.fetchall()][::-1]  # Ordem: Ana, Bruno, Carla

matriculas_iniciais = [
    (ids_alunos[0], "Python Básico", "2026-03-01"),
    (ids_alunos[0], "Banco de Dados MySQL", "2026-03-05"),
    (ids_alunos[1], "Python Básico", "2026-03-02"),
    (ids_alunos[2], "Desenvolvimento Web", "2026-03-10"),
    (ids_alunos[2], "Data Science", "2026-03-12")
]
cursor.executemany(
    "INSERT INTO matricula (aluno_id, curso, data_matricula) VALUES (%s, %s, %s);",
    matriculas_iniciais
)
conexao.commit()
print("3 alunos e 5 matrículas iniciais inseridos com sucesso!\n")
# ----------------------------------------------------------

while True:
    print("\nEscolha uma opção")
    opcao = int(input("1 | Adicionar aluno\n"
                      "2 | Matricular aluno\n"
                      "3 | Listar todos os alunos\n"
                      "4 | Listar todas as matriculas\n"
                      "5 | Sair\n\nSua resposta: "))
    match opcao:
        case 1:
            # Corrigido: removida a vírgula sobrando após o segundo %s
            parametros_sql = '''
                             INSERT INTO alunos (nome, email) \
                             VALUES (%s, %s); \
                             '''
            nome_aluno = input("Nome do aluno: ")
            email_aluno = input("Email do aluno: ")
            valores_aluno = (nome_aluno, email_aluno)

            cursor.execute(parametros_sql, valores_aluno)
            conexao.commit()
            print("Aluno cadastrado com sucesso!")

        case 2:
            # Lista os alunos primeiro para facilitar a escolha do ID
            cursor.execute("SELECT id, nome FROM alunos;")
            for id_a, nome_a in cursor.fetchall():
                print(f"ID: {id_a} - {nome_a}")

            parametros_sql = '''
                             INSERT INTO matricula (aluno_id, curso, data_matricula) \
                             VALUES (%s, %s, %s); \
                             '''
            aluno_id = int(input("\nID do aluno: "))
            curso = input("Nome do curso: ")
            data_matricula = input("Data da matrícula (AAAA-MM-DD): ")
            valores_matricula = (aluno_id, curso, data_matricula)

            cursor.execute(parametros_sql, valores_matricula)
            conexao.commit()
            print("Matrícula realizada com sucesso!")

        case 3:
            cursor.execute("SELECT * FROM alunos;")
            dados = cursor.fetchall()

            print("\n--- LISTA DE ALUNOS ---")
            for aluno in dados:
                print(aluno)

        case 4:
            cursor.execute("SELECT * FROM matricula;")
            dados = cursor.fetchall()

            print("\n--- LISTA DE MATRÍCULAS ---")
            for matricula in dados:
                print(matricula)

        case 5:
            print("\n--- RELATÓRIO FINAL (ALUNOS E MATRÍCULAS) ---")
            cursor.execute("""
                           SELECT a.nome, m.curso, m.data_matricula
                           FROM matricula m
                                    JOIN alunos a ON m.aluno_id = a.id;
                           """)
            dados = cursor.fetchall()

            for nome, curso, data in dados:
                print(f"Nome: {nome}, Curso: {curso}, Data: {data}")

            cursor.close()
            conexao.close()
            break