from flask import Blueprint
from flask import render_template
from flask import request
from flask import session



from app.services.group_table_service import (
    get_group_table,
    get_user_positions,
    load_sample_groups
)

from app.services.user_group_table_service import (
    calculate_user_group_table
)

from app.services.api_football_service import (
    get_world_cup_matches
)

from app.services.api_football_service import (
    get_world_cup
)

from app.services.api_football_service import (
    test_api_connection
)

from app.services.live_ranking_service import (
    generate_live_ranking,
    get_live_ranking,
    calculate_live_positions
)

from app.services.live_ranking_service import (
    get_live_ranking
)

from app.services.notification_service import (
    create_notification,
    get_notifications
)

from app.services.event_service import (
    create_event,
    get_events_by_match
)


from app.services.config_service import (
    create_room_config,
    get_room_config,
    config_exists
)


from app.services.prediction_service import (
    create_prediction,
    create_historical_prediction,
    get_predictions_by_match,
    get_predictions_with_users,
    prediction_exists,
    get_all_predictions,
    get_predictions_by_user
)

from app.services.points_service import (
    update_user_points,
    calculate_prediction_points
)
from app.services.ranking_service import (
    get_ranking,
    update_user_points,
    get_leader,
    get_leader_name
)

from app.services.api_service import (
    test_connection,
    get_sample_matches,
    import_matches_to_database,
    update_results_from_api,
    recalculate_points,
    get_real_events,
    get_real_matches

)

from app.services.match_service import (
    create_match,
    get_matches,
    get_match_by_id,
    update_match_result,
    prediction_is_open,
    match_started,
    predictions_open,
    get_countdown,
    get_match_status,
    get_flag
    
)

from app.services.user_service import (
    create_user,
    get_user_by_email,
    get_all_users,
    is_super_admin
)

from app.services.room_service import (
    create_room,
    generate_room_code,
    get_rooms,
    get_room_by_code,
    join_room,
    get_room_members
)

user_bp = Blueprint(
    "user_bp",
    __name__
)

@user_bp.route(
    "/my-predictions"
)
def my_predictions():

    pronosticos = (
        get_predictions_by_user(
            session["usuario_id"]
        )
    )

    return render_template(
        "pages/my_predictions.html",
        pronosticos=pronosticos
    )

@user_bp.route(
    "/worldcup-matches"
)
def worldcup_matches():

    return get_world_cup_matches()

@user_bp.route(
    "/worldcup-test"
)
def worldcup_test():

    return get_world_cup()

@user_bp.route(
    "/result-match/<int:partido_id>",
    methods=["GET", "POST"]
)

def result_match(partido_id):

    partido = get_match_by_id(
        partido_id
    )

    lider_antes = get_leader_name(
        1
    )

    if request.method == "POST":

        marcador_local = int(
            request.form["marcador_local"]
        )

        marcador_visitante = int(
            request.form["marcador_visitante"]
        )

        update_match_result(
            partido_id,
            marcador_local,
            marcador_visitante
        )

        partido = get_match_by_id(
            partido_id
        )

        pronosticos = get_predictions_by_match(
            partido_id
        )

        for pronostico in pronosticos:

            puntos = calculate_prediction_points(
                pronostico,
                partido
            )

            update_user_points(
                pronostico["usuario_id"],
                1,
                puntos
            )

        lider_despues = get_leader_name(
            1
        )

        if (
            lider_antes
            and
            lider_despues
            and
            lider_antes != lider_despues
        ):

            create_notification(

                session["usuario_id"],

                "🏆 Nuevo Líder",

                f"{lider_despues} lidera la sala"

            )

        return """
        <h2>Resultado guardado correctamente</h2>
        """

    return render_template(
        "pages/result_match.html",
        partido=partido
    )

@user_bp.route(
    "/login",
    methods=["GET", "POST"]
)

def login():

    if request.method == "POST":

        correo = request.form["correo"]

        password = request.form["password"]

        usuario = get_user_by_email(
            correo
        )

        if usuario:

            if usuario["password"] == password:

                session["usuario_id"] = (
                    usuario["id"]
                )

                session["nombre"] = (
                    usuario["nombre"]
                )

                session["rol"] = (
                    usuario["rol"]
                )

                return f"""
                <h2>
                Bienvenido
                {usuario['nombre']}
                </h2>
                """

        return """
        <h2>
        Correo o contraseña incorrectos
        </h2>
        """

    return render_template(
        "pages/login.html"
    )

