from PySide6.QtWidgets import (QDialog, QVBoxLayout, QFormLayout, 
                                 QLineEdit, QComboBox, QDoubleSpinBox,
                                 QPushButton, QMessageBox)

class DialogoMovimiento(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Agregar Movimiento")
        self.setModal(True)
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Formulario
        form_layout = QFormLayout()
        
        # Tipo
        self.tipo_combo = QComboBox()
        self.tipo_combo.addItems(["ingreso", "egreso"])
        form_layout.addRow("Tipo:", self.tipo_combo)
        
        # Monto
        self.monto_spin = QDoubleSpinBox()
        self.monto_spin.setRange(0.01, 999999.99)
        self.monto_spin.setPrefix("$ ")
        form_layout.addRow("Monto:", self.monto_spin)
        
        # Categoría
        self.categoria_edit = QLineEdit()
        self.categoria_edit.setPlaceholderText("Ej: Comida, Transporte, Sueldo")
        form_layout.addRow("Categoría:", self.categoria_edit)
        
        # Descripción
        self.descripcion_edit = QLineEdit()
        self.descripcion_edit.setPlaceholderText("Descripción opcional")
        form_layout.addRow("Descripción:", self.descripcion_edit)
        
        layout.addLayout(form_layout)
        
        # Botones
        btn_guardar = QPushButton("💾 Guardar")
        btn_cancelar = QPushButton("❌ Cancelar")
        btn_guardar.clicked.connect(self.guardar)
        btn_cancelar.clicked.connect(self.reject)
        
        layout.addWidget(btn_guardar)
        layout.addWidget(btn_cancelar)
    
    def guardar(self):
        monto = self.monto_spin.value()
        if monto <= 0:
            QMessageBox.warning(self, "Error", "El monto debe ser mayor a 0")
            return
        
        self.datos = {
            'tipo': self.tipo_combo.currentText(),
            'monto': monto,
            'categoria': self.categoria_edit.text().strip() or "General",
            'descripcion': self.descripcion_edit.text().strip()
        }
        self.accept()
    
    def obtener_datos(self):
        return self.datos