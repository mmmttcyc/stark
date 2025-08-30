#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ويدجت الرؤية الحاسوبية لـ StarkOS Desktop
(النسخة المصححة للتوافق مع الإشارات والخيوط)
"""

import logging
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTextEdit, QGroupBox, QCheckBox
from PyQt5.QtCore import Qt, QTimer, pyqtSlot, pyqtSignal
from PyQt5.QtGui import QFont # <--- سطر الاستيراد الضروري


class VisionWidget(QWidget):
    update_results_signal = pyqtSignal(str)
    
    def __init__(self, app_manager, parent=None):
        super().__init__(parent)
        self.app_manager = app_manager
        self.logger = logging.getLogger(__name__)
        self.setup_ui()
        self.setup_connections()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        title_label = QLabel("👁️ الرؤية الحاسوبية")
        title_label.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(title_label)
        
        control_group = QGroupBox("التحكم")
        control_layout = QVBoxLayout(control_group)
        buttons_layout = QHBoxLayout()
        
        self.capture_button = QPushButton("التقاط الشاشة")
        buttons_layout.addWidget(self.capture_button)
        
        self.analyze_button = QPushButton("تحليل الشاشة")
        buttons_layout.addWidget(self.analyze_button)
        control_layout.addLayout(buttons_layout)

        self.results_area = QTextEdit()
        self.results_area.setReadOnly(True)
        layout.addWidget(control_group)
        layout.addWidget(self.results_area)

    def setup_connections(self):
        self.capture_button.clicked.connect(self.capture_screen)
        self.analyze_button.clicked.connect(self.analyze_screen)
        self.update_results_signal.connect(self.append_to_results)
            
    # هذا هو السطر الذي تم تصحيحه. حرف 'S' كبير الآن.
    @pyqtSlot(str)
    def append_to_results(self, text):
        """هذه الدالة آمنة لأنها تعمل دائماً في خيط الواجهة الرئيسي"""
        self.results_area.append(text)

    def capture_screen(self):
        try:
            vision_service = self.app_manager.get_service('vision')
            if not vision_service:
                self.update_results_signal.emit("❌ خدمة الرؤية غير متاحة")
                return
            result = vision_service.save_screenshot()
            self.update_results_signal.emit(f"📸 {result}")
        except Exception as e:
            self.update_results_signal.emit(f"❌ خطأ في التقاط الشاشة: {e}")

    def analyze_screen(self):
        try:
            self.update_results_signal.emit("🔍 جاري تحليل الشاشة...")
            # إرسال الأمر إلى app_manager للمعالجة
            self.app_manager.process_command("حلل الشاشة")
            # لا حاجة لطباعة النتيجة هنا، لأن command_processed في chat_widget سيعتني بها
        except Exception as e:
            self.update_results_signal.emit(f"❌ خطأ في تحليل الشاشة: {e}")

    def on_screen_change(self, screenshot, change_ratio):
        try:
            from datetime import datetime
            timestamp = datetime.now().strftime("%H:%M:%S")
            message = f"🔄 [{timestamp}] تم اكتشاف تغيير (النسبة: {change_ratio:.3f})"
            self.update_results_signal.emit(message)
        except Exception as e:
            self.logger.error(f"خطأ في معالجة تغيير الشاشة: {e}")