#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import pyqtSignal, Qt

class AutomationWidget(QWidget):
    def __init__(self, app_manager, parent=None):
        super().__init__(parent)
        self.app_manager = app_manager  # إضافة هذا السطر مهم جداً
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        self.label = QLabel("Automation Service Status: Not Initialized")
        self.label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.label)

        self.start_button = QPushButton("Start Automation Service")
        self.start_button.clicked.connect(self.start_automation_service)
        layout.addWidget(self.start_button)

        self.stop_button = QPushButton("Stop Automation Service")
        self.stop_button.clicked.connect(self.stop_automation_service)
        layout.addWidget(self.stop_button)

        self.setLayout(layout)

    def start_automation_service(self):
        self.label.setText("Automation Service Status: Starting...")
        # Placeholder for actual service start logic
        # For example: self.app_manager.automation_service.start()

    def stop_automation_service(self):
        self.label.setText("Automation Service Status: Stopping...")
        # Placeholder for actual service stop logic
        # For example: self.app_manager.automation_service.stop()

    def update_status(self, status):
        self.label.setText(f"Automation Service Status: {status}")