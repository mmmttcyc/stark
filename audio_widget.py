#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import pyqtSignal, Qt

class AudioWidget(QWidget):
    def __init__(self, app_manager, parent=None):
        super().__init__(parent)
        self.app_manager = app_manager  # إضافة هذا السطر مهم جداً
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        self.label = QLabel("Audio Service Status: Not Initialized")
        self.label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.label)

        self.start_button = QPushButton("Start Audio Service")
        self.start_button.clicked.connect(self.start_audio_service)
        layout.addWidget(self.start_button)

        self.stop_button = QPushButton("Stop Audio Service")
        self.stop_button.clicked.connect(self.stop_audio_service)
        layout.addWidget(self.stop_button)

        self.setLayout(layout)

    def start_audio_service(self):
        self.label.setText("Audio Service Status: Starting...")
        # Placeholder for actual service start logic
        # For example: self.app_manager.audio_service.start()

    def stop_audio_service(self):
        self.label.setText("Audio Service Status: Stopping...")
        # Placeholder for actual service stop logic
        # For example: self.app_manager.audio_service.stop()

    def update_status(self, status):
        self.label.setText(f"Audio Service Status: {status}")