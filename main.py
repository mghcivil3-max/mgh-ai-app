import sys, os, json
from PyQt5.QtWidgets import *
from PIL import Image
import google.generativeai as genai

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MGH AI Production Studio")
        self.setGeometry(200, 100, 800, 500)

        self.api_key = None
        self.ask_api_key()

        with open("presets.json") as f:
            self.presets = json.load(f)

        self.images = []

        layout = QVBoxLayout()

        btn_import = QPushButton("Import Folder")
        btn_import.clicked.connect(self.load_folder)
        layout.addWidget(btn_import)

        btn_run = QPushButton("Batch Generate")
        btn_run.clicked.connect(self.run)
        layout.addWidget(btn_run)

        self.log = QTextEdit()
        layout.addWidget(self.log)

        self.setLayout(layout)

    def ask_api_key(self):
        text, ok = QInputDialog.getText(self, "API Key", "Enter Gemini API Key:")
        if ok:
            self.api_key = text
            genai.configure(api_key=self.api_key)

    def load_folder(self):
        folder = QFileDialog.getExistingDirectory(self)
        self.images = [os.path.join(folder, f) for f in os.listdir(folder)]
        self.log.append(f"{len(self.images)} images loaded")

    def build_prompt(self):
        prompt = "Ultra realistic architectural render"
        for cat in self.presets:
            for key in self.presets[cat]:
                prompt += ", " + self.presets[cat][key]
        return prompt

    def run(self):
        model = genai.GenerativeModel("gemini-1.5-pro")

        for img_path in self.images:
            img = Image.open(img_path)
            prompt = self.build_prompt()

            res = model.generate_content([prompt, img])

            os.makedirs("outputs", exist_ok=True)
            name = os.path.basename(img_path)

            with open(f"outputs/{name}.txt", "w") as f:
                f.write(res.text)

            self.log.append(f"Done: {name}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = App()
    win.show()
    sys.exit(app.exec_())