@user_bp.route(
    "/create-room",
    methods=["GET", "POST"]
)
def create_room_page():

    if request.method == "POST":

        nombre = request.form["nombre"]

        descripcion = request.form["descripcion"]

        codigo = generate_room_code()

        create_room(
            nombre,
            codigo,
            descripcion,
            1
        )

        return f"""
        <h2>Sala creada correctamente</h2>
        <h3>Código: {codigo}</h3>
        """

    return render_template(
        "pages/create_room.html"
    )
@user_bp.route("/rooms")
def rooms():

    salas = get_rooms()

    return render_template(
        "pages/rooms.html",
        salas=salas
    )
@user_bp.route(
    "/join-room",
    methods=["GET", "POST"]
)
def join_room_page():

    if request.method == "POST":

        codigo = request.form["codigo"]

        sala = get_room_by_code(
            codigo
        )

        if sala:

            join_room(
                1,
                sala["id"]
            )

            return f"""
            <h2>Te uniste correctamente</h2>
            <h3>{sala['nombre']}</h3>
            """

        return """
        <h2>Código no encontrado</h2>
        """

    return render_template(
        "pages/join_room.html"
    )
@user_bp.route(
    "/room-members/<int:sala_id>"
)
def room_members(sala_id):

    miembros = get_room_members(
        sala_id
    )

    return render_template(
        "pages/room_members.html",
        miembros=miembros
    )
@user_bp.route("/profile")
def profile():

    if "usuario_id" not in session:

        return """
        <h2>Debes iniciar sesión</h2>
        """

    return f"""
    <h1>Perfil Usuario</h1>

    <h2>ID: {session['usuario_id']}</h2>

    <h2>Nombre: {session['nombre']}</h2>
    """
@user_bp.route(
    "/create-match",
    methods=["GET", "POST"]
)
def create_match_page():

    if request.method == "POST":

        equipo_local = request.form["equipo_local"]

        equipo_visitante = request.form["equipo_visitante"]

        fecha = request.form["fecha"]

        hora = request.form["hora"]

        create_match(
            equipo_local,
            equipo_visitante,
            fecha,
            hora
        )

        return """
        <h2>Partido creado correctamente</h2>
        """

    return render_template(
        "pages/create_match.html"
    )

@user_bp.route("/matches")
def matches():

    partidos = get_matches()

    partidos_con_contador = []

    for partido in partidos:

        contador = get_countdown(
            partido["fecha"],
            partido["hora"] 
        )
        estado_visual = get_match_status(
    partido["fecha"],
    partido["hora"]
)

        partidos_con_contador.append({

            "id": partido["id"],

            "equipo_local":
            partido["equipo_local"],

            "bandera_local":
get_flag(
    partido["equipo_local"]
),

            "equipo_visitante":
            partido["equipo_visitante"],

            "bandera_visitante":
get_flag(
    partido["equipo_visitante"]
),

            "fecha":
            partido["fecha"],

            "hora":
            partido["hora"],

            "estado":
            partido["estado"],

            "contador":
            contador,

            "estado_visual":
             estado_visual,

            "marcador_local":
            partido["marcador_local"],

            "marcador_visitante":
partido["marcador_visitante"],

"ya_pronosticado":
prediction_exists(
    session["usuario_id"],
    partido["id"]
)
if "usuario_id" in session
else False

             })

    return render_template(
        "pages/matches.html",
        partidos=partidos_con_contador
    )


from datetime import datetime

@user_bp.route(
    "/prediction/<int:partido_id>",
    methods=["GET", "POST"]
)
def prediction(partido_id):

    partido = get_match_by_id(
        partido_id
    )

    if not prediction_is_open(
    partido["fecha"],
    partido["hora"]
):

       return """
              <h2>
                   Pronósticos cerrados
                     </h2>
                    """

    if request.method == "POST":

        goles_local = int(
            request.form["goles_local"]
        )

        goles_visitante = int(
            request.form["goles_visitante"]
        )
        if prediction_exists(
               session["usuario_id"],
                   partido_id
                    ):

                return """
                  <h2>
                 Ya realizaste un pronóstico
                   para este partido
                   </h2>
                     """
        
        create_prediction(
    session["usuario_id"],
    1,
    partido_id,
    goles_local,
    goles_visitante,
    datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )
)
        
        create_notification(
    session["usuario_id"],
    "Pronóstico Guardado",
    "Tu pronóstico fue registrado correctamente."
)
        

        return """
        <h2>Pronóstico guardado correctamente</h2>
        """

    return render_template(
        "pages/prediction.html",
        partido=partido
    )


