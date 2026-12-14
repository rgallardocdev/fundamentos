import pandas as pd
from sqlalchemy import create_engine, inspect

# Configura tus datos de conexión
usuario = "root"
password = "alfred"
host = "localhost:3306"
base_datos = "alfred"

# Crear conexión
engine = create_engine(f"mysql+pymysql://{usuario}:{password}@{host}/{base_datos}")
inspector = inspect(engine)

# Obtener lista de todas las tablas
tablas = inspector.get_table_names()

# Crear el archivo Excel con una hoja por tabla
with pd.ExcelWriter(f"{base_datos}_completo.xlsx", engine="openpyxl") as writer:
    for tabla in tablas:
        df = pd.read_sql_table(tabla, engine)
        # Excel limita los nombres de hojas a 31 caracteres
        df.to_excel(writer, sheet_name=tabla[:31], index=False)

print("¡Archivo Excel generado con éxito!")
