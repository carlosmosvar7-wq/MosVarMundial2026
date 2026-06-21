from database.database import get_connection


def create_user(
    nombre,
    apodo,
    correo,
    password,
    pais,
    ciudad
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO usuarios
        (
            nombre,
            apodo,
            correo,
            password,
            pais,
            ciudad
        )
        VALUES
        (?, ?, ?, ?, ?, ?)
    """,
    (
        nombre,
        apodo,
        correo,
        password,
        pais,
        ciudad
    ))

    conn.commit()

    conn.close()
def get_user_by_email(correo):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM usuarios
        WHERE correo = ?
        """,
        (correo,)
    )

    usuario = cursor.fetchone()

    conn.close()

    return usuario

from database.database import get_connection


def get_user_by_id(
    usuario_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM usuarios
        WHERE id = ?
        """,
        (
            usuario_id,
        )
    )

    usuario = cursor.fetchone()

    conn.close()

    return usuario


def is_super_admin(
    usuario_id
):

    usuario = get_user_by_id(
        usuario_id
    )

    if not usuario:

        return False

    return (
        usuario["rol"]
        ==
        "super_admin"
    )
    
def get_all_users():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM usuarios
        ORDER BY nombre
    """)

    usuarios = cursor.fetchall()

    conn.close()

    return usuarios
