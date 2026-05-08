from PyQt6.QtWidgets import *
from core.catia_bridge import CatiaBridge

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.bridge = CatiaBridge()
        self.setWindowTitle("CATIA Macro Runner")
        self.setup_ui()

    def setup_ui(self):
        widget = QWidget()
        layout = QVBoxLayout()

        # CAD file picker
        cad_layout = QHBoxLayout()
        self.cad_path = QLineEdit()
        cad_btn = QPushButton("Browse CAD")
        cad_btn.clicked.connect(self.browse_cad)
        cad_layout.addWidget(QLabel("CAD File:"))
        cad_layout.addWidget(self.cad_path)
        cad_layout.addWidget(cad_btn)

        # Macro file picker
        macro_layout = QHBoxLayout()
        self.macro_path = QLineEdit()
        macro_btn = QPushButton("Browse Macro")
        macro_btn.clicked.connect(self.browse_macro)
        macro_layout.addWidget(QLabel("Macro:"))
        macro_layout.addWidget(self.macro_path)
        macro_layout.addWidget(macro_btn)

        # Run button
        run_btn = QPushButton("▶ Run Macro")
        run_btn.clicked.connect(self.run)

        # Log output
        self.log = QTextEdit()
        self.log.setReadOnly(True)

        layout.addLayout(cad_layout)
        layout.addLayout(macro_layout)
        layout.addWidget(run_btn)
        layout.addWidget(self.log)
        widget.setLayout(layout)
        self.setCentralWidget(widget)

    def browse_cad(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select CAD File", "",
            "CAD Files (*.CATPart *.CATProduct *.stp *.stpz *.xml *.3dxml)")
        if path:
            self.cad_path.setText(path)

    def browse_macro(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select Macro", "",
            "VBScript Files (*.vbs *.catvbs)")
        if path:
            self.macro_path.setText(path)

    def log_msg(self, msg):
        self.log.append(f"> {msg}")

    def run(self):
        try:
            self.log_msg(self.bridge.connect())
            self.log_msg(self.bridge.open_document(self.cad_path.text()))
            self.log_msg(self.bridge.run_macro(self.macro_path.text()))
        except Exception as e:
            self.log_msg(f"ERROR: {e}")