import whisper
import transformers

# تحميل Whisper للتعرف على الكلام العربي
print("Downloading Whisper model...")
model = whisper.load_model("large")
print("Whisper model downloaded.")

# تحميل نموذج للغة العربية
print("Downloading Arabic language model...")
from transformers import pipeline
nlp = pipeline("text-generation", model="aubmindlab/bert-base-arabertv02")
print("Arabic language model downloaded.")

print("تم تحميل النماذج بنجاح!")