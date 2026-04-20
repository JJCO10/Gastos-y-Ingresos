from views.dialogo_movimiento import DialogoMovimiento
import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                                 QPushButton, QLabel, QTableWidget, QTableWidgetItem,
                                 QMessageBox)
from db.database import Database

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.setWindowTitle("Gestor de Gastos e Ingresos")
        self.setGeometry(100, 100, 800, 600)
        self.setup_ui()
        self.cargar_datos()
    
    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        
        # Saldo
        self.saldo_label = QLabel("💰 Saldo actual: $0.00")
        self.saldo_label.setStyleSheet("font-size: 18px; font-weight: bold; padding: 10px;")
        layout.addWidget(self.saldo_label)
        
        # Tabla
        self.tabla = QTableWidget()
        self.tabla.setColumnCount(5)
        self.tabla.setHorizontalHeaderLabels(["ID", "Tipo", "Monto", "Categoría", "Descripción"])
        layout.addWidget(self.tabla)
        
        # Botones
        self.btn_agregar = QPushButton("➕ Agregar Movimiento")
        self.btn_actualizar = QPushButton("🔄 Actualizar")
        self.btn_agregar.clicked.connect(self.agregar_movimiento)
        self.btn_actualizar.clicked.connect(self.cargar_datos)
        
        layout.addWidget(self.btn_agregar)
        layout.addWidget(self.btn_actualizar)
    
    def cargar_datos(self):
        movimientos = self.db.obtener_todos()
        saldo = self.db.obtener_saldo()
        
        self.saldo_label.setText(f"💰 Saldo actual: ${saldo:.2f}")
        
        self.tabla.setRowCount(len(movimientos))
        for i, mov in enumerate(movimientos):
            self.tabla.setItem(i, 0, QTableWidgetItem(str(mov['id'])))
            self.tabla.setItem(i, 1, QTableWidgetItem(mov['tipo']))
            self.tabla.setItem(i, 2, QTableWidgetItem(f"${mov['monto']:.2f}"))
            self.tabla.setItem(i, 3, QTableWidgetItem(mov['categoria']))
            self.tabla.setItem(i, 4, QTableWidgetItem(mov['descripcion']))
    
    def agregar_movimiento(self):
        dialogo = DialogoMovimiento(self)
        if dialogo.exec():
            datos = dialogo.obtener_datos()
            self.db.agregar_movimiento(
                tipo=datos['tipo'],
                monto=datos['monto'],
                descripcion=datos['descripcion'],
                categoria=datos['categoria']
            )
            self.cargar_datos()
            QMessageBox.information(self, "Éxito", "Movimiento agregado correctamente")
        
        def closeEvent(self, event):
            self.db.cerrar()
            event.accept()

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()