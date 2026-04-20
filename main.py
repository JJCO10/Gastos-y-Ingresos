
import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestor de Gastos e Ingresos")
        self.setGeometry(100, 100, 500, 400)
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout
        layout = QVBoxLayout(central_widget)
        
        # Etiqueta de bienvenida
        label = QLabel("💰 Bienvenido al Gestor de Finanzas 💰")
        label.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(label)
        
        # Subtítulo
        subtitle = QLabel("Tu aplicación para controlar ingresos y gastos")
        subtitle.setStyleSheet("font-size: 12px; color: gray;")
        layout.addWidget(subtitle)

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()