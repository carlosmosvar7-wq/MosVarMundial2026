from database.database import get_connection


def create_room_config(

    sala_id,

    grupos_exacto,
    grupos_ganador,
    grupos_local,
    grupos_visitante,
    grupos_diferencia,

    eliminatoria_exacto,
    eliminatoria_ganador,
    eliminatoria_local,
    eliminatoria_visitante,
    eliminatoria_diferencia

):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO configuracion_sala
        (
            sala_id,

            grupos_exacto,
            grupos_ganador,
            grupos_local,
            grupos_visitante,
            grupos_diferencia,

            eliminatoria_exacto,
            eliminatoria_ganador,
            eliminatoria_local,
            eliminatoria_visitante,
            eliminatoria_diferencia
        )
        VALUES
        (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            sala_id,

            grupos_exacto,
            grupos_ganador,
            grupos_local,
            grupos_visitante,
            grupos_diferencia,

            eliminatoria_exacto,
            eliminatoria_ganador,
            eliminatoria_local,
            eliminatoria_visitante,
            eliminatoria_diferencia
        )
    )

    conn.commit()

    conn.close()

def get_room_config(
    sala_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM configuracion_sala
        WHERE sala_id = ?
        """,
        (
            sala_id,
        )
    )

    config = cursor.fetchone()

    conn.close()

    return config

def config_exists(
    sala_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM configuracion_sala
        WHERE sala_id = ?
        """,
        (
            sala_id,
        )
    )

    config = cursor.fetchone()

    conn.close()

    return config

  