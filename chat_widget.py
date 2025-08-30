#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import logging
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QTextEdit, QLineEdit, QPushButton
from PyQt5.QtCore import Qt, pyqtSlot
from PyQt5.QtGui import QFont, QTextCursor

class ChatWidget(QWidget):
    def __init__(self, app_manager, parent=None):
        super().__init__(parent)
        self.app_manager = app_manager
        self.setup_ui()
        self.setup_connections()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        self.chat_area = QTextEdit()
        self.chat_area.setReadOnly(True)
        self.chat_area.setStyleSheet("background-color: #2b2b2b; border: 1px solid #555; color: white; font-size: 14px;")
        layout.addWidget(self.chat_area)
        
        input_layout = QHBoxLayout()
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("اكتب طلبك هنا...")
        self.input_field.setStyleSheet("QLineEdit { background-color: #3c3c3c; border: 1px solid #555; padding: 5px; color: white; }")
        input_layout.addWidget(self.input_field)
        self.send_button = QPushButton("إرسال")
        input_layout.addWidget(self.send_button)
        layout.addLayout(input_layout)
        self.add_html_message("<div><b>StarkOS:</b> مرحباً! أنا جاهز لتلقي أوامرك.</div>")

    def setup_connections(self):
        self.send_button.clicked.connect(self.send_command)
        self.input_field.returnPressed.connect(self.send_command)
        
        # --- **هذا هو السطر المصحح** ---
        # ربط الإشارة بالاسم الجديد الصحيح في العقل المدبر
        self.app_manager.update_chat_display.connect(self.update_chat_display)

    def send_command(self):
        command = self.input_field.text().strip()
        if not command: return
        # عرض أمر المستخدم فوراً
        self.add_html_message(f"<div style='text-align: right; margin: 5px;'><span style='background-color:#0078d4; color:white; padding: 8px; border-radius: 8px;'><b>أنت:</b> {command}</span></div>")
        self.input_field.clear()
        # إرسال الأمر للعقل المدبر ليبدأ عمله
        self.app_manager.process_command(command)

    @pyqtSlot(str, str)
    def update_chat_display(self, title, message):
        """تحديث واجهة المحادثة بناءً على الإشارات من العقل المدبر"""
        # استبدال المحارف الخاصة بـ HTML لضمان العرض الصحيح
        message = message.replace('<', '&lt;').replace('>', '&gt;').replace('\n', '<br>')
        
        formatted_message = ""
        # تنسيق الرسائل بناءً على العنوان
        if "خطوة" in title:
            formatted_message = f"<div style='margin-left: 10px; margin-top: 5px; color: #a9a9a9; font-family: consolas;'><b>{title}:</b><br>{message}</div>"
        elif "👁️" in title or "🤖" in title: # للرسائل المهمة من النظام
            formatted_message = f"<div style='color: #f0e68c; font-style: italic; border-left: 2px solid #f0e68c; padding-left: 5px; margin: 5px;'><b>{title}</b><br>{message}</div>"
        elif "✅" in title:
            formatted_message = f"<div style='border-left: 3px solid lightgreen; padding-left: 10px; margin-top: 10px;'><b>{title}</b> {message}</div>"
        elif "❌" in title:
             formatted_message = f"<div style='border-left: 3px solid lightcoral; padding-left: 10px; margin-top: 10px;'><b>{title}</b> {message}</div>"
        else: # رسائل النظام العادية
            formatted_message = f"<div style='margin-top: 5px;'><b>{title}:</b> {message}</div>"

        self.add_html_message(formatted_message)

    def add_html_message(self, html_content):
        self.chat_area.append(html_content)
        # ضمان أن التمرير يحدث دائماً للأسفل
        self.chat_area.verticalScrollBar().setValue(self.chat_area.verticalScrollBar().maximum())