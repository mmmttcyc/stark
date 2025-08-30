import logging
from pathlib import Path
from llama_cpp import Llama
import sys

# إعداد بسيط للطباعة في نافذة الأوامر
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def verify_model(model_name: str, model_path: str, is_vision_model: bool = False, mmproj_path: str = None):
    """
    يحاول تحميل نموذج واحد ويعرض النتيجة.
    """
    logging.info(f"--- بدء التحقق من نموذج: {model_name} ---")
    logging.info(f"المسار: {model_path}")
    
    if not Path(model_path).exists():
        logging.error(f"❌ فشل: الملف غير موجود في المسار المحدد!")
        return False
        
    try:
        if is_vision_model:
            if not mmproj_path or not Path(mmproj_path).exists():
                logging.error(f"❌ فشل: ملف LLaVA المساعد (mmproj) غير موجود!")
                return False
            
            llm = Llama(
                model_path=model_path,
                chat_format="llava-1-5",
                clip_model_path=mmproj_path,
                n_ctx=2048,
                n_gpu_layers=-1, # استخدم كل طبقات كرت الشاشة
                verbose=False,
            )
        else:
            llm = Llama(
                model_path=model_path,
                n_ctx=4096,
                n_gpu_layers=-1, # استخدم كل طبقات كرت الشاشة
                verbose=False
            )
        
        logging.info(f"✅ نجاح! تم تحميل نموذج '{model_name}' بنجاح.")
        # تحرير الذاكرة
        del llm
        return True
    except Exception as e:
        logging.error(f"❌ فشل: حدث خطأ أثناء تحميل نموذج '{model_name}'.")
        logging.error(f"تفاصيل الخطأ: {e}", exc_info=True)
        return False

def main():
    """
    الدالة الرئيسية لتشغيل عملية التحقق.
    """
    project_root = Path(__file__).resolve().parent
    
    # 1. التحقق من نموذج العقل (Llama 3)
    llama_path = str(project_root / "models" / "Meta-Llama-3-8B-Instruct.Q4_K_M.gguf")
    llama_success = verify_model("العقل المفكر (Llama 3)", llama_path)
    
    print("\n" + "="*50 + "\n")
    
    # 2. التحقق من نموذج الرؤية (LLaVA)
    llava_path = str(project_root / "models" / "ggml-model-q4_k.gguf")
    mmproj_path = str(project_root / "models" / "mmproj-model-f16.gguf")
    vision_success = verify_model("العين الخارقة (LLaVA)", llava_path, is_vision_model=True, mmproj_path=mmproj_path)

    print("\n" + "="*50 + "\n")

    if llama_success and vision_success:
        logging.info("🎉🎉🎉 تهانينا! جميع النماذج سليمة وجاهزة للإقلاع الصاروخي!")
        logging.info("يمكنك الآن تشغيل التطبيق الرئيسي بثقة عبر الأمر: python src/main.py")
    else:
        logging.error("💥 هناك مشكلة في أحد النماذج. الرجاء مراجعة الأخطاء أعلاه.")
        logging.error("تأكد من أن أسماء الملفات في هذا السكربت تطابق أسماء الملفات التي قمت بتنزيلها بالضبط.")

if __name__ == "__main__":
    main()