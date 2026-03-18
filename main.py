import pandas as pd
import numpy as np
from sqlalchemy import create_engine
from config import get_pg_uri, get_mysql_uri # Importamos la conexión
from etl_process import ETLProcessor

def cargar_datos_iniciales():
    """Crea las tablas directamente en pgAdmin y MySQL Workbench."""
    engine_pg = create_engine(get_pg_uri())
    engine_my = create_engine(get_mysql_uri())

    print("Conectando y creando tablas ..")

    # 500 Clientes -> PostgreSQL
    clientes = pd.DataFrame({
        'id': range(1, 501),
        'nombre': [f'Cliente_{i}' for i in range(1, 501)],
        'ciudad': np.random.choice(['Bogotá', 'Lima', 'CDMX', 'Madrid'], 500)
    })
    clientes.to_sql('clientes', engine_pg, if_exists='replace', index=False)

    # 3000 Ventas -> MySQL
    ventas = pd.DataFrame({
        'id_venta': range(1, 3001),
        'id_cliente': np.random.randint(1, 501, 3000),
        'monto': np.random.uniform(10.0, 500.0, 3000),
        'fecha': pd.date_range(start='2024-01-01', periods=3000, freq='h').astype(str)
    })
    ventas.to_sql('ventas', engine_my, if_exists='replace', index=False)

if __name__ == "__main__":
    try:
        # 1. Llenar dbs
        cargar_datos_iniciales()
        
        # 2. Ejecutar el proceso ETL
        etl = ETLProcessor(get_pg_uri(), get_mysql_uri())
        c, v = etl.extract()
        datos_transformados = etl.transform(c, v)
        etl.load(datos_transformados)
        
        print("\nPROCESO FINALIZADO")
    except Exception as e:
        print(f"Error: {e}")