#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import logging

# تحديد المسار الجذري للمشروع بشكل مطلق ودقيق
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from PyQt5.QtWidgets import QApplication
from src.core.app_manager import AppManager
from src.ui.main_window import MainWindow
from src.utils.logger import setup_logging

def main():
    try:
        # تمرير المسار لملف السجل (logs) ليعمل بشكل صحيح
        setup_logging(PROJECT_ROOT)
        logger = logging.getLogger(__name__)
        logger.info("--- بدء تشغيل StarkOS Desktop ---")
        
        app = QApplication(sys.argv)
        
        # **التصحيح:** تمرير المسار كأول معامل (positional argument)
        app_manager = AppManager(PROJECT_ROOT)
        
        main_window = MainWindow(app_manager)
        main_window.show()
        
        logger.info("✅ تم إطلاق الواجهة الرسومية بنجاح.")
        sys.exit(app.exec_())
        
    except Exception as e:
        logging.critical(f"❌ فشل كارثي في إطلاق التطبيق: {e}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    main()