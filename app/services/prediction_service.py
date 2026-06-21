from database.database import get_connection

def create_prediction(
    usuario_id,
    sala_id,
    partido_id,
    goles_local,
    goles_visitante,
    fecha_pronostico
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO pronosticos
        (
            usuario_id,
            sala_id,
            partido_id,
            goles_local,
            goles_visitante,
            fecha_pronostico
        )
        VALUES
        (?, ?, ?, ?, ?, ?)
        """,
        (
            usuario_id,
            sala_id,
            partido_id,
            goles_local,
            goles_visitante,
            fecha_pronostico
        )
    )

    conn.commit()

    conn.close()

def get_predictions_by_match(
    partido_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM pronosticos
        WHERE partido_id = ?
        """,
        (partido_id,)
    )

    pronosticos = cursor.fetchall()

    conn.close()

    return pronosticos

def get_predictions_by_user(
    usuario_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM pronosticos
        WHERE usuario_id = ?
        """,
        (usuario_id,)
    )

    pronosticos = cursor.fetchall()

    conn.close()

    return pronosticos

def get_predictions_with_users(
    partido_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT

            usuarios.nombre,

            pronosticos.goles_local,

            pronosticos.goles_visitante

        FROM pronosticos

        INNER JOIN usuarios

        ON usuarios.id =
        pronosticos.usuario_id

        WHERE partido_id = ?

        """,
        (partido_id,)
    )

    resultados = cursor.fetchall()

    conn.close()

    return resultados

def prediction_exists(
    usuario_id,
    partido_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM pronosticos
        WHERE usuario_id = ?
        AND partido_id = ?
        """,
        (
            usuario_id,
            partido_id
        )
    )

    pronostico = cursor.fetchone()

    conn.close()

    return pronostico

def create_historical_prediction(
    usuario_id,
    sala_id,
    partido_id,
    goles_local,
    goles_visitante
):

    from datetime import datetime

    create_prediction(
        usuario_id,
        sala_id,
        partido_id,
        goles_local,
        goles_visitante,
        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    )

def get_all_predictions():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM pronosticos
        ORDER BY id DESC
    """)

    pronosticos = cursor.fetchall()

    conn.close()

    return pronosticos

def get_predictions_by_user(
    usuario_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            pronosticos.*,

            partidos.equipo_local,

            partidos.equipo_visitante,

            partidos.marcador_local,

            partidos.marcador_visitante

        FROM pronosticos

        INNER JOIN partidos

        ON partidos.id =
        pronosticos.partido_id

        WHERE pronosticos.usuario_id = ?

        ORDER BY pronosticos.id DESC
        """,
        (
            usuario_id,
        )
    )

    datos = cursor.fetchall()

    conn.close()

    return datos
    