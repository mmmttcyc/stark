#!/usr-bin/env python3
# -*- coding: utf-8 -*-
import logging
import base64
from io import BytesIO
from pathlib import Path
from PIL import ImageGrab
from llama_cpp import Llama
import pytesseract

class VisionService:
    def __init__(self, project_root: Path):
        self.logger = logging.getLogger(__name__)
        self.project_root = project_root
        # تخزين المسارات فقط، لا يتم تحميل أي شيء هنا
        self.model_path = str(self.project_root / "models" / "ggml-model-q4_k.gguf")
        self.mmproj_path = str(self.project_root / "models" / "mmproj-model-f16.gguf")

    def start(self):
        # التأكد من أن Tesseract متاح للاستخدام في مهارات OCR
        try:
            pytesseract.get_tesseract_version()
            self.logger.info("خدمة الرؤية جاهزة عند الطلب (Tesseract موجود).")
        except pytesseract.TesseractNotFoundError:
            self.logger.warning("تحذير: Tesseract OCR غير موجود أو ليس في الـ PATH. مهارة 'click_on_text' قد لا تعمل.")

    def stop(self):
        pass # لا حاجة لعمل أي شيء هنا

    def load_model_instance(self) -> Llama:
        """
        **دالة جديدة:** يقوم العقل المدبر باستدعائها لتحميل نموذج الرؤية في الذاكرة.
        """
        self.logger.info(f"محاولة تحميل نموذج الرؤية من: {self.model_path}")
        return Llama(
            model_path=self.model_path,
            chat_format="chatml",
            clip_model_path=self.mmproj_path,
            n_ctx=2048,
            n_gpu_layers=-1,
            verbose=False
        )

    def release_model_instance(self, model_instance: Llama):
        """
        **دالة جديدة:** يقوم العقل المدبر باستدعائها لتحرير ذاكرة نموذج الرؤية.
        """
        del model_instance
        self.logger.info("تم تحرير نموذج الرؤية من الذاكرة.")

    def analyze_with_model(self, model_instance: Llama, prompt: str) -> dict:
        """
        تستقبل هذه الدالة كائن النموذج المحمّل من الخارج وتقوم بعملية التحليل.
        """
        try:
            screenshot = ImageGrab.grab()
            buffered = BytesIO()
            screenshot.save(buffered, format="PNG")
            img_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')
            image_url = f"data:image/png;base64,{img_base64}"

            self.logger.info("إرسال صورة الشاشة إلى LLaVA للتحليل...")
            completion = model_instance.create_chat_completion(
                messages=[{"role": "user", "content": [
                    {"type": "image_url", "image_url": {"url": image_url}},
                    {"type": "text", "content": prompt}
                ]}]
            )
            return {"description": completion['choices'][0]['message']['content']}
        except Exception as e:
            self.logger.error(f"خطأ في تحليل الشاشة: {e}", exc_info=True)
            return {"error": str(e)}
            
    def find_text_on_screen(self, text_to_find: str) -> dict:
        """
        **مهارة أساسية:** يستخدم OCR للبحث عن نص وإيجاد إحداثياته.
        """
        if not text_to_find: return {"found": False}
        try:
            data = pytesseract.image_to_data(ImageGrab.grab(), lang='ara+eng', output_type=pytesseract.Output.DICT)
            for i, text in enumerate(data['text']):
                if text_to_find.lower() in text.lower():
                    x, y, w, h = data['left'][i], data['top'][i], data['width'][i], data['height'][i]
                    self.logger.info(f"تم العثور على '{text_to_find}' عبر OCR عند ({x + w // 2}, {y + h // 2})")
                    return {"found": True, "x": x + w // 2, "y": y + h // 2}
            self.logger.warning(f"لم يتم العثور على '{text_to_find}' عبر OCR.")
            return {"found": False}
        except Exception as e:
            self.logger.error(f"خطأ في البحث عن نص عبر OCR: {e}", exc_info=True)
            return {"found": False, "error": str(e)}