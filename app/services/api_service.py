import requests
import json
from database.database import get_connection

from app.services.group_table_service import (
    recalculate_group_table
)

from app.services.event_service import (
    create_event
)


from app.services.prediction_service import (
    get_predictions_by_match
)

from app.services.points_service import (
    calculate_prediction_points,
    update_user_points
)

def test_connection():

    return "API SERVICE OK"

def get_real_events():

    url = (
        "https://www.thesportsdb.com/"
        "api/v1/json/3/eventsseason.php"
        "?id=4429&s=2026"
    )

    response = requests.get(url)

    data = response.json()

    print(data.keys())

    if "events" in data:

        print(data["events"][0])

    return data

def get_sample_matches():

    return [

        {
            "equipo_local": "Mexico",
            "equipo_visitante": "Sudafrica",
            "fecha": "2026-06-11",
            "hora": "14:00"
        },

        {
            "equipo_local": "Paises Bajos",
            "equipo_visitante": "Japon",
            "fecha": "2026-06-11",
            "hora": "17:00"
        }

    ]

def import_matches_to_database():

    partidos = get_real_matches()

    conn = get_connection()

    cursor = conn.cursor()

    for partido in partidos:

        cursor.execute(
            """
            SELECT *
            FROM partidos
            WHERE equipo_local = ?
            AND equipo_visitante = ?
            AND fecha = ?
            """,
            (
                partido["equipo_local"],
                partido["equipo_visitante"],
                partido["fecha"]
            )
        )

        existe = cursor.fetchone()

        if not existe:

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
                    partido["equipo_local"],
                    partido["equipo_visitante"],
                    partido["fecha"],
                    partido["hora"]
                )
            )

    conn.commit()

    conn.close()

    return "Partidos importados correctamente"

def get_sample_results():

    return [

        {
            "equipo_local": "Mexico",
            "equipo_visitante": "Sudafrica",
            "marcador_local": 2,
            "marcador_visitante": 0,
            "estado": "finalizado"
        },

        {
            "equipo_local": "Paises Bajos",
            "equipo_visitante": "Japon",
            "marcador_local": 2,
            "marcador_visitante": 2,
            "estado": "finalizado"
        }

    ]

def update_results_from_api():

    resultados = get_real_results()

    conn = get_connection()

    cursor = conn.cursor()

    for resultado in resultados:

        cursor.execute(
            """
            UPDATE partidos
            SET
                marcador_local = ?,
                marcador_visitante = ?,
                estado = ?
            WHERE equipo_local = ?
            AND equipo_visitante = ?
            """,
            (
                resultado["marcador_local"],
                resultado["marcador_visitante"],
                resultado["estado"],
                resultado["equipo_local"],
                resultado["equipo_visitante"]
            )
        )

        if resultado["estado"] == "finalizado":

         print(
        f"Partido finalizado: "
        f"{resultado['equipo_local']} vs "
        f"{resultado['equipo_visitante']}"
    )
         
        # create_event(
#
#     1,
#
#     90,
#
#     "Final",
#
#     f"{resultado['equipo_local']} vs "
#     f"{resultado['equipo_visitante']} finalizó"
#
# )

        
    conn.commit()

    conn.close()

    recalculate_group_table()

    return "Resultados actualizados"


def recalculate_points():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM partidos
        WHERE estado = 'finalizado'
    """)

    partidos = cursor.fetchall()

    for partido in partidos:

        pronosticos = get_predictions_by_match(
            partido["id"]
        )

        for pronostico in pronosticos:

            puntos = (
                calculate_prediction_points(
                    pronostico,
                    partido
                )
            )

            update_user_points(
                pronostico["usuario_id"],
                1,
                puntos
            )

    conn.close()

    return "Puntos recalculados"

def get_real_matches():

    data = get_real_events()

    print(data["events"][0])

    if "events" not in data:

        return []

    partidos = []

    for evento in data["events"]:

        partido = {

            "equipo_local":
            evento.get(
                "strHomeTeam",
                "Pendiente"
            ),

            "equipo_visitante":
            evento.get(
                "strAwayTeam",
                "Pendiente"
            ),

            "fecha":
            evento.get(
                "dateEvent",
                ""
            ),

            "hora":
            "12:00"
        }

        partidos.append(
            partido
        )

    return partidos

def get_real_results():

    data = get_real_events()

    if "events" not in data:

        return []

    resultados = []

    for evento in data["events"]:

        if evento.get("strStatus") != "FT":

            continue

        resultados.append({

            "equipo_local":
            evento.get(
                "strHomeTeam",
                ""
            ),

            "equipo_visitante":
            evento.get(
                "strAwayTeam",
                ""
            ),

            "marcador_local":
            int(
                evento.get(
                    "intHomeScore",
                    0
                )
            ),

            "marcador_visitante":
            int(
                evento.get(
                    "intAwayScore",
                    0
                )
            ),

            "estado":
            "finalizado"

        })

    return resultados
