from database.database import get_connection

from app.services.score_service import (
    calculate_points
)
def update_user_points(
    usuario_id,
    sala_id,
    puntos
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM puntos_usuarios
        WHERE usuario_id = ?
        AND sala_id = ?
        """,
        (
            usuario_id,
            sala_id
        )
    )

    registro = cursor.fetchone()

    if registro:

        nuevos_puntos = (
            registro["puntos"]
            +
            puntos
        )

        cursor.execute(
            """
            UPDATE puntos_usuarios
            SET puntos = ?
            WHERE id = ?
            """,
            (
                nuevos_puntos,
                registro["id"]
            )
        )

    else:

        cursor.execute(
            """
            INSERT INTO puntos_usuarios
            (
                usuario_id,
                sala_id,
                puntos
            )
            VALUES
            (?, ?, ?)
            """,
            (
                usuario_id,
                sala_id,
                puntos
            )
        )

    conn.commit()

    conn.close()

def calculate_prediction_points(
    prediction,
    partido
):

    return calculate_points(

        partido["marcador_local"],

        partido["marcador_visitante"],

        prediction["goles_local"],

        prediction["goles_visitante"]

    )
