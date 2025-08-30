# 📋 دليل التثبيت المفصل - StarkOS Desktop

هذا الدليل يوضح خطوات التثبيت التفصيلية لـ StarkOS Desktop على أنظمة التشغيل المختلفة.

## 🖥️ متطلبات النظام

### الحد الأدنى
- **المعالج:** Intel Core i3 أو AMD Ryzen 3 (أو ما يعادلهما)
- **الذاكرة:** 4 GB RAM
- **التخزين:** 2 GB مساحة فارغة
- **نظام التشغيل:** Windows 10/11، macOS 10.14+، Ubuntu 18.04+

### الموصى به
- **المعالج:** Intel Core i5 أو AMD Ryzen 5 (أو أفضل)
- **الذاكرة:** 8 GB RAM أو أكثر
- **التخزين:** 10 GB مساحة فارغة (للنماذج الكاملة)
- **كرت الرسوميات:** NVIDIA GTX 1060 أو أفضل (للنماذج المتقدمة)

## 🐍 تثبيت Python

### Windows

1. **تحميل Python:**
   - اذهب إلى [python.org](https://www.python.org/downloads/)
   - حمل Python 3.8 أو أحدث
   - **مهم:** تأكد من تحديد "Add Python to PATH"

2. **التحقق من التثبيت:**
```cmd
python --version
pip --version
```

### macOS

```bash
# باستخدام Homebrew (الطريقة الموصى بها)
brew install python@3.11

# أو تحميل من python.org
```

### Linux (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

## 📦 تثبيت Node.js (لـ n8n)

### Windows
1. اذهب إلى [nodejs.org](https://nodejs.org/)
2. حمل النسخة LTS
3. شغل المثبت واتبع التعليمات

### macOS
```bash
# باستخدام Homebrew
brew install node

# أو تحميل من nodejs.org
```

### Linux
```bash
# Ubuntu/Debian
curl -fsSL https://deb.nodesource.com/setup_lts.x | sudo -E bash -
sudo apt-get install -y nodejs

# أو باستخدام snap
sudo snap install node --classic
```

## 🔧 تثبيت المتطلبات الإضافية

### Windows

1. **Visual Studio Build Tools:**
```cmd
# لتثبيت المكتبات التي تحتاج compilation
# حمل من: https://visualstudio.microsoft.com/visual-cpp-build-tools/
```

2. **Tesseract OCR:**
```cmd
# حمل من: https://github.com/UB-Mannheim/tesseract/wiki
# أو باستخدام chocolatey
choco install tesseract
```

3. **PortAudio (للصوت):**
```cmd
# سيتم تثبيته تلقائياً مع PyAudio
```

### macOS

```bash
# Tesseract OCR
brew install tesseract tesseract-lang

# PortAudio
brew install portaudio

# إضافية للرؤية الحاسوبية
brew install opencv
```

### Linux (Ubuntu/Debian)

```bash
# تحديث النظام
sudo apt update && sudo apt upgrade -y

# مكتبات النظام المطلوبة
sudo apt install -y \
    build-essential \
    cmake \
    pkg-config \
    libjpeg-dev \
    libtiff5-dev \
    libpng-dev \
    libavcodec-dev \
    libavformat-dev \
    libswscale-dev \
    libv4l-dev \
    libxvidcore-dev \
    libx264-dev \
    libgtk-3-dev \
    libatlas-base-dev \
    gfortran \
    python3-dev

# Tesseract OCR
sudo apt install -y tesseract-ocr tesseract-ocr-ara tesseract-ocr-eng

# PortAudio للصوت
sudo apt install -y portaudio19-dev python3-pyaudio

# Qt5 للواجهة الرسومية
sudo apt install -y python3-pyqt5 python3-pyqt5.qtmultimedia pyqt5-dev-tools

# مكتبات إضافية
sudo apt install -y espeak espeak-data libespeak1 libespeak-dev
```

## 📥 تحميل وتثبيت StarkOS Desktop

### الطريقة 1: من GitHub

```bash
# استنساخ المشروع
git clone https://github.com/starkos/starkos-desktop.git
cd starkos-desktop

# إنشاء بيئة افتراضية
python -m venv starkos_env

# تفعيل البيئة الافتراضية
# Windows:
starkos_env\Scripts\activate
# macOS/Linux:
source starkos_env/bin/activate

# ترقية pip
pip install --upgrade pip

# تثبيت المتطلبات الأساسية
pip install -r requirements.txt
```

### الطريقة 2: التثبيت المباشر

```bash
# إنشاء مجلد المشروع
mkdir starkos_desktop && cd starkos_desktop

# إنشاء بيئة افتراضية
python -m venv starkos_env
source starkos_env/bin/activate  # أو starkos_env\Scripts\activate على Windows

# تثبيت من PyPI (عندما يصبح متاحاً)
pip install starkos-desktop
```

## 🤖 تثبيت نماذج الذكاء الاصطناعي

### المرحلة 1: النماذج الأساسية

```bash
# تفعيل البيئة الافتراضية أولاً
source starkos_env/bin/activate

# تثبيت المكتبات الأساسية
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# للأجهزة مع NVIDIA GPU:
# pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# تثبيت Transformers
pip install transformers

# تثبيت Whisper للتعرف على الكلام
pip install openai-whisper

# تثبيت مكتبات الرؤية الحاسوبية
pip install opencv-python pytesseract
```

### المرحلة 2: النماذج المتقدمة

```bash
# تثبيت llama-cpp-python لتشغيل Llama محلياً
pip install llama-cpp-python

# للأجهزة مع NVIDIA GPU:
# CMAKE_ARGS="-DLLAMA_CUBLAS=on" pip install llama-cpp-python

# تثبيت مكتبات إضافية
pip install sentence-transformers
pip install accelerate
pip install bitsandbytes  # للتحسين
```

### تحميل النماذج

```python
# تشغيل هذا الكود لتحميل النماذج
import whisper
import transformers

# تحميل Whisper للتعرف على الكلام العربي
model = whisper.load_model("large")

# تحميل نموذج للغة العربية
from transformers import pipeline
nlp = pipeline("text-generation", model="aubmindlab/bert-base-arabertv02")

print("تم تحميل النماذج بنجاح!")
```

## 🔗 تثبيت وإعداد n8n

### تثبيت n8n

```bash
# تثبيت n8n عالمياً
npm install -g n8n

# أو باستخدام npx (بدون تثبيت عالمي)
npx n8n
```

### إعداد n8n

```bash
# إنشاء مجلد لبيانات n8n
mkdir ~/.n8n

# تشغيل n8n لأول مرة
n8n start

# سيفتح على: http://localhost:5678
```

### إعداد Workflows

1. **افتح n8n في المتصفح:** http://localhost:5678
2. **أنشئ حساب جديد**
3. **استورد workflows من مجلد المشروع:**
   - اذهب إلى Settings > Import
   - حدد ملفات .json من مجلد `n8n_workflows/`

## 🚀 تشغيل التطبيق

### التشغيل الأساسي

```bash
# تفعيل البيئة الافتراضية
source starkos_env/bin/activate

# الانتقال إلى مجلد المشروع
cd starkos_desktop_app

# تشغيل التطبيق
python src/main.py
```

### التشغيل مع n8n

```bash
# في terminal منفصل، شغل n8n
n8n start

# في terminal آخر، شغل StarkOS
source starkos_env/bin/activate
cd starkos_desktop_app
python src/main.py
```

### إنشاء اختصار للتشغيل

#### Windows (ملف .bat)

```batch
@echo off
cd /d "C:\path\to\starkos_desktop_app"
call starkos_env\Scripts\activate
python src\main.py
pause
```

#### macOS/Linux (ملف .sh)

```bash
#!/bin/bash
cd "/path/to/starkos_desktop_app"
source starkos_env/bin/activate
python src/main.py
```

## 🔍 اختبار التثبيت

### اختبار سريع

```bash
# تشغيل اختبارات النظام
python -c "
import sys
print(f'Python: {sys.version}')

try:
    import PyQt5
    print('✅ PyQt5: متوفر')
except ImportError:
    print('❌ PyQt5: غير متوفر')

try:
    import cv2
    print('✅ OpenCV: متوفر')
except ImportError:
    print('❌ OpenCV: غير متوفر')

try:
    import requests
    print('✅ Requests: متوفر')
except ImportError:
    print('❌ Requests: غير متوفر')

print('اختبار التثبيت مكتمل!')
"
```

### اختبار الخدمات

```bash
# تشغيل اختبار شامل
python src/test_installation.py
```

## 🛠️ استكشاف الأخطاء الشائعة

### خطأ في PyQt5

```bash
# Linux
sudo apt install python3-pyqt5

# Windows
pip uninstall PyQt5
pip install PyQt5 --no-cache-dir

# macOS
brew install pyqt5
```

### خطأ في PyAudio

```bash
# Windows
pip install pipwin
pipwin install pyaudio

# Linux
sudo apt install portaudio19-dev
pip install pyaudio

# macOS
brew install portaudio
pip install pyaudio
```

### خطأ في OpenCV

```bash
# إعادة تثبيت OpenCV
pip uninstall opencv-python
pip install opencv-python-headless
```

### خطأ في Tesseract

```bash
# Linux
sudo apt install tesseract-ocr tesseract-ocr-ara

# Windows: تأكد من إضافة Tesseract إلى PATH
# macOS
brew install tesseract
```

### خطأ في n8n

```bash
# تنظيف cache npm
npm cache clean --force

# إعادة تثبيت n8n
npm uninstall -g n8n
npm install -g n8n

# تحقق من المنفذ
netstat -an | grep 5678
```

## 📊 مراقبة الأداء

### أدوات المراقبة

```bash
# مراقبة استخدام الذاكرة
pip install psutil

# مراقبة GPU (إذا متوفر)
pip install gpustat
```

### تحسين الأداء

```bash
# تفعيل التسريع للنماذج
export CUDA_VISIBLE_DEVICES=0  # للـ GPU
export OMP_NUM_THREADS=4       # للـ CPU
```

## 🔄 التحديث

### تحديث StarkOS

```bash
# تحديث من Git
git pull origin main

# تحديث المتطلبات
pip install -r requirements.txt --upgrade
```

### تحديث النماذج

```bash
# تحديث النماذج المحلية
python scripts/update_models.py
```

## 📞 الحصول على المساعدة

إذا واجهت أي مشاكل:

1. **تحقق من ملف السجل:** `logs/starkos.log`
2. **راجع الأخطاء الشائعة** في هذا الدليل
3. **ابحث في GitHub Issues:** [github.com/starkos/starkos-desktop/issues](https://github.com/starkos/starkos-desktop/issues)
4. **أنشئ issue جديد** مع تفاصيل المشكلة
5. **انضم إلى مجتمعنا:** [community.starkos.ai](https://community.starkos.ai)

---

**تهانينا! 🎉 أنت الآن جاهز لاستخدام StarkOS Desktop**