@user_bp.route("/ranking")
def ranking():

    sala_id = session.get(
    "sala_id",
    1
)

    ranking = get_ranking(
        sala_id
    )

    lider = get_leader(
        sala_id
    )

    return render_template(
        "pages/ranking.html",
        ranking=ranking,
        lider=lider
    )


@user_bp.route(
    "/match-predictions/<int:partido_id>"
)
def match_predictions(
    partido_id
):

    partido = get_match_by_id(
        partido_id
    )

    if not match_started(
        partido["fecha"],
        partido["hora"]
    ):

        return """
        <h2>
        Los pronósticos aún están ocultos
        </h2>
        """

    pronosticos = get_predictions_with_users(
        partido_id
    )

    return render_template(
        "pages/match_predictions.html",
        pronosticos=pronosticos
    )
@user_bp.route("/api-test")
def api_test():

    return test_connection()
    
@user_bp.route("/matches-api")
def matches_api():

    partidos = get_sample_matches()

    return {
        "partidos": partidos
    }

@user_bp.route("/import-matches")
def import_matches():

    return import_matches_to_database()
   
@user_bp.route(
    "/sync-results"
)
def sync_results():

    return update_results_from_api()

@user_bp.route(
    "/recalculate-points"
)
def recalculate_points_route():

    return recalculate_points()

@user_bp.route(
    "/update-worldcup"
)
def update_worldcup():

    import_matches_to_database()

    update_results_from_api()

    recalculate_points()

    return """
    <h2>
    Mundial sincronizado correctamente
    </h2>
    """
@user_bp.route(
    "/real-events"
)
def real_events():

    return get_real_events()

@user_bp.route(
    "/real-matches"
)
def real_matches():

    return {
        "partidos":
        get_real_matches()
    }

@user_bp.route(
    "/room-config",
    methods=["GET", "POST"]
)
def room_config():

    if request.method == "POST":

        if config_exists(1):

         return """
    <h2>
    La configuración ya existe
    y no puede modificarse
    </h2>
    """

        create_room_config(

            1,

            int(request.form["grupos_exacto"]),
            int(request.form["grupos_ganador"]),
            int(request.form["grupos_local"]),
            int(request.form["grupos_visitante"]),
            int(request.form["grupos_diferencia"]),

            int(request.form["eliminatoria_exacto"]),
            int(request.form["eliminatoria_ganador"]),
            int(request.form["eliminatoria_local"]),
            int(request.form["eliminatoria_visitante"]),
            int(request.form["eliminatoria_diferencia"])
        )

        return """
        <h2>
        Configuración guardada correctamente
        </h2>
        """

    return render_template(
        "pages/room_config.html"
    )

@user_bp.route(
    "/notifications"
)

def notifications():

    usuario_id = session.get(
        "usuario_id"
    )

    if not usuario_id:

        return """
        <h2>
        Debes iniciar sesión
        para ver tus notificaciones
        </h2>
        """

    notificaciones = get_notifications(
        usuario_id
    )

    return render_template(
        "pages/notifications.html",
        notificaciones=notificaciones
    )

@user_bp.route(
    "/live-ranking"
)

def live_ranking():

    ranking = calculate_live_positions(
        1
    )

    return render_template(
        "pages/live_ranking.html",
        ranking=ranking
    )

@user_bp.route(
    "/test-live-ranking"
)
def test_live_ranking():

    generate_live_ranking(
        1,
        1,
        0
    )

    return """
    <h2>
    Ranking vivo generado
    </h2>
    """

