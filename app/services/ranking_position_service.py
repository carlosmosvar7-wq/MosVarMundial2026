from database.database import get_connection

from datetime import datetime


def save_position(
    usuario_id,
    sala_id,
    posicion
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO posiciones_ranking
        (
            usuario_id,
            sala_id,
            posicion,
            fecha
        )
        VALUES
        (?, ?, ?, ?)
        """,
        (
            usuario_id,
            sala_id,
            posicion,
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        )
    )

    conn.commit()

    conn.close()


def get_last_position(
    usuario_id,
    sala_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM posiciones_ranking
        WHERE usuario_id = ?
        AND sala_id = ?
        ORDER BY id DESC
        LIMIT 1
        """,
        (
            usuario_id,
            sala_id
        )
    )

    posicion = cursor.fetchone()

    conn.close()

    return posicion
