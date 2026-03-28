import sys
import threading
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

from brain import multilingual_response
from speech import speak, listen
from wakeword import start_wake_word
from camera import capture_image

class TechnoUI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("🤖 TechnoBot")
        self.setGeometry(100, 100, 900, 500)
        self.setStyleSheet("background-color: #0f172a; color: white;")

        self.wake_enabled = False

        layout = QVBoxLayout()

        # Title
        self.title = QLabel("🤖 TechnoBot Assistant")
        self.title.setFont(QFont("Arial", 20))
        self.title.setAlignment(Qt.AlignCenter)

        # Status
        self.status = QLabel("Status: Idle")
        self.status.setAlignment(Qt.AlignCenter)
        self.status.setStyleSheet("color: lightblue;")

        # Chat
        self.chat = QTextEdit()
        self.chat.setReadOnly(True)
        self.chat.setStyleSheet("background:#020617; font-size:15px;")

        # Input
        self.input = QLineEdit()
        self.input.setPlaceholderText("Type your issue here...")

        # Language Selector 🌐
        self.lang_box = QComboBox()
        self.lang_box.addItems(["en", "hi", "mr"])

        # Buttons
        btn_layout = QHBoxLayout()

        self.btn_speak = QPushButton("🎤 Speak")
        self.btn_send = QPushButton("⌨️ Send")
        self.btn_cam = QPushButton("📸 Capture")
        self.btn_wake = QPushButton("🟢 Wake OFF")

        btn_layout.addWidget(self.btn_speak)
        btn_layout.addWidget(self.btn_send)
        btn_layout.addWidget(self.btn_cam)
        btn_layout.addWidget(self.lang_box)
        btn_layout.addWidget(self.btn_wake)

        # Layout
        layout.addWidget(self.title)
        layout.addWidget(self.status)
        layout.addWidget(self.chat)
        layout.addWidget(self.input)
        layout.addLayout(btn_layout)

        self.setLayout(layout)

        # Button actions
        self.btn_send.clicked.connect(self.handle_text)
        self.btn_speak.clicked.connect(self.handle_voice)
        self.btn_cam.clicked.connect(capture_image)
        self.btn_wake.clicked.connect(self.toggle_wake)

    # -------------------------
    # CHAT DISPLAY
    # -------------------------
    def add_message(self, sender, msg):
        self.chat.append(f"<b>{sender}:</b> {msg}")

    # -------------------------
    # TEXT INPUT
    # -------------------------
    def handle_text(self):
        text = self.input.text()
        lang = self.lang_box.currentText()

        if not text:
            return

        self.add_message("User", text)

        response = multilingual_response(text, lang)

        self.add_message("Techno", response)

        speak(response, lang)

        self.input.clear()

    # -------------------------
    # VOICE INPUT
    # -------------------------
    def handle_voice(self):
        threading.Thread(target=self.voice_thread).start()

    def voice_thread(self):
        self.status.setText("🎤 Listening...")
        lang = self.lang_box.currentText()

        text = listen(lang)

        self.status.setText("Processing...")

        if text:
            self.add_message("User", text)

            response = multilingual_response(text, lang)

            self.add_message("Techno", response)

            speak(response, lang)

        self.status.setText("Idle")

    # -------------------------
    # WAKE WORD
    # -------------------------
    def toggle_wake(self):
        self.wake_enabled = not self.wake_enabled

        if self.wake_enabled:
            self.btn_wake.setText("🔴 Wake ON")
            threading.Thread(target=self.wake_listener).start()
        else:
            self.btn_wake.setText("🟢 Wake OFF")

    def wake_listener(self):
        self.status.setText("👂 Waiting for 'Techno'...")

        for _ in start_wake_word():  # generator
            if not self.wake_enabled:
                break

            self.status.setText("Wake word detected!")
            self.voice_thread()

        self.status.setText("Idle")


# -------------------------
# RUN APP
# -------------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TechnoUI()
    window.show()
    sys.exit(app.exec_())