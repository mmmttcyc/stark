#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import logging
from PyQt5.QtWidgets import QMainWindow, QWidget, QHBoxLayout
from src.ui.widgets.chat_widget import ChatWidget

class MainWindow(QMainWindow):
    def __init__(self, app_manager):
        super().__init__()
        self.app_manager = app_manager
        self.logger = logging.getLogger(__name__)
        self.setWindowTitle("StarkOS Desktop - الرفيق الذكي")
        self.setGeometry(100, 100, 800, 700) # حجم أصغر وأنسب
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        
        self.chat_widget = ChatWidget(self.app_manager)
        main_layout.addWidget(self.chat_widget)
    
    def closeEvent(self, event):
        self.logger.info("إيقاف الأنظمة قبل الخروج...")
        self.app_manager.stop()
        event.accept()