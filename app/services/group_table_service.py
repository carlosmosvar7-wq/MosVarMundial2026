from database.database import get_connection


def get_group_table(
    grupo
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM grupos_mundial
        WHERE grupo = ?
        ORDER BY
            puntos DESC,
            diferencia DESC,
            goles_favor DESC
        """,
        (
            grupo,
        )
    )

    equipos = cursor.fetchall()

    conn.close()

    return equipos

def save_group_team(
    grupo,
    pais,
    puntos=0,
    goles_favor=0,
    goles_contra=0
):

    diferencia = (
        goles_favor
        -
        goles_contra
    )

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO grupos_mundial
        (
            grupo,
            pais,
            puntos,
            goles_favor,
            goles_contra,
            diferencia
        )
        VALUES
        (?, ?, ?, ?, ?, ?)
        """,
        (
            grupo,
            pais,
            puntos,
            goles_favor,
            goles_contra,
            diferencia
        )
    )

    conn.commit()

    conn.close()

def clear_group_table():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM grupos_mundial
        """
    )

    conn.commit()

    conn.close()

def save_user_position(

    usuario_id,

    grupo,

    pais,

    posicion

):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO posiciones_usuario
        (
            usuario_id,
            grupo,
            pais,
            posicion
        )
        VALUES
        (?, ?, ?, ?)
        """,
        (
            usuario_id,
            grupo,
            pais,
            posicion
        )
    )

    conn.commit()

    conn.close()

def get_user_positions(

    usuario_id,

    grupo

):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM posiciones_usuario
        WHERE usuario_id = ?
        AND grupo = ?
        ORDER BY posicion ASC
        """,
        (
            usuario_id,
            grupo
        )
    )

    posiciones = cursor.fetchall()

    conn.close()

    return posiciones

def load_sample_groups():

    clear_group_table()

    save_group_team(
        "A",
        "Mexico"
    )

    save_group_team(
        "A",
        "South Africa"
    )

    save_group_team(
        "A",
        "South Korea"
    )

    save_group_team(
        "A",
        "Czech Republic"
    )

    save_group_team(
        "B",
        "Brazil"
    )

    save_group_team(
        "B",
        "Morocco"
    )

    save_group_team(
        "B",
        "Canada"
    )

    save_group_team(
        "B",
        "Paraguay"
    )

    return "Grupos cargados"

from app.services.match_service import (
    get_matches
)


def recalculate_group_table():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE grupos_mundial
        SET
            puntos = 0,
            goles_favor = 0,
            goles_contra = 0,
            diferencia = 0
        """
    )

    conn.commit()

    partidos = get_matches()

    for partido in partidos:

        if partido["estado"] != "finalizado":

            continue

        local = partido["equipo_local"]

        visitante = partido["equipo_visitante"]

        goles_local = partido["marcador_local"]

        goles_visitante = partido["marcador_visitante"]

        if goles_local > goles_visitante:

            cursor.execute(
                """
                UPDATE grupos_mundial
                SET puntos = puntos + 3
                WHERE pais = ?
                """,
                (local,)
            )

        elif goles_visitante > goles_local:

            cursor.execute(
                """
                UPDATE grupos_mundial
                SET puntos = puntos + 3
                WHERE pais = ?
                """,
                (visitante,)
            )

        else:

            cursor.execute(
                """
                UPDATE grupos_mundial
                SET puntos = puntos + 1
                WHERE pais = ?
                """,
                (local,)
            )

            cursor.execute(
                """
                UPDATE grupos_mundial
                SET puntos = puntos + 1
                WHERE pais = ?
                """,
                (visitante,)
            )

        cursor.execute(
            """
            UPDATE grupos_mundial
            SET
                goles_favor = goles_favor + ?,
                goles_contra = goles_contra + ?
            WHERE pais = ?
            """,
            (
                goles_local,
                goles_visitante,
                local
            )
        )

        cursor.execute(
            """
            UPDATE grupos_mundial
            SET
                goles_favor = goles_favor + ?,
                goles_contra = goles_contra + ?
            WHERE pais = ?
            """,
            (
                goles_visitante,
                goles_local,
                visitante
            )
        )

    cursor.execute(
        """
        UPDATE grupos_mundial
        SET diferencia =
            goles_favor - goles_contra
        """
    )

    conn.commit()

    conn.close()

    return "Tabla actualizada"

           