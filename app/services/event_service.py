from database.database import get_connection


def create_event(
    partido_id,
    minuto,
    tipo,
    descripcion
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO eventos_partido
        (
            partido_id,
            minuto,
            tipo,
            descripcion
        )
        VALUES
        (?, ?, ?, ?)
        """,
        (
            partido_id,
            minuto,
            tipo,
            descripcion
        )
    )

    conn.commit()

    conn.close()


def get_events_by_match(
    partido_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM eventos_partido
        WHERE partido_id = ?
        ORDER BY minuto ASC
        """,
        (
            partido_id,
        )
    )

    eventos = cursor.fetchall()

    conn.close()

    return eventos

