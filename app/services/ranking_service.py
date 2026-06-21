from database.database import get_connection


def get_ranking(
    sala_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            usuarios.nombre,
            puntos_usuarios.puntos

        FROM puntos_usuarios

        INNER JOIN usuarios
        ON usuarios.id = puntos_usuarios.usuario_id

        WHERE puntos_usuarios.sala_id = ?

        ORDER BY puntos_usuarios.puntos DESC
        """,
        (
            sala_id,
        )
    )

    ranking = cursor.fetchall()

    conn.close()

    return ranking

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

        cursor.execute(
            """
            UPDATE puntos_usuarios
            SET puntos = puntos + ?
            WHERE usuario_id = ?
            AND sala_id = ?
            """,
            (
                puntos,
                usuario_id,
                sala_id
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


from app.services.points_service import (
    calculate_points
)

from app.services.prediction_service import (
    get_predictions_by_match
)


def process_match_points(
    partido_id,
    sala_id,
    real_local,
    real_visitante
):

    pronosticos = get_predictions_by_match(
        partido_id
    )

    for pronostico in pronosticos:

        puntos = calculate_points(

            real_local,
            real_visitante,

            pronostico["goles_local"],
            pronostico["goles_visitante"]

        )

        update_user_points(

            pronostico["usuario_id"],

            sala_id,

            puntos

        )

def get_leader(
    sala_id
):

    ranking = get_ranking(
        sala_id
    )

    if len(ranking) == 0:

        return None

    return ranking[0]

def get_leader_name(
    sala_id
):

    lider = get_leader(
        sala_id
    )

    if not lider:

        return None

    return lider["nombre"]
        