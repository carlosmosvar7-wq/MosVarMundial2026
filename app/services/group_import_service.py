from database.database import (
    get_connection
)


def import_worldcup_groups():

    grupos = [

        ("A","Mexico"),
        ("A","South Africa"),
        ("A","South Korea"),
        ("A","Czech Republic"),

        ("B","Brazil"),
        ("B","Morocco"),
        ("B","Canada"),
        ("B","Paraguay")

    ]

    conn = get_connection()

    cursor = conn.cursor()

    for grupo, pais in grupos:

        cursor.execute(
            """
            INSERT INTO grupos_mundial
            (
                grupo,
                pais
            )
            VALUES
            (?, ?)
            """,
            (
                grupo,
                pais
            )
        )

    conn.commit()

    conn.close()

    return "Grupos importados"
