from database.database import get_connection

from datetime import datetime


def create_notification(
    usuario_id,
    titulo,
    mensaje
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO notificaciones
        (
            usuario_id,
            titulo,
            mensaje,
            fecha
        )
        VALUES
        (?, ?, ?, ?)
        """,
        (
            usuario_id,
            titulo,
            mensaje,
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        )
    )

    conn.commit()

    conn.close()


def get_notifications(
    usuario_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM notificaciones
        WHERE usuario_id = ?
        ORDER BY id DESC
        """,
        (
            usuario_id,
        )
    )

    notificaciones = cursor.fetchall()

    conn.close()

    return notificaciones
