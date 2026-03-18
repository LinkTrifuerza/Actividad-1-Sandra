import pandas as pd
from sqlalchemy import create_engine

class ETLProcessor:
    def __init__(self, pg_uri, mysql_uri):
        self.pg_engine = create_engine(pg_uri)
        self.mysql_engine = create_engine(mysql_uri)

    def extract(self):
        """Extrae de las tablas"""
        df_clientes = pd.read_sql("SELECT * FROM clientes", self.pg_engine)
        df_ventas = pd.read_sql("SELECT * FROM ventas", self.mysql_engine)
        return df_clientes, df_ventas

    def transform(self, df_clientes, df_ventas):
        """Limpieza y union de datos."""
        # Unificamos fechas
        df_ventas['fecha'] = pd.to_datetime(df_ventas['fecha'])
        
        # Unión de las dos fuentes
        df_merged = pd.merge(df_ventas, df_clientes, left_on='id_cliente', right_on='id', how='inner')
        
        # Agregaciones (Métricas)
        total_gastado = df_merged.groupby(['id_cliente', 'nombre'])['monto'].sum().reset_index(name='Total_Gastado')
        df_final = pd.merge(df_merged, total_gastado, on=['id_cliente', 'nombre'])
        
        return df_final

    def load(self, df):
        """Carga final a CSV"""
        df.to_csv("resultado_integrado.csv", index=False)
        print(">>> Archivo 'resultado_integrado.csv' generado con éxito.")