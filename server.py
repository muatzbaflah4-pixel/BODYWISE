from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai
from dotenv import load_dotenv
import os

# تحميل الإعدادات
load_dotenv()

app = Flask(__name__)
CORS(app)

# مفتاح Gemini
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("لم يتم العثور على GEMINI_API_KEY في ملف .env")

client = genai.Client(api_key=API_KEY)


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()

        if not data or not data.get("message"):
            return jsonify({"error": "اكتب سؤالك أولاً"}), 400

        question = data["message"]

        prompt = f"""
أنت المساعد الصحي الذكي لموقع BODYWISE.

تحدث باللغة العربية وبأسلوب واضح ولطيف.

قواعد مهمة:
- قدم معلومات صحية عامة وتوعوية.
- لا تشخّص الأمراض ولا تصف الأدوية.
- إذا كان المستخدم أقل من 18 سنة، لا تقدم له حميات تنحيف أو أهداف سعرات لتقليل الوزن.
- لا تقترح تجويع النفس أو تخطي الوجبات.
- شجّع على التغذية المتوازنة والنوم والحركة المناسبة.
- وجّه المستخدم إلى ولي أمره أو مختص صحي عند الحاجة.
- لا تخترع معلومات طبية.

سؤال المستخدم:
{question}
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return jsonify({
            "reply": response.text
        })

    except Exception as e:
        print("Error:", str(e))
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)