import win32com.client
import os

class CatiaBridge:
    def __init__(self):
        self.catia = None
        self.doc = None

    def connect(self):
        try:
            self.catia = win32com.client.GetActiveObject("CATIA.Application")
            return "Connected to running CATIA instance"
        except:
            self.catia = win32com.client.Dispatch("CATIA.Application")
            self.catia.Visible = True
            return "Launched new CATIA instance"

    def open_document(self, file_path):
        ext = os.path.splitext(file_path)[1].lower()
        supported = ['.catpart', '.catproduct', '.stp', '.step', '.stpz', '.xml', '.3dxml']
        if ext not in supported:
            raise ValueError(f"Unsupported format: {ext}")
        self.doc = self.catia.Documents.Open(file_path)
        return f"Opened: {os.path.basename(file_path)}"

    def run_macro(self, vbs_path):
        if not self.catia:
            raise RuntimeError("Not connected to CATIA")
        self.catia.SystemService.ExecuteScript(
            vbs_path, 1, "CATMain", ""
        )
        return "Macro executed successfully"

    def close_document(self):
        if self.doc:
            self.doc.Close()