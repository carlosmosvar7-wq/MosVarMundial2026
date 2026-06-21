from collections import defaultdict

from app.services.prediction_service import (
    get_predictions_by_user
)

from app.services.match_service import (
    get_match_by_id
)

def calculate_user_group_table(
    usuario_id
):

    pronosticos = get_predictions_by_user(
        usuario_id
    )

    tabla = defaultdict(
        lambda: {
            "pj": 0,
            "pg": 0,
            "pe": 0,
            "pp": 0,
            "puntos": 0,
            "goles_favor": 0,
            "goles_contra": 0,
            "diferencia": 0
        }
    )

    for pronostico in pronosticos:

        partido = get_match_by_id(
            pronostico["partido_id"]
        )

        if not partido:

            continue

        local = partido["equipo_local"]

        visitante = partido["equipo_visitante"]

        goles_local = pronostico["goles_local"]

        goles_visitante = pronostico["goles_visitante"]

        if goles_local > goles_visitante:

            tabla[local]["pj"] += 1
            tabla[visitante]["pj"] += 1

            tabla[local]["pg"] += 1
            tabla[visitante]["pp"] += 1

            tabla[local]["puntos"] += 3

        elif goles_local < goles_visitante:

            tabla[local]["pj"] += 1
            tabla[visitante]["pj"] += 1

            tabla[visitante]["pg"] += 1
            tabla[local]["pp"] += 1

            tabla[visitante]["puntos"] += 3

        else:

            tabla[local]["pj"] += 1
            tabla[visitante]["pj"] += 1

            tabla[local]["pe"] += 1
            tabla[visitante]["pe"] += 1

            tabla[local]["puntos"] += 1
            tabla[visitante]["puntos"] += 1

        tabla[local]["goles_favor"] += goles_local

        tabla[local]["goles_contra"] += goles_visitante

        tabla[visitante]["goles_favor"] += goles_visitante

        tabla[visitante]["goles_contra"] += goles_local

        tabla[local]["diferencia"] = (

            tabla[local]["goles_favor"]

            -

            tabla[local]["goles_contra"]

        )

        tabla[visitante]["diferencia"] = (

            tabla[visitante]["goles_favor"]

            -

            tabla[visitante]["goles_contra"]

        )

    return tabla
