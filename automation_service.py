#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import logging
from typing import Dict, Any
import webbrowser
import pyautogui
import time

class AutomationService:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.screen_width, self.screen_height = pyautogui.size()

    def start(self): self.is_active = True
    def stop(self): self.is_active = False

    def click_on_screen(self, params: Dict) -> str:
        x = params.get('x')
        y = params.get('y')
        if x is None or y is None:
            x, y = self.screen_width // 2, self.screen_height // 2
        pyautogui.click(x, y)
        return f"Clicked on ({x}, {y})."
    
    def type_on_screen(self, params: Dict) -> str:
        text_to_type = params.get('text', '')
        pyautogui.write(text_to_type, interval=0.05)
        return f"Typed: '{text_to_type}'."
        
    def press_key(self, params: Dict) -> str:
        key = params.get('key', '')
        pyautogui.press(key)
        return f"Pressed key '{key}'."

    def open_website(self, params: Dict) -> str:
        url = params.get('url', '')
        webbrowser.open(url, new=2)
        return f"Opened website {url}."