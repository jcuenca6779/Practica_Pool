import time
import psycopg2
from psycopg2 import pool

# Configuración de la base de datos
DB_CONFIG = {
    "database": "Conexion",
    "user": "postgres",
    "password": "05092005sC",
    "host": "192.168.209.97",
    "port": "5432"
}

# ==========================================
# PRUEBA 1: SIN POOL (Conexión Dedicada)
# ==========================================
def consulta_sin_pool():
    conexion = psycopg2.connect(**DB_CONFIG)
    cursor = conexion.cursor()

    cursor.execute("SELECT 1;")
    cursor.fetchone()
    cursor.close()
    conexion.close()

# ==========================================
# PRUEBA 2: CON POOL DE CONEXIONES
# ==========================================
print("--- Inicializando el Pool de Conexiones ---")

db_pool = pool.SimpleConnectionPool(
    2,      # Mínimo de conexiones
    10,     # Máximo de conexiones
    **DB_CONFIG
)

def consulta_con_pool():
    conexion = None

    try:
        conexion = db_pool.getconn()
        cursor = conexion.cursor()

        cursor.execute("SELECT 1;")
        cursor.fetchone()

        cursor.close()

    except Exception as e:
        print(f"Error: {e}")

    finally:
        if conexion:
            db_pool.putconn(conexion)

# ==========================================
# MEDICIÓN DE RENDIMIENTO
# ==========================================
ITERACIONES = 400

print(f"\nEjecutando {ITERACIONES} consultas SIN POOL...")

inicio_sin_pool = time.time()

for _ in range(ITERACIONES):
    consulta_sin_pool()

fin_sin_pool = time.time()

tiempo_sin_pool = fin_sin_pool - inicio_sin_pool

print(f"Tiempo total SIN POOL: {tiempo_sin_pool:.4f} segundos")

print(f"\nEjecutando {ITERACIONES} consultas CON POOL...")

inicio_con_pool = time.time()

for _ in range(ITERACIONES):
    consulta_con_pool()

fin_con_pool = time.time()

tiempo_con_pool = fin_con_pool - inicio_con_pool

print(f"Tiempo total CON POOL: {tiempo_con_pool:.4f} segundos")

mejora = tiempo_sin_pool / tiempo_con_pool

print(f"\n¡El Pool de conexiones fue aproximadamente {mejora:.1f} veces más rápido!")

# Cerrar todas las conexiones del pool
db_pool.closeall()