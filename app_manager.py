#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import logging, json, time
from typing import Dict, Any, List
from pathlib import Path
from PyQt5.QtCore import QObject, pyqtSignal, QRunnable, QThreadPool
from src.services.vision_service import VisionService
from src.services.automation_service import AutomationService
from src.services.audio_service import AudioService
from src.services.memory_service import MemoryService
from llama_cpp import Llama

class TaskRunner(QRunnable):
    def __init__(self, func, *args, **kwargs):
        super().__init__()
        self.func = func
        self.args = args
        self.kwargs = kwargs
    def run(self):
        try:
            self.func(*self.args, **self.kwargs)
        except Exception as e:
            logging.getLogger("TaskRunner").error(f"Error in background task", exc_info=True)

class AppManager(QObject):
    status_changed = pyqtSignal(str)
    update_chat_display = pyqtSignal(str, str)
    error_occurred = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.project_root = Path(__file__).resolve().parent.parent
        self.logger = logging.getLogger(__name__)
        self.is_running = False
        self.thread_pool = QThreadPool()
        self.services: Dict[str, Any] = {}
        self.llm_reasoning = None
        self.conversation_history = []
        self.tools_prompt = """You are StarkOS, an AI agent controlling a computer. Given a user's request and a description of the screen, generate a JSON plan of tool calls to achieve the user's goal.

Available Tools:
- {"tool": "click_on_text", "params": {"text_to_find": "<text_on_an_element>", "comment": "Clicking the button/link with this text."}}
- {"tool": "type", "params": {"text": "<text_to_type>", "comment": "Typing text into the active field."}}
- {"tool": "press_key", "params": {"key": "<special_key_name e.g., 'enter' or 'esc'>", "comment": "Pressing a special key."}}
- {"tool": "open_website", "params": {"url": "<full_url_including_https>", "comment": "Opening a website."}}
- {"tool": "answer_user", "params": {"text": "<response_to_the_user>", "comment": "Answering the user directly."}}

Respond ONLY with a valid JSON array of tool calls."""
        
        task = TaskRunner(self._initialize_systems)
        self.thread_pool.start(task)

    def _initialize_systems(self):
        try:
            self.logger.info("--- بدء تهيئة الأنظمة من المسار: %s ---", self.project_root)
            self.services['automation'] = AutomationService()
            self.services['vision'] = VisionService(self.project_root)
            self.services['audio'] = AudioService()
            self.services['memory'] = MemoryService(self.project_root)
            for service in self.services.values(): service.start()
            
            model_path = str(self.project_root / "models" / "Meta-Llama-3-8B-Instruct.Q4_K_M.gguf")
            self.logger.info(f"بدء تحميل العقل المفكر من: {model_path}")
            self.llm_reasoning = Llama(model_path=model_path, n_ctx=4096, n_gpu_layers=-1, verbose=False)
            
            self.is_running = True
            self.status_changed.emit("يعمل")
            self.logger.info("✅ StarkOS جاهز ومنطلق!")
        except Exception as e:
            self.logger.critical(f"فشل كارثي في التهيئة: {e}", exc_info=True)
            self.error_occurred.emit(f"فشل التهيئة: {e}")

    def stop(self):
        if not self.is_running: return
        self.is_running = False
        self.logger.info("إيقاف الأنظمة...")
        for service in reversed(list(self.services.values())):
            if hasattr(service, 'stop'): service.stop()
        self.llm_reasoning = None
        self.status_changed.emit("متوقف")
        
    def process_command(self, command: str):
        if not self.is_running:
            self.update_chat_display.emit("StarkOS", "النظام غير جاهز بعد، الرجاء الانتظار...")
            return
        task = TaskRunner(self._execute_command_flow, command)
        self.thread_pool.start(task)

    def _execute_command_flow(self, command: str):
        try:
            self.conversation_history.append({"role": "user", "content": command})
            self.update_chat_display.emit("👁️ الإدراك", "أقوم بتحليل الشاشة وطلبك...")
            
            vision_service = self.services['vision']
            vision_model = vision_service.load_model_instance()
            desc_result = vision_service.analyze_with_model(vision_model, "Describe the screen, focusing on actionable elements.")
            vision_service.release_model_instance(vision_model)
            if 'error' in desc_result: raise Exception(f"Vision Error: {desc_result['error']}")
            
            self.update_chat_display.emit("🤖 التفكير", f"الشاشة تحتوي على:\n{desc_result['description'][:200]}...\n\nأضع خطة الآن...")
            plan_result = self._create_plan(command, desc_result['description'])
            if "error" in plan_result: raise Exception(f"Planning Error: {plan_result['error']}")
            
            plan: List[Dict] = plan_result.get("plan", [])
            for i, step in enumerate(plan):
                tool, params = step.get("tool"), step.get("params", {})
                comment = params.get("comment", "...")
                self.update_chat_display.emit(f"⏳ خطوة {i+1}: {comment}", f"تنفيذ: {tool}")
                response = self.execute_tool(tool, params)
                self.logger.info(f"نتيجة الخطوة '{tool}': {response}")
                time.sleep(1.5)
            
            final_response = "اكتمل تنفيذ المهمة بنجاح!"
            self.update_chat_display.emit("✅ النتيجة", final_response)
            self.conversation_history.append({"role": "assistant", "content": final_response})
            self.services['memory'].save_interaction(command, "Success", plan)
            
        except Exception as e:
            error_msg = f"فشل في تنفيذ المهمة: {e}"
            self.logger.error(error_msg, exc_info=True)
            self.update_chat_display.emit("❌ خطأ", error_msg)

    def _create_plan(self, command: str, screen_description: str) -> dict:
        history = "\n".join([f"{msg['role']}: {msg['content']}" for msg in self.conversation_history[-4:]])
        prompt = f"Conversation History:\n{history}\n\n{self.tools_prompt}\nScreen Description: '''{screen_description}'''\nUser Request: '''{command}'''\nJSON Plan:"
        output = self.llm_reasoning(prompt, max_tokens=1024, temperature=0.0)
        plan_text = output['choices'][0]['text']
        self.logger.info(f"الخطة المستلمة من العقل (خام): {plan_text}")

        try:
            start_index = plan_text.find('[')
            end_index = plan_text.rfind(']')
            if start_index != -1 and end_index != -1:
                json_part = plan_text[start_index : end_index + 1]
                self.logger.info(f"الجزء المستخرج كـ JSON: {json_part}")
                return {"plan": json.loads(json_part)}
            else:
                raise ValueError("لم يتم العثور على بداية أو نهاية الـ JSON.")
        except (json.JSONDecodeError, ValueError) as e:
            self.logger.error(f"فشل في تحليل خطة JSON بعد التنظيف: {e}")
            return {"error": "لم يتمكن العقل من تكوين خطة JSON صالحة.", "raw_response": plan_text}
    
    def execute_tool(self, tool_name: str, params: dict) -> str:
        automation = self.services['automation']
        vision = self.services['vision']
        
        if tool_name == "click_on_text":
            text_to_find = params.get("text_to_find")
            self.update_chat_display.emit(f"👁️ البحث الدقيق", f"أبحث عن '{text_to_find}' على الشاشة...")
            vision_result = vision.find_text_on_screen(text_to_find)
            if vision_result.get("found"):
                return automation.click_on_screen(vision_result)
            else:
                return f"لم أجد النص '{text_to_find}' لأضغط عليه."
        
        elif tool_name == "type":
            return automation.type_on_screen(params)
        elif tool_name == "press_key":
            return automation.press_key(params)
        elif tool_name == "open_website":
            return automation.open_website(params)
        elif tool_name == "wait":
            time.sleep(params.get("seconds", 1))
            return "Waited."
        elif tool_name == "answer_user":
            self.update_chat_display.emit("StarkOS", params.get("text", "..."))
            return "Answered user."
        else:
            raise ValueError(f"أداة غير معروفة من العقل: {tool_name}")