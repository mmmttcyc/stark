#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import logging
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QProgressBar, QGroupBox
from PyQt5.QtCore import Qt, QTimer, pyqtSlot

class StatusWidget(QWidget):
    def __init__(self, app_manager, parent=None):
        super().__init__(parent)
        self.app_manager = app_manager
        # ... (بقية الـ __init__ كما هي)
        
    # ... (كل كود بناء الواجهة setup_ui يبقى كما هو)

    def setup_connections(self):
        # ... (اتصالات الأزرار تبقى كما هي)
        self.app_manager.status_changed.connect(self.on_system_status_changed)

    @pyqtSlot(str)
    def on_system_status_changed(self, status):
        # هذه الدالة الآن مسؤولة عن كل التحديثات المرئية
        self.system_status_value.setText(status)
        is_running = (status == "يعمل")
        
        self.system_status_value.setStyleSheet("color: green;" if is_running else "color: red;")
        self.start_button.setEnabled(not is_running)
        self.stop_button.setEnabled(is_running)

        # تحديث حالة الخدمات بناءً على حالة النظام
        status_data = self.app_manager.get_status()
        services_status = status_data.get('services', {})
        self._update_service_status(self.nlp_status, services_status.get('nlp', False))
        self._update_service_status(self.vision_status, services_status.get('vision', False))
        # ... (بقية الخدمات)
    
    # ... (دوال _update_service_status و start_system و stop_system تبقى كما هي)