@user_bp.route(
    "/historical-prediction",
    methods=["GET", "POST"]
)
def historical_prediction():

    if "usuario_id" not in session:

        return """
        <h2>Debes iniciar sesión</h2>
        """

    if not is_super_admin(
        session["usuario_id"]
    ):

        return """
        <h2>
        Acceso denegado
        </h2>
        """

    usuarios = get_all_users()

    partidos = get_matches()

    if request.method == "POST":

        usuario_id = int(
            request.form["usuario_id"]
        )

        partido_id = int(
            request.form["partido_id"]
        )

        goles_local = int(
            request.form["goles_local"]
        )

        goles_visitante = int(
            request.form["goles_visitante"]
        )

        if prediction_exists(
            usuario_id,
            partido_id
        ):

            return """
            <h2>
            Este usuario ya tiene
            un pronóstico registrado
            para este partido
            </h2>
            """

        create_historical_prediction(
    usuario_id,
    1,
    partido_id,
    goles_local,
    goles_visitante
        )

        return """
        <h2>
        Pronóstico histórico guardado correctamente
        </h2>
        """

    return render_template(
        "pages/historical_prediction.html",
        usuarios=usuarios,
        partidos=partidos
    )

@user_bp.route(
    "/historical-list"
)
def historical_list():

    if "usuario_id" not in session:

        return "Debes iniciar sesión"

    if not is_super_admin(
        session["usuario_id"]
    ):

        return "Acceso denegado"

    pronosticos = get_all_predictions()

    return render_template(
        "pages/historical_list.html",
        pronosticos=pronosticos
    )

@user_bp.route(
    "/test-event"
)
def test_event():

    create_event(

        1,

        15,

        "⚽ Gol",

        "Gol de prueba"

    )

    return """
    <h2>
    Evento creado correctamente
    </h2>
    """

@user_bp.route(
    "/match-events/<int:partido_id>"
)

def match_events(
    partido_id
):

    eventos = get_events_by_match(
        partido_id
    )

    html = """
    <h1>
    Eventos del Partido
    </h1>
    """

    for evento in eventos:

        html += f"""
        <p>
        Min {evento['minuto']}
        -
        {evento['tipo']}
        -
        {evento['descripcion']}
        </p>
        """

    return html

@user_bp.route(
    "/create-event/<int:partido_id>",
    methods=["GET", "POST"]
)
def create_match_event(
    partido_id
):

    if request.method == "POST":

        minuto = int(
            request.form["minuto"]
        )

        tipo = request.form["tipo"]

        descripcion = request.form[
            "descripcion"
        ]

        create_event(

            partido_id,

            minuto,

            tipo,

            descripcion

        )

        return """
        <h2>
        Evento registrado
        correctamente
        </h2>
        """

    return render_template(
        "pages/create_event.html",
        partido_id=partido_id
    )

@user_bp.route(
    "/test-api-football"
)
def test_api_football():

    resultado = (
        test_api_connection()
    )

    return str(resultado)

@user_bp.route(
    "/group-table/<grupo>"
)
def group_table(
    grupo
):

    equipos = get_group_table(
        grupo
    )

    html = f"""
    <h1>
    Grupo {grupo}
    </h1>
    """

    posicion = 1

    for equipo in equipos:

        html += f"""
        <p>
        {posicion}. {equipo['pais']}
        -
        {equipo['puntos']} pts
        </p>
        """

        posicion += 1

    return html

@user_bp.route(
    "/my-group-table/<grupo>"
)
def my_group_table(
    grupo
):

    usuario_id = 1

    posiciones = get_user_positions(
        usuario_id,
        grupo
    )

    html = f"""
    <h1>
    Mi Grupo {grupo}
    </h1>
    """

    for posicion in posiciones:

        html += f"""
        <p>
        {posicion['posicion']}.
        {posicion['pais']}
        </p>
        """

    return html

@user_bp.route(
    "/compare-group/<grupo>"
)
def compare_group(
    grupo
):

    usuario_id = 1

    tabla_real = get_group_table(
        grupo
    )

    tabla_usuario = get_user_positions(
        usuario_id,
        grupo
    )

    html = f"""
    <h1>
    Comparación Grupo {grupo}
    </h1>

    <h2>
    🏆 Tabla Oficial
    </h2>
    """

    posicion = 1

    for equipo in tabla_real:

        html += f"""
        <p>
        {posicion}.
        {equipo['pais']}
        </p>
        """

        posicion += 1

    html += """
    <hr>

    <h2>
    🎯 Mi Pronóstico
    </h2>
    """

    for equipo in tabla_usuario:

        html += f"""
        <p>
        {equipo['posicion']}.
        {equipo['pais']}
        </p>
        """

    return html

