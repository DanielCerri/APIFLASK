from flask import Flask, g, request, jsonify
from models.database import Database

app = Flask(__name__)
banco = Database()


@app.teardown_appcontext
def close_connection(exception):
    db_conn = g.pop("db", None)
    if db_conn is not None:
        db_conn.close()
        print("CONEXÃO ENCERRADA COM SUCESSO!!")


@app.route("/")
def hello_world():

    banco.execute_non_query(
        r"""

CREATE TABLE IF NOT EXISTS jogadores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nickname TEXT NOT NULL,
            nome_real TEXT,
            time TEXT,
            funcao TEXT,
            rating REAL
        )

 """
    )

    #     banco.execute_non_query(r"""
    # INSERT INTO jogadores (nickname, nome_real, time, funcao, rating) VALUES
    #     ('NiKo', 'Nikola Kovač', 'G2 Esports', 'Rifler', 1.20),
    #     ('m0NESY', 'Ilya Osipov', 'G2 Esports', 'AWPer', 1.28),
    #     ('ropz', 'Robin Kool', 'FaZe Clan', 'Rifler', 1.18),
    #     ('broky', 'Helvijs Saukants', 'FaZe Clan', 'AWPer', 1.15),
    #     ('karrigan', 'Finn Andersen', 'FaZe Clan', 'IGL', 0.95),
    #     ('Spinx', 'Lotan Giladi', 'Team Vitality', 'Rifler', 1.17),
    #     ('apEX', 'Dan Madesclaire', 'Team Vitality', 'IGL', 0.98),
    #     ('sh1ro', 'Dmitriy Sokolov', 'Team Spirit', 'AWPer', 1.25),
    #     ('chopper', 'Leonid Vishnyakov', 'Team Spirit', 'IGL', 0.96),
    #     ('b1t', 'Valerij Vakhovsjkyj', 'Natus Vincere', 'Rifler', 1.12),
    #     ('Aleksib', 'Aleksi Virolainen', 'Natus Vincere', 'IGL', 1.00),
    #     ('KSCERATO', 'Kaike Cerato', 'FURIA', 'Rifler', 1.19),
    #     ('yuurih', 'Yuri Santos', 'FURIA', 'Rifler', 1.14),
    #     ('chelo', 'Marcelo Cespedes', 'FURIA', 'Entry Fragger', 1.06),
    #     ('dev1ce', 'Nicolai Reedtz', 'Astralis', 'AWPer', 1.16),
    #     ('stavn', 'Martin Lund', 'Astralis', 'Rifler', 1.13),
    #     ('jabbi', 'Jakob Nygaard', 'Astralis', 'Rifler', 1.11),
    #     ('EliGE', 'Jonathan Jablonowski', 'Complexity', 'Rifler', 1.22),
    #     ('Twistzz', 'Russel Van Dulken', 'Team Liquid', 'Rifler', 1.15),
    #     ('cadiaN', 'Casper Møller', 'Team Liquid', 'AWPer / IGL', 1.04);
    #  """)
    return "<p>Furia!</p>"


@app.route("/api/jogadores", methods=["POST"])
def adicionar_jogador():
    # O request.get_json() captura o corpo da requisição que o cliente enviou
    novo_jogador = request.get_json()
    print(novo_jogador)

    banco.execute_non_query(
        """
    INSERT INTO JOGADORES(nickname) values(?)
    """,
        novo_jogador["nickname"],
    )

    # Retornamos o jogador adicionado com o Status 201 (Created)
    return "Sucesso!", 201


@app.route("/api/jogadores", methods=["GET"])
def lista_jogadores():

    dados = banco.execute_query(""" SELECT * FROM jogadores""")
    # Retornamos o jogador adicionado com o Status 201 (Created)
    return jsonify(ConvertEmDicionario(dados)), 200


def ConvertEmDicionario(dados):
    dicionario = []
    for i in dados:
        dicionario.append(dict(i))
    return dicionario
