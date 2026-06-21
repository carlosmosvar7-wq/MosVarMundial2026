from app.services.config_service import (
    get_room_config
)

def calculate_points(

    real_local,
    real_visitante,

    pred_local,
    pred_visitante,

    sala_id=1,
    fase="grupos"

):

    config = get_room_config(
        sala_id
    )

    if not config:

        return 0

    if fase == "grupos":

        puntos_exacto = config["grupos_exacto"]

        puntos_ganador = config["grupos_ganador"]

        puntos_local = config["grupos_local"]

        puntos_visitante = config["grupos_visitante"]

        puntos_diferencia = config["grupos_diferencia"]

    else:

        puntos_exacto = config["eliminatoria_exacto"]

        puntos_ganador = config["eliminatoria_ganador"]

        puntos_local = config["eliminatoria_local"]

        puntos_visitante = config["eliminatoria_visitante"]

        puntos_diferencia = config["eliminatoria_diferencia"]

    puntos = 0

    if (
        real_local == pred_local
        and
        real_visitante == pred_visitante
    ):

        puntos += puntos_exacto

    real_resultado = 0

    pred_resultado = 0

    if real_local > real_visitante:

        real_resultado = 1

    elif real_local < real_visitante:

        real_resultado = 2

    if pred_local > pred_visitante:

        pred_resultado = 1

    elif pred_local < pred_visitante:

        pred_resultado = 2

    if real_resultado == pred_resultado:

        puntos += puntos_ganador

    if real_local == pred_local:

        puntos += puntos_local

    if real_visitante == pred_visitante:

        puntos += puntos_visitante

    if (
        real_local - real_visitante
        ==
        pred_local - pred_visitante
    ):

        puntos += puntos_diferencia

    return puntos

def test_score():

    return calculate_points(
        2,
        0,
        4,
        0
    )
