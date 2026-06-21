import sqlite3

DATABASE = "mosvar.db"


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        apodo TEXT,
        correo TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        pais TEXT,
        ciudad TEXT,    
        foto TEXT,
        rol TEXT DEFAULT 'usuario'
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS salas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        codigo TEXT UNIQUE NOT NULL,
        descripcion TEXT,
        imagen TEXT,
        administrador_id INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios_salas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario_id INTEGER,
        sala_id INTEGER
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS partidos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    equipo_local TEXT NOT NULL,
    equipo_visitante TEXT NOT NULL,
    fecha TEXT,
    hora TEXT,
    estado TEXT DEFAULT 'pendiente',
    marcador_local INTEGER DEFAULT 0,
    marcador_visitante INTEGER DEFAULT 0
)
""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pronosticos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER NOT NULL,
    sala_id INTEGER NOT NULL,
    partido_id INTEGER NOT NULL,
    goles_local INTEGER NOT NULL,
    goles_visitante INTEGER NOT NULL,
    fecha_pronostico TEXT
)
""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS puntos_usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER NOT NULL,
    sala_id INTEGER NOT NULL,
    puntos INTEGER DEFAULT 0
)
""")
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS configuracion_sala (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    sala_id INTEGER,

    grupos_exacto INTEGER DEFAULT 5,

    grupos_ganador INTEGER DEFAULT 3,

    grupos_local INTEGER DEFAULT 1,

    grupos_visitante INTEGER DEFAULT 1,

    grupos_diferencia INTEGER DEFAULT 1,

    eliminatoria_exacto INTEGER DEFAULT 8,

    eliminatoria_ganador INTEGER DEFAULT 4,

    eliminatoria_local INTEGER DEFAULT 2,

    eliminatoria_visitante INTEGER DEFAULT 2,

    eliminatoria_diferencia INTEGER DEFAULT 2

)
""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ranking_vivo (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    usuario_id INTEGER,

    sala_id INTEGER,

    puntos INTEGER DEFAULT 0

)
""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS notificaciones (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    usuario_id INTEGER,

    titulo TEXT,

    mensaje TEXT,

    leida INTEGER DEFAULT 0,

    fecha TEXT

)
""")
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS posiciones_ranking (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    usuario_id INTEGER,

    sala_id INTEGER,

    posicion INTEGER,

    fecha TEXT

)
""")
    

    cursor.execute("""
         CREATE TABLE IF NOT EXISTS eventos_partido (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    partido_id INTEGER NOT NULL,

    minuto INTEGER NOT NULL,

    tipo TEXT NOT NULL,

    descripcion TEXT NOT NULL

)
""")
    
    cursor.execute("""
         CREATE TABLE IF NOT EXISTS grupos_mundial (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    grupo TEXT NOT NULL,

    pais TEXT NOT NULL,

    puntos INTEGER DEFAULT 0,

    goles_favor INTEGER DEFAULT 0,

    goles_contra INTEGER DEFAULT 0,

    diferencia INTEGER DEFAULT 0

)
""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS posiciones_usuario (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    usuario_id INTEGER NOT NULL,

    grupo TEXT NOT NULL,

    pais TEXT NOT NULL,

    posicion INTEGER NOT NULL

)
""")
    
    conn.commit()

    conn.close()
    
    
