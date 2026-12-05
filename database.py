import sqlite3
import pandas as pd

DB_NAME = "q_eos.db"

def inicializar_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS presupuestos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            nombre TEXT, ventas REAL, margen REAL, cargas REAL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS control_analisis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            nombre_analisis TEXT, concepto TEXT, tipo TEXT,
            presupuesto REAL, real REAL, desviacion REAL
        )
    """)
    conn.commit()
    conn.close()

def guardar_presupuesto(nombre: str, ventas: float, margen: float, cargas: float):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO presupuestos (nombre, ventas, margen, cargas) VALUES (?, ?, ?, ?)", (nombre, ventas, margen, cargas))
    conn.commit()
    conn.close()

def obtener_presupuestos() -> pd.DataFrame:
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM presupuestos ORDER BY fecha DESC", conn)
    conn.close()
    return df

def eliminar_presupuesto(id_presupuesto: int):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM presupuestos WHERE id = ?", (id_presupuesto,))
    conn.commit()
    conn.close()

def guardar_analisis_control(nombre_analisis: str, df_resultados: pd.DataFrame):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    for _, row in df_resultados.iterrows():
        cursor.execute("""
            INSERT INTO control_analisis (nombre_analisis, concepto, tipo, presupuesto, real, desviacion)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (nombre_analisis, row['Concepto'], row['Tipo'], row['Presupuesto'], row['Real'], row['Desviacion']))
    conn.commit()
    conn.close()

def obtener_historial_control() -> pd.DataFrame:
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM control_analisis ORDER BY fecha DESC", conn)
    conn.close()
    return df

def eliminar_analisis_control(nombre_analisis: str):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM control_analisis WHERE nombre_analisis = ?", (nombre_analisis,))
    conn.commit()
    conn.close()