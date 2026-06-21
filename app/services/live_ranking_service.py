from database.database import get_connection


from app.services.score_service import (
    calculate_points
)

from app.services.ranking_change_service import (
    check_position_change
)


def clear_live_ranking():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM ranking_vivo
    """)

    conn.commit()

    conn.close()


def save_live_points(
    usuario_id,
    sala_id,
    puntos
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO ranking_vivo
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


def get_live_ranking(
    sala_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
    usuarios.id,
    usuarios.nombre,
    ranking_vivo.puntos

        FROM ranking_vivo

        INNER JOIN usuarios
        ON usuarios.id = ranking_vivo.usuario_id

        WHERE ranking_vivo.sala_id = ?

        ORDER BY ranking_vivo.puntos DESC
        """,
        (
            sala_id,
        )
    )

    ranking = cursor.fetchall()

    conn.close()

    return ranking

from app.services.prediction_service import (
    get_predictions_by_match
)

def calculate_live_positions(
    sala_id
):

    ranking = get_live_ranking(
        sala_id
    )

    posiciones = []

    posicion = 1

    for usuario in ranking:

      posiciones.append({

        "usuario_id": usuario["id"],

        "nombre": usuario["nombre"],

        "puntos": usuario["puntos"],

        "posicion": posicion

    })

    posicion += 1

    return posiciones


def generate_live_ranking(
    partido_id,
    marcador_local,
    marcador_visitante,
    sala_id=1
):

    clear_live_ranking()

    pronosticos = get_predictions_by_match(
        partido_id
    )

    for pronostico in pronosticos:

        
    
        puntos = calculate_points(

    marcador_local,

    marcador_visitante,

    pronostico["goles_local"],

    pronostico["goles_visitante"]

) 

        save_live_points(
            pronostico["usuario_id"],
            sala_id,
            puntos
        )

        ranking_actual = calculate_live_positions(
    sala_id
)

    for posicion in ranking_actual:

      usuario = posicion["nombre"]

    puesto = posicion["posicion"]

    print(
        f"{usuario} está en posición #{puesto}"
    )  

    print(
    f"Puntos: {posicion['puntos']}"
) 
    
        
    check_position_change(
            pronostico["usuario_id"],
           sala_id,
             posicion["posicion"]
      )

        