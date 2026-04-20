import sqlite3
from datetime import datetime

class Database:
    def __init__(self, db_name="finanzas.db"):
        """Inicializa la conexión a la base de datos"""
        self.db_name = db_name
        self.conn = None
        self.connect()
        self.create_tables()
    
    def connect(self):
        """Establece conexión con SQLite"""
        self.conn = sqlite3.connect(self.db_name)
        self.conn.row_factory = sqlite3.Row
    
    def create_tables(self):
        """Crea la tabla de movimientos si no existe"""
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS movimientos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tipo TEXT CHECK(tipo IN ('ingreso', 'egreso')) NOT NULL,
                monto REAL NOT NULL,
                descripcion TEXT,
                categoria TEXT DEFAULT 'General',
                fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.conn.commit()
        print("✅ Tabla 'movimientos' creada/verificada")
    
    def agregar_movimiento(self, tipo, monto, descripcion="", categoria="General"):
        """Agrega un nuevo movimiento"""
        cursor = self.conn.execute(
            """INSERT INTO movimientos (tipo, monto, descripcion, categoria) 
               VALUES (?, ?, ?, ?)""",
            (tipo, monto, descripcion, categoria)
        )
        self.conn.commit()
        print(f"✅ Movimiento agregado: {tipo} de ${monto}")
        return cursor.lastrowid
    
    def obtener_todos(self):
        """Obtiene todos los movimientos"""
        cursor = self.conn.execute(
            "SELECT * FROM movimientos ORDER BY fecha DESC"
        )
        return cursor.fetchall()
    
    def obtener_saldo(self):
        """Calcula el saldo total"""
        cursor = self.conn.execute("""
            SELECT 
                COALESCE(SUM(CASE WHEN tipo='ingreso' THEN monto ELSE 0 END), 0) -
                COALESCE(SUM(CASE WHEN tipo='egreso' THEN monto ELSE 0 END), 0)
            FROM movimientos
        """)
        return cursor.fetchone()[0]
    
    def cerrar(self):
        """Cierra la conexión"""
        if self.conn:
            self.conn.close()
            print("🔒 Conexión a BD cerrada")