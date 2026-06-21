from database.database import get_connection

import random


def generate_room_code():

    return str(
        random.randint(
            100000,
            999999
        )
    )
def create_room(
    nombre,
    codigo,
    descripcion,
    administrador_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO salas
        (
            nombre,
            codigo,
            descripcion,
            administrador_id
        )
        VALUES
        (?, ?, ?, ?)
        """,
        (
            nombre,
            codigo,
            descripcion,
            administrador_id
        )
    )

    conn.commit()

    conn.close()

def get_rooms():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM salas
        ORDER BY id DESC
    """)

    salas = cursor.fetchall()

    conn.close()

    return salas
def get_room_by_code(codigo):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM salas
        WHERE codigo = ?
        """,
        (codigo,)
    )

    sala = cursor.fetchone()

    conn.close()

    return sala
def join_room(
    usuario_id,
    sala_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO usuarios_salas
        (
            usuario_id,
            sala_id
        )
        VALUES
        (?, ?)
        """,
        (
            usuario_id,
            sala_id
        )
    )

    conn.commit()

    conn.close()
def get_room_members(sala_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT usuarios.*
        FROM usuarios
        INNER JOIN usuarios_salas
        ON usuarios.id = usuarios_salas.usuario_id
        WHERE usuarios_salas.sala_id = ?
        """,
        (sala_id,)
    )

    miembros = cursor.fetchall()

    conn.close()

    return miembros
        