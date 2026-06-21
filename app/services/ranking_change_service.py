from app.services.notification_service import (
    create_notification
)

from app.services.ranking_position_service import (
    get_last_position,
    save_position
)

def check_position_change(
    usuario_id,
    sala_id,
    nueva_posicion
):

    anterior = get_last_position(
        usuario_id,
        sala_id
    )

    save_position(
        usuario_id,
        sala_id,
        nueva_posicion
    )

    if nueva_posicion == 1:

        create_notification(
            usuario_id,
            "Nuevo Líder",
            "¡Felicitaciones! Ahora ocupas el primer lugar de la sala."
        )

    elif nueva_posicion == 2:

        create_notification(
            usuario_id,
            "Top 3",
            "Ahora ocupas la posición #2."
        )

    elif nueva_posicion == 3:

        create_notification(
            usuario_id,
            "Top 3",
            "Entraste al Top 3 de la sala."
        )

    if not anterior:

        return "nuevo"

    posicion_anterior = anterior["posicion"]

    if nueva_posicion < posicion_anterior:

        create_notification(
            usuario_id,
            "Subiste en el Ranking",
            f"Ahora estás en la posición #{nueva_posicion}"
        )

        return "subio"

    elif nueva_posicion > posicion_anterior:

        return "bajo"

    return "igual"
