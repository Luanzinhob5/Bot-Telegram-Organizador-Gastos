import sqlite3

class BancoDeDados():
    def __init__(self):
        with sqlite3.connect('database.db', check_same_thread=False) as self.conexao:
            self.cursor = self.conexao.cursor()
            self.cursor.execute('PRAGMA foreign_keys = ON;')
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS usuarios(
                    id INTEGER PRIMARY KEY,
                    primeiro_nome TEXT NOT NULL,
                    nome_de_usuario TEXT NOT NULL
                )
            ''')

            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS categorias(
                    id INTEGER PRIMARY KEY,
                    categoria TEXT NOT NULL UNIQUE
                    )
            ''')

            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS valores_gastos(
                    usuario_id INTEGER,
                    categoria_id INTEGER,
                    valor INTEGER NOT NULL DEFAULT 0,
                    PRIMARY KEY (usuario_id, categoria_id),
                    FOREIGN KEY (categoria_id) REFERENCES categorias(id) ON DELETE CASCADE,
                    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
                                )
            ''')
            self.conexao.commit()

            
    def registrar_ou_atualizar_usuario(self, user_id: int, primeiro_nome: str, nome_de_usuario: str):
        try:
            registrar_ou_atualizar = '''
                INSERT INTO usuarios (id, primeiro_nome, nome_de_usuario)
                VALUES (?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                primeiro_nome = excluded.primeiro_nome,
                nome_de_usuario = excluded.nome_de_usuario;
            '''
            self.cursor.execute(registrar_ou_atualizar, (user_id, primeiro_nome, nome_de_usuario))
            print(f'Usuario {nome_de_usuario} adicionado ou alterado com sucesso')
            self.conexao.commit()
        except sqlite3.Error as e:
            print(f'Erro ao processar usuario {nome_de_usuario} : {e}')


    def criar_categoria(self, nome_da_categoria: str, user_id):
        try:
            self.cursor.execute("INSERT INTO categorias (categoria) VALUES (?) ",(nome_da_categoria,))
            self.conexao.commit()
            return f"Categoria {nome_da_categoria} criada!"
        
        except sqlite3.IntegrityError:
            self.conexao.rollback()
            return f'Categoria {nome_da_categoria} ja existe!'
        
        except sqlite3.Error:
            self.conexao.rollback()
            return 'Categoria Nao foi criada'
        
    def adicionar_valor(self, valor, nome_da_categoria, user_id):
        try:
            self.cursor.execute('''
                SELECT valor
                FROM (?)
            ''', (nome_da_categoria, user_id))
        except sqlite3.Error as e:
            return f"ERROR: {e}"
        
        