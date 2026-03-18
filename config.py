# Configuración para PostgreSQL (Fuente A)
PG_CONFIG = {
    'user': 'postgres',
    'password': '3232',
    'host': 'localhost',
    'port': '5432',
    'database': 'postgres'
}

# Configuración para MySQL (Fuente B)
MYSQL_CONFIG = {
    'user': 'root',
    'password': '3232',
    'host': 'localhost',
    'port': '3306',
    'database': 'sys' 
}

def get_pg_uri():
    return f"postgresql://{PG_CONFIG['user']}:{PG_CONFIG['password']}@{PG_CONFIG['host']}:{PG_CONFIG['port']}/{PG_CONFIG['database']}"

def get_mysql_uri():
    return f"mysql+pymysql://{MYSQL_CONFIG['user']}:{MYSQL_CONFIG['password']}@{MYSQL_CONFIG['host']}:{MYSQL_CONFIG['port']}/{MYSQL_CONFIG['database']}"