@user_bp.route(
    "/load-groups"
)
def load_groups():

    return load_sample_groups()

@user_bp.route(
    "/user-table/<int:usuario_id>"
)

def user_table(
    usuario_id
):

    tabla = calculate_user_group_table(
        usuario_id
    )
    print(tabla)

    equipos = sorted(

        tabla.items(),

        key=lambda x: (

            x[1]["puntos"],

            x[1]["diferencia"]

        ),

        reverse=True

    )

    html = """
    <h1>
    Tabla Pronosticada
    </h1>
    """

    posicion = 1

    for nombre, datos in equipos:

        html += f"""
        <p>
        <b>{posicion}. {nombre}</b>

        <br>

        PTS: {datos['puntos']}

        <br>

        GF: {datos['goles_favor']}

        <br>

        GC: {datos['goles_contra']}

        <br>

        DG: {datos['diferencia']}
        </p>

        <hr>    
        """

        posicion += 1

    return html

@user_bp.route(
    "/compare-table/<int:usuario_id>"
)

def compare_table(
    usuario_id
):

    from app.services.user_group_table_service import (
        calculate_user_group_table
    )

    from database.database import (
        get_connection
    )

    tabla_usuario = (
        calculate_user_group_table(
            usuario_id
        )
    )

    conn = get_connection()

    cursor = conn.cursor()

    html = """
    <h1>
    Comparación de Tablas
    </h1>

    <hr>

    <h2>
    Tabla Oficial
    </h2>
    """

    grupos_mundial = [

        "A",
        "B"

    ]

    for letra in grupos_mundial:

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
                letra,
            )
        )

        equipos_grupo = cursor.fetchall()

        html += f"""
        <h3>
        Grupo {letra}
        </h3>
        """

        posicion = 1

        for equipo in equipos_grupo:

            html += f"""
            <p>

            <b>
            {posicion}. {equipo['pais']}
            </b>

            <br>

            PTS: {equipo['puntos']}

            <br>

            GF: {equipo['goles_favor']}

            <br>

            GC: {equipo['goles_contra']}

            <br>

            DG: {equipo['diferencia']}

            </p>

            <hr>
            """

            posicion += 1

    conn.close()

    html += """
    <h2>
    Tabla Pronosticada
    </h2>
    """

    equipos = sorted(

        tabla_usuario.items(),

        key=lambda x: (

            x[1]["puntos"],

            x[1]["diferencia"]

        ),

        reverse=True

    )

    posicion = 1

    for nombre, datos in equipos:

        html += f"""
        <p>

        <b>{posicion}. {nombre}</b>

        <br>

        PJ: {datos['pj']}

        <br>

        PG: {datos['pg']}

        <br>

        PE: {datos['pe']}

        <br>

        PP: {datos['pp']}

        <br>

        PTS: {datos['puntos']}

        <br>

        GF: {datos['goles_favor']}

        <br>

        GC: {datos['goles_contra']}

        <br>

        DG: {datos['diferencia']}

        </p>

        <hr>
        """

        posicion += 1

    return html


@user_bp.route(
    "/groups"
)

def groups():

    from database.database import get_connection

    conn = get_connection()

    cursor = conn.cursor()

    html = """
    <h1>
    Grupos Mundial
    </h1>
    """

    grupos_mundial = [

        "A",
        "B"

    ]

    for letra in grupos_mundial:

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
                letra,
            )
        )

        equipos = cursor.fetchall()

        html += f"""
        <h2>
        Grupo {letra}
        </h2>
        """

        posicion = 1

        for equipo in equipos:

            html += f"""
            <p>

            <b>
            {posicion}. {equipo['pais']}
            </b>

            <br>

            PTS: {equipo['puntos']}

            <br>

            GF: {equipo['goles_favor']}

            <br>

            GC: {equipo['goles_contra']}

            <br>

            DG: {equipo['diferencia']}

            </p>

            <hr>
            """

            posicion += 1

    conn.close()

    return html
