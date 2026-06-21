from database.database import get_connection


from app.services.ranking_service import (
    process_match_points
)

def create_match(
    equipo_local,
    equipo_visitante,
    fecha,
    hora
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO partidos
        (
            equipo_local,
            equipo_visitante,
            fecha,
            hora
        )
        VALUES
        (?, ?, ?, ?)
        """,
        (
            equipo_local,
            equipo_visitante,
            fecha,
            hora
        )
    )

    conn.commit()

    conn.close()

def get_matches():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM partidos
        ORDER BY fecha ASC
    """)

    partidos = cursor.fetchall()

    conn.close()

    return partidos

def get_match_by_id(match_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM partidos
        WHERE id = ?
        """,
        (match_id,)
    )

    partido = cursor.fetchone()

    print(partido.keys())

    conn.close()

    return partido

def update_match_result(
    match_id,
    marcador_local,
    marcador_visitante,
    sala_id=1
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE partidos
        SET
            marcador_local = ?,
            marcador_visitante = ?,
            estado = 'finalizado'
        WHERE id = ?
        """,
        (
            marcador_local,
            marcador_visitante,
            match_id
        )
    )

    conn.commit()

    conn.close()

    process_match_points(
        match_id,
        sala_id,
        marcador_local,
        marcador_visitante
    )

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE partidos
        SET
            marcador_local = ?,
            marcador_visitante = ?,
            estado = 'finalizado'
        WHERE id = ?
        """,
        (
            marcador_local,
            marcador_visitante,
            match_id
        )
    )

    conn.commit()

    conn.close()

    

from datetime import datetime, timedelta

def prediction_is_open(
    fecha,
    hora
):

    fecha_hora_partido = datetime.strptime(
        f"{fecha} {hora}",
        "%Y-%m-%d %H:%M"
    )

    cierre = fecha_hora_partido - timedelta(
        minutes=10
    )

    return datetime.now() < cierre



def match_started(
    fecha,
    hora
):

    fecha_hora_partido = datetime.strptime(
        f"{fecha} {hora}",
        "%Y-%m-%d %H:%M"
    )

    ahora = datetime.now()

    return ahora >= fecha_hora_partido

from datetime import datetime
from datetime import timedelta


# def predictions_open(
#     fecha,
#     hora
# ):
#
#     fecha_partido = datetime.strptime(
#         f"{fecha} {hora}",
#         "%Y-%m-%d %H:%M"
#     )
#
#     cierre = fecha_partido - timedelta(
#         minutes=10
#     )
#
#     return datetime.now() < cierre

from datetime import datetime


def get_countdown(
    fecha,
    hora
):

    fecha_partido = datetime.strptime(
        f"{fecha} {hora}",
        "%Y-%m-%d %H:%M"
    )

    diferencia = fecha_partido - datetime.now()

    segundos = int(
        diferencia.total_seconds()
    )

    if segundos <= 0:

        return "Partido iniciado"

    dias = segundos // 86400

    horas = (
        segundos % 86400
    ) // 3600

    minutos = (
        segundos % 3600
    ) // 60

    return (
        f"{dias}d "
        f"{horas}h "
        f"{minutos}m"
    )

def get_match_status(
    fecha,
    hora
):

    fecha_partido = datetime.strptime(
        f"{fecha} {hora}",
        "%Y-%m-%d %H:%M"
    )

    diferencia = fecha_partido - datetime.now()

    minutos = diferencia.total_seconds() / 60

    if minutos > 10:

        return "🟢 Pronósticos Abiertos"

    elif minutos > 0:

        return "🟠 Cierra en menos de 10 minutos"

    else:

        return "🔴 Pronósticos Cerrados"
    
from datetime import datetime


def predictions_open(
    fecha,
    hora
):

    fecha_partido = datetime.strptime(
        f"{fecha} {hora}",
        "%Y-%m-%d %H:%M"
    )

    diferencia = (
        fecha_partido
        -
        datetime.now()
    )

    minutos = (
        diferencia.total_seconds()
        / 60
    )

    return minutos > 10

def get_prediction_status(
    fecha,
    hora
):

    if predictions_open(
        fecha,
        hora
    ):

        return (
            "🟢 Pronósticos Abiertos"
        )

    return (
        "🔒 Pronósticos Cerrados"
    )

def get_flag(
    pais
):

    flags = {

        "Argentina": "🇦🇷",

        "Brasil": "🇧🇷",
        "Brazil": "🇧🇷",

        "México": "🇲🇽",
        "Mexico": "🇲🇽",

        "Estados Unidos": "🇺🇸",
        "USA": "🇺🇸",

        "Canadá": "🇨🇦",
        "Canada": "🇨🇦",

        "Japón": "🇯🇵",
        "Japon": "🇯🇵",

        "South Korea": "🇰🇷",

        "España": "🇪🇸",
        "Espana": "🇪🇸",

        "Francia": "🇫🇷",

        "Alemania": "🇩🇪",

        "Italia": "🇮🇹",

        "Portugal": "🇵🇹",

        "Inglaterra": "🏴",

        "Países Bajos": "🇳🇱",
        "Paises Bajos": "🇳🇱",

        "Uruguay": "🇺🇾",

        "Colombia": "🇨🇴",

        "Chile": "🇨🇱",

        "Perú": "🇵🇪",
        "Peru": "🇵🇪",

        "Sudáfrica": "🇿🇦",
        "Sudafrica": "🇿🇦",
        "South Africa": "🇿🇦",

        "Czech Republic": "🇨🇿",

        "Paraguay": "🇵🇾",

        "Morocco": "🇲🇦",

        "Bosnia-Herzegovina": "🇧🇦"
    }

    return flags.get(
        pais,
        "🏳️"
    )


