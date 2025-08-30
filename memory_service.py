#!/usr/-bin/env python3
# -*- coding: utf-8 -*-
import logging, sqlite3, json, os
from pathlib import Path
from typing import Dict, Any

class MemoryService:
    def __init__(self, project_root: Path):
        self.logger = logging.getLogger(__name__)
        self.is_active = False
        self.connection = None
        
        # استخدام المسار الجذري لإنشاء قاعدة البيانات في المكان الصحيح
        data_dir = project_root / "data"
        os.makedirs(data_dir, exist_ok=True)
        self.db_path = str(data_dir / "starkos_memory.db")

    def start(self):
        try:
            self._create_connection()
            self._create_tables()
            self.is_active = True
            self.logger.info("✅ خدمة الذاكرة جاهزة ومتصلة بقاعدة البيانات.")
        except Exception as e:
            self.logger.error(f"❌ خطأ في تشغيل خدمة الذاكرة: {e}", exc_info=True)
            self.is_active = False

    def stop(self):
        self.is_active = False
        if self.connection:
            self.connection.close()
            self.logger.info("تم إغلاق الاتصال بقاعدة البيانات.")
    
    def _create_connection(self):
        self.connection = sqlite3.connect(self.db_path, check_same_thread=False)
        self.connection.row_factory = sqlite3.Row
        self.logger.info(f"تم إنشاء الاتصال بقاعدة البيانات في: {self.db_path}")

    def _create_tables(self):
        cursor = self.connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS interactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                command TEXT NOT NULL,
                response TEXT,
                plan TEXT,
                success BOOLEAN,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.connection.commit()
        self.logger.info("تم التحقق من جداول قاعدة البيانات.")

    def save_interaction(self, command: str, response: str, plan: Any = None, success: bool = True):
        if not self.is_active or not self.connection:
            self.logger.warning("محاولة الحفظ في قاعدة بيانات مغلقة.")
            return
        try:
            plan_json = json.dumps(plan, ensure_ascii=False) if plan else None
            cursor = self.connection.cursor()
            cursor.execute(
                "INSERT INTO interactions (command, response, plan, success) VALUES (?, ?, ?, ?)",
                (command, response, plan_json, success)
            )
            self.connection.commit()
            self.logger.info(f"تم حفظ التفاعل بنجاح: {command[:30]}...")
        except Exception as e:
            self.logger.error(f"خطأ في حفظ التفاعل: {e}", exc_info=True)