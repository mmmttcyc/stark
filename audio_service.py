#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
خدمة الصوت والكلام لـ StarkOS Desktop
تدعم التعرف على الكلام العربي وتحويل النص إلى كلام
"""

import logging
import threading
import queue
import time
import wave
import pyaudio
from typing import Dict, Any, Optional, Callable
import json
import tempfile
import os


class AudioService:
    """خدمة الصوت والكلام"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.is_active = False
        self.is_listening = False
        self.is_speaking = False
        
        # إعدادات الصوت
        self.sample_rate = 16000
        self.chunk_size = 1024
        self.channels = 1
        self.format = pyaudio.paInt16
        
        # كائنات PyAudio
        self.audio = None
        self.input_stream = None
        self.output_stream = None
        
        # خيوط المعالجة
        self.listen_thread = None
        self.speak_thread = None
        
        # طوابير البيانات
        self.audio_queue = queue.Queue()
        self.speech_queue = queue.Queue()
        
        # نماذج الذكاء الاصطناعي (سيتم تحميلها على الجهاز الحقيقي)
        self.stt_model = None  # Speech-to-Text (Whisper أو نموذج عربي)
        self.tts_model = None  # Text-to-Speech (نموذج عربي)
        
        # إعدادات التعرف على الكلام
        self.wake_word = "ستارك"  # كلمة التنشيط
        self.silence_threshold = 500
        self.silence_duration = 2.0
        
        self.logger.info("تم تهيئة خدمة الصوت والكلام")
    
    def start(self):
        """بدء تشغيل الخدمة"""
        try:
            # تهيئة PyAudio
            self.audio = pyaudio.PyAudio()
            
            # تحميل نماذج الذكاء الاصطناعي (على الجهاز الحقيقي)
            self._load_ai_models()
            
            self.is_active = True
            self.logger.info("تم تشغيل خدمة الصوت والكلام")
            
        except Exception as e:
            self.logger.error(f"خطأ في تشغيل خدمة الصوت: {e}")
    
    def stop(self):
        """إيقاف تشغيل الخدمة"""
        self.is_active = False
        self.stop_listening()
        self.stop_speaking()
        
        if self.audio:
            self.audio.terminate()
        
        self.logger.info("تم إيقاف خدمة الصوت والكلام")
    
    def _load_ai_models(self):
        """تحميل نماذج الذكاء الاصطناعي للصوت"""
        try:
            # سيتم تحميل النماذج على الجهاز الحقيقي
            # مثال: Whisper للتعرف على الكلام العربي
            # مثال: نموذج TTS عربي مثل Tacotron2 أو VITS
            
            self.logger.info("تم تحميل نماذج الذكاء الاصطناعي للصوت (محاكاة)")
            
        except Exception as e:
            self.logger.error(f"خطأ في تحميل نماذج الصوت: {e}")
    
    def start_listening(self, callback: Optional[Callable] = None):
        """بدء الاستماع للأوامر الصوتية"""
        if self.is_listening:
            return
        
        try:
            self.is_listening = True
            
            # إنشاء تدفق الإدخال الصوتي
            self.input_stream = self.audio.open(
                format=self.format,
                channels=self.channels,
                rate=self.sample_rate,
                input=True,
                frames_per_buffer=self.chunk_size
            )
            
            # بدء خيط الاستماع
            self.listen_thread = threading.Thread(
                target=self._listen_loop, 
                args=(callback,)
            )
            self.listen_thread.daemon = True
            self.listen_thread.start()
            
            self.logger.info("بدء الاستماع للأوامر الصوتية")
            
        except Exception as e:
            self.logger.error(f"خطأ في بدء الاستماع: {e}")
            self.is_listening = False
    
    def stop_listening(self):
        """إيقاف الاستماع"""
        self.is_listening = False
        
        if self.input_stream:
            self.input_stream.stop_stream()
            self.input_stream.close()
            self.input_stream = None
        
        if self.listen_thread:
            self.listen_thread.join(timeout=1)
        
        self.logger.info("تم إيقاف الاستماع")
    
    def _listen_loop(self, callback: Optional[Callable] = None):
        """حلقة الاستماع الرئيسية"""
        audio_buffer = []
        silence_counter = 0
        
        while self.is_listening:
            try:
                # قراءة البيانات الصوتية
                data = self.input_stream.read(self.chunk_size, exception_on_overflow=False)
                audio_buffer.append(data)
                
                # تحليل مستوى الصوت
                audio_level = self._calculate_audio_level(data)
                
                if audio_level > self.silence_threshold:
                    silence_counter = 0
                else:
                    silence_counter += 1
                
                # إذا انتهى الكلام (صمت لفترة كافية)
                if silence_counter > (self.silence_duration * self.sample_rate / self.chunk_size):
                    if len(audio_buffer) > 10:  # تأكد من وجود محتوى صوتي
                        # معالجة الصوت المسجل
                        audio_data = b''.join(audio_buffer)
                        text = self._speech_to_text(audio_data)
                        
                        if text and callback:
                            callback(text)
                    
                    audio_buffer = []
                    silence_counter = 0
                
            except Exception as e:
                self.logger.error(f"خطأ في حلقة الاستماع: {e}")
                time.sleep(0.1)
    
    def _calculate_audio_level(self, data: bytes) -> float:
        """حساب مستوى الصوت"""
        try:
            import struct
            
            # تحويل البيانات إلى أرقام
            audio_data = struct.unpack(f'{len(data)//2}h', data)
            
            # حساب المتوسط المربع الجذري (RMS)
            rms = (sum(x*x for x in audio_data) / len(audio_data)) ** 0.5
            
            return rms
            
        except Exception as e:
            return 0
    
    def _speech_to_text(self, audio_data: bytes) -> Optional[str]:
        """تحويل الكلام إلى نص"""
        try:
            # حفظ الصوت في ملف مؤقت
            with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as temp_file:
                # كتابة ملف WAV
                with wave.open(temp_file.name, 'wb') as wav_file:
                    wav_file.setnchannels(self.channels)
                    wav_file.setsampwidth(self.audio.get_sample_size(self.format))
                    wav_file.setframerate(self.sample_rate)
                    wav_file.writeframes(audio_data)
                
                # استخدام نموذج التعرف على الكلام (سيتم تفعيله على الجهاز الحقيقي)
                # مثال: Whisper أو نموذج عربي متخصص
                text = self._process_with_stt_model(temp_file.name)
                
                # حذف الملف المؤقت
                os.unlink(temp_file.name)
                
                return text
                
        except Exception as e:
            self.logger.error(f"خطأ في تحويل الكلام إلى نص: {e}")
            return None
    
    def _process_with_stt_model(self, audio_file: str) -> Optional[str]:
        """معالجة الصوت باستخدام نموذج التعرف على الكلام"""
        try:
            # محاكاة لمعالجة الصوت (سيتم استبدالها بنموذج حقيقي)
            # مثال: استخدام Whisper أو نموذج عربي
            
            # في الجهاز الحقيقي:
            # import whisper
            # model = whisper.load_model("large")
            # result = model.transcribe(audio_file, language="ar")
            # return result["text"]
            
            # محاكاة للتطوير
            return "نص محاكي من التعرف على الكلام (سيتم تفعيل النموذج الحقيقي على جهازك)"
            
        except Exception as e:
            self.logger.error(f"خطأ في معالجة الصوت: {e}")
            return None
    
    def speak_text(self, text: str, voice: str = "arabic_female"):
        """تحويل النص إلى كلام"""
        try:
            if self.is_speaking:
                self.logger.warning("النظام يتكلم بالفعل")
                return
            
            self.is_speaking = True
            
            # إنشاء خيط للكلام
            self.speak_thread = threading.Thread(
                target=self._speak_text_thread, 
                args=(text, voice)
            )
            self.speak_thread.daemon = True
            self.speak_thread.start()
            
        except Exception as e:
            self.logger.error(f"خطأ في تحويل النص إلى كلام: {e}")
            self.is_speaking = False
    
    def _speak_text_thread(self, text: str, voice: str):
        """خيط تحويل النص إلى كلام"""
        try:
            # تحويل النص إلى صوت باستخدام نموذج TTS
            audio_data = self._text_to_speech(text, voice)
            
            if audio_data:
                # تشغيل الصوت
                self._play_audio(audio_data)
            
        except Exception as e:
            self.logger.error(f"خطأ في خيط الكلام: {e}")
        finally:
            self.is_speaking = False
    
    def _text_to_speech(self, text: str, voice: str) -> Optional[bytes]:
        """تحويل النص إلى صوت"""
        try:
            # استخدام نموذج TTS (سيتم تفعيله على الجهاز الحقيقي)
            # مثال: استخدام نموذج عربي مثل VITS أو Tacotron2
            
            # في الجهاز الحقيقي:
            # من المكتبات المتاحة: gTTS, pyttsx3, أو نماذج متقدمة
            
            # محاكاة للتطوير
            self.logger.info(f"تحويل النص إلى كلام: {text}")
            
            # إنشاء صوت محاكي (نغمة بسيطة)
            duration = len(text) * 0.1  # مدة تقريبية
            sample_rate = 22050
            frequency = 440  # نغمة A4
            
            import numpy as np
            t = np.linspace(0, duration, int(sample_rate * duration))
            audio_wave = np.sin(2 * np.pi * frequency * t) * 0.3
            
            # تحويل إلى bytes
            audio_bytes = (audio_wave * 32767).astype(np.int16).tobytes()
            
            return audio_bytes
            
        except Exception as e:
            self.logger.error(f"خطأ في تحويل النص إلى صوت: {e}")
            return None
    
    def _play_audio(self, audio_data: bytes):
        """تشغيل البيانات الصوتية"""
        try:
            # إنشاء تدفق الإخراج الصوتي
            output_stream = self.audio.open(
                format=pyaudio.paInt16,
                channels=1,
                rate=22050,
                output=True
            )
            
            # تشغيل الصوت
            chunk_size = 1024
            for i in range(0, len(audio_data), chunk_size):
                chunk = audio_data[i:i+chunk_size]
                output_stream.write(chunk)
            
            # إغلاق التدفق
            output_stream.stop_stream()
            output_stream.close()
            
        except Exception as e:
            self.logger.error(f"خطأ في تشغيل الصوت: {e}")
    
    def process_audio_command(self, nlp_result: Dict[str, Any]) -> str:
        """معالجة الأوامر الصوتية"""
        try:
            audio_type = nlp_result.get('parameters', {}).get('audio_type', 'unknown')
            
            if audio_type == 'listen':
                if not self.is_listening:
                    self.start_listening()
                    return "بدأت الاستماع للأوامر الصوتية"
                else:
                    return "أنا أستمع بالفعل"
            
            elif audio_type == 'record':
                return self._start_recording()
            
            elif audio_type == 'speak':
                text_to_speak = nlp_result.get('parameters', {}).get('text_to_speak', '')
                if text_to_speak:
                    self.speak_text(text_to_speak)
                    return f"سأقول: {text_to_speak}"
                else:
                    return "لم تحدد النص المراد نطقه"
            
            else:
                return "نوع الأمر الصوتي غير مدعوم"
                
        except Exception as e:
            return f"خطأ في معالجة الأمر الصوتي: {e}"
    
    def _start_recording(self) -> str:
        """بدء تسجيل صوتي"""
        try:
            # تنفيذ تسجيل صوتي (سيتم تطويره لاحقاً)
            return "بدء التسجيل الصوتي (قيد التطوير)"
            
        except Exception as e:
            return f"خطأ في بدء التسجيل: {e}"
    
    def get_audio_devices(self) -> Dict[str, Any]:
        """الحصول على قائمة أجهزة الصوت المتاحة"""
        try:
            if not self.audio:
                return {"error": "خدمة الصوت غير مفعلة"}
            
            devices = {
                "input_devices": [],
                "output_devices": []
            }
            
            for i in range(self.audio.get_device_count()):
                device_info = self.audio.get_device_info_by_index(i)
                
                if device_info["maxInputChannels"] > 0:
                    devices["input_devices"].append({
                        "index": i,
                        "name": device_info["name"],
                        "channels": device_info["maxInputChannels"]
                    })
                
                if device_info["maxOutputChannels"] > 0:
                    devices["output_devices"].append({
                        "index": i,
                        "name": device_info["name"],
                        "channels": device_info["maxOutputChannels"]
                    })
            
            return devices
            
        except Exception as e:
            return {"error": f"خطأ في الحصول على أجهزة الصوت: {e}"}
    
    def set_wake_word(self, wake_word: str):
        """تعيين كلمة التنشيط"""
        self.wake_word = wake_word.lower()
        self.logger.info(f"تم تعيين كلمة التنشيط: {wake_word}")
    
    def get_status(self) -> Dict[str, Any]:
        """الحصول على حالة خدمة الصوت"""
        return {
            "is_active": self.is_active,
            "is_listening": self.is_listening,
            "is_speaking": self.is_speaking,
            "wake_word": self.wake_word,
            "sample_rate": self.sample_rate
        }

