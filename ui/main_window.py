import os
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit,
    QPushButton, QTextEdit, QComboBox, QLabel
)
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtCore import QUrl, QThread, pyqtSignal

from backends import get_backend
from voice.stt import listen_and_transcribe
from voice.tts import speak


class VoiceThread(QThread):
    """Runs mic recording + transcription off the UI thread so the app doesn't freeze."""
    result_ready = pyqtSignal(str)

    def run(self):
        text = listen_and_transcribe(seconds=5)
        self.result_ready.emit(text)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MARK-XXXIX")
        self.resize(1000, 800)

        self.backend = None
        self.backend_name = "Gemini"

        root = QWidget()
        layout = QVBoxLayout(root)
        layout.setContentsMargins(0, 0, 0, 0)

        # --- HUD (top) ---
        self.hud = QWebEngineView()
        hud_path = os.path.join(os.path.dirname(__file__), "hud.html")
        self.hud.load(QUrl.fromLocalFile(hud_path))
        layout.addWidget(self.hud, stretch=3)

        # --- Controls (bottom) ---
        controls = QWidget()
        controls_layout = QVBoxLayout(controls)

        top_row = QHBoxLayout()
        top_row.addWidget(QLabel("Backend:"))
        self.backend_selector = QComboBox()
        self.backend_selector.addItems(["Gemini", "OpenRouter"])
        self.backend_selector.currentTextChanged.connect(self.on_backend_change)
        top_row.addWidget(self.backend_selector)
        top_row.addStretch()
        controls_layout.addLayout(top_row)

        self.chat_log = QTextEdit()
        self.chat_log.setReadOnly(True)
        controls_layout.addWidget(self.chat_log, stretch=1)

        input_row = QHBoxLayout()
        self.input_box = QLineEdit()
        self.input_box.setPlaceholderText("Type a message, or press MIC to talk...")
        self.input_box.returnPressed.connect(self.on_send)
        input_row.addWidget(self.input_box, stretch=1)

        send_btn = QPushButton("Send")
        send_btn.clicked.connect(self.on_send)
        input_row.addWidget(send_btn)

        mic_btn = QPushButton("🎤 MIC")
        mic_btn.clicked.connect(self.on_mic)
        input_row.addWidget(mic_btn)

        controls_layout.addLayout(input_row)
        layout.addWidget(controls, stretch=2)

        self.setCentralWidget(root)

    def get_backend(self):
        if self.backend is None:
            try:
                self.backend = get_backend(self.backend_name)
            except RuntimeError as e:
                self.chat_log.append(f"[ERROR] {e}")
                return None
        return self.backend

    def on_backend_change(self, name: str):
        self.backend_name = name
        self.backend = None  # force re-init with new backend next message

    def set_hud_status(self, text: str):
        self.hud.page().runJavaScript(f"setStatus('{text}');")

    def set_hud_listening(self, is_listening: bool):
        js_bool = "true" if is_listening else "false"
        self.hud.page().runJavaScript(f"setListening({js_bool});")

    def on_send(self):
        text = self.input_box.text().strip()
        if not text:
            return
        self.input_box.clear()
        self.chat_log.append(f"You: {text}")
        self.set_hud_status("THINKING...")

        backend = self.get_backend()
        if backend is None:
            self.set_hud_status("STANDBY")
            return

        try:
            reply = backend.generate(text)
        except Exception as e:
            reply = f"[ERROR] {e}"

        self.chat_log.append(f"MARK: {reply}\n")
        self.set_hud_status("STANDBY")
        speak(reply)

    def on_mic(self):
        self.set_hud_listening(True)
        self.set_hud_status("LISTENING...")
        self.voice_thread = VoiceThread()
        self.voice_thread.result_ready.connect(self.on_voice_result)
        self.voice_thread.start()

    def on_voice_result(self, text: str):
        self.set_hud_listening(False)
        if text:
            self.input_box.setText(text)
            self.on_send()
        else:
            self.set_hud_status("STANDBY")
