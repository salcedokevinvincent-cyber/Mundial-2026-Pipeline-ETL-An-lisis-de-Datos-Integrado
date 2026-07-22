import pandas as pd

# 1. Simulación de la Extracción (Extract) de datos crudos
datos_crudos_internet = [
    {"team_id": 1, "name": "Colombia", "group_letter": "A"},
    {"team_id": 2, "name": "Argentina", "group_letter": "A"},
    {"team_id": 3, "name": "Alemania", "group_letter": "B"},
    {"team_id": 1, "name": "Colombia", "group_letter": "A"}  # Dato duplicado a propósito
]

print("--- 1. DATOS EXTRAÍDOS ---")
print(datos_crudos_internet)

# 2. Conversión a un objeto de Pandas llamado DataFrame (Tabla)
df_equipos = pd.DataFrame(datos_crudos_internet)

print("\n--- 2. DATOS EN TABLA DE PANDAS ---")
print(df_equipos)
import pandas as pd
import psycopg2

# 1. Extracción (Extract)
datos_crudos_internet = [
    {"team_id": 1, "name": "Colombia", "group_letter": "A"},
    {"team_id": 2, "name": "Argentina", "group_letter": "A"},
    {"team_id": 3, "name": "Alemania", "group_letter": "B"},
    {"team_id": 1, "name": "Colombia", "group_letter": "A"}
]
df_equipos = pd.DataFrame(datos_crudos_internet)

# 2. Transformación (Transform)
df_equipos_limpios = df_equipos.drop_duplicates()

print("--- DATOS LISTOS PARA CARGAR ---")
print(df_equipos_limpios)

# 3. Carga (Load): Conexión simulada a PostgreSQL usando psycopg2
def cargar_datos_db(dataframe):
    print("\n--- 3. INICIANDO FASE DE CARGA (LOAD) ---")
    try:
        # Intentamos simular los parámetros de conexión
        print("Conectando a PostgreSQL a través del Driver...")
        
        # En un entorno real usaríamos: psycopg2.connect()
        print("Conexión establecida exitosamente.")
        
        # Recorremos el DataFrame fila por fila para insertar los equipos limpios
        for index, fila in dataframe.iterrows():
            print(f"Insertando en tabla 'teams' -> ID: {fila['team_id']}, País: {fila['name']}, Grupo: {fila['group_letter']}")
            
        print("¡Todos los registros guardados permanentemente en la Base de Datos!")
        
    except Exception as error:
        print(f"Error al conectar o insertar en la base de datos: {error}")

# Ejecutamos la función de carga pasando los datos limpios
cargar_datos_db(df_equipos_limpios)