import os
from dotenv import load_dotenv
import pandas as pd
from sqlalchemy import create_engine

# Cargar variables de entorno de .env (si existe)
load_dotenv()

# Datos crudos de ejemplo (temporal, reemplazar por extracción real)
DATOS_CRUDOS_INTERNET = [
    {"team_id": 1, "name": "Colombia", "group_letter": "A"},
    {"team_id": 2, "name": "Argentina", "group_letter": "A"},
    {"team_id": 3, "name": "Alemania", "group_letter": "B"},
    {"team_id": 1, "name": "Colombia", "group_letter": "A"}  # Dato duplicado a propósito
]


def extraer() -> pd.DataFrame:
    """Simula la extracción de datos crudos y devuelve un DataFrame."""
    return pd.DataFrame(DATOS_CRUDOS_INTERNET)


def transformar(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Limpia el DataFrame eliminando duplicados y normalizando texto."""
    df = dataframe.copy()
    df['name'] = df['name'].str.strip()
    df['group_letter'] = df['group_letter'].str.strip().str.upper()
    return df.drop_duplicates()


def cargar_datos_db(dataframe: pd.DataFrame):
    """Carga el DataFrame en la tabla `teams` de PostgreSQL usando SQLAlchemy.

    Espera que exista la variable de entorno `DATABASE_URL`, por ejemplo:
    postgresql://user:password@localhost:5432/mundial_db
    """
    print("\n--- 3. INICIANDO FASE DE CARGA (LOAD) ---")
    database_url = os.getenv('DATABASE_URL')
    if not database_url:
        print("No se encontró la variable de entorno 'DATABASE_URL'. Usa .env o configura la variable de entorno.")
        return

    try:
        engine = create_engine(database_url)
        print("Conectando a PostgreSQL...")
        # Usamos pandas.to_sql para insertar los registros en bloque.
        with engine.begin() as conn:
            dataframe.to_sql('teams', con=conn, if_exists='append', index=False, method='multi')

        print("Registros insertados correctamente en la tabla 'teams'.")
    except Exception as error:
        print(f"Error al conectar o insertar en la base de datos: {error}")


if __name__ == "__main__":
    print("--- 1. DATOS EXTRAÍDOS ---")
    print(DATOS_CRUDOS_INTERNET)

    df_equipos = extraer()
    print("\n--- 2. DATOS EN TABLA DE PANDAS ---")
    print(df_equipos)

    df_equipos_limpios = transformar(df_equipos)
    print("\n--- DATOS LISTOS PARA CARGAR ---")
    print(df_equipos_limpios)

    cargar_datos_db(df_equipos_limpios)
