from flask import Flask, request, render_template_string
import os

app = Flask(__name__)

# Bazaviy yangi narxlar (misol uchun)
BASE_PRICES = {
    "iPhone 13": 650,
    "Samsung S20": 450,
    "Samsung S21": 550,
    "Xiaomi Redmi 9": 120,
}

# Holatga ko'ra foizli kamaytirish (discount)
CONDITION_DISCOUNTS = {
    "Yangi": 0.00,
    "Yaxshi": 0.10,
    "O'rtacha": 0.25,
    "Yomon": 0.40,
}

TEMPLATE = """
<!doctype html>
<html>
  <head>
    <meta charset="utf-8">
    <title>Telefon baholovchi</title>
    <style>
      body { font-family: Arial, sans-serif; max-width: 800px; margin: 20px auto; }
      label { font-weight: bold; }
      textarea { width: 100%; }
      .result { background: #f6f6f6; padding: 10px; border-radius: 6px; }
    </style>
  </head>
  <body>
    <h2>Telefon narxini aniqlash</h2>
    <form method="post" action="/">
      <label>Model:</label><br>
      <select name="model" onchange="document.getElementById('other_model_div').style.display = (this.value==='other') ? 'block' : 'none'">
        {% for m in base_keys %}
          <option value="{{m}}">{{m}}</option>
        {% endfor %}
        <option value="other">Boshqa (qo'lda kiriting)</option>
      </select><br><br>

      <div id="other_model_div" style="display:none;">
        <label>Agar "Boshqa" bo'lsa — model nomi:</label><br>
        <input name="other_model" placeholder="Masalan: Nokia 5.3"><br><br>
      </div>

      <label>Holat:</label><br>
      <select name="condition">
        {% for c in conditions %}
          <option value="{{c}}">{{c}}</option>
        {% endfor %}
      </select><br><br>

      <label>Qo'shimcha ma'lumot (batafsil):</label><br>
      <textarea name="info" rows="4"></textarea><br><br>

      <label>Agar siz o'zingiz belgilagan narxni ko'rsatmoqchi bo'lsangiz, kiriting (USD):</label><br>
      <input name="user_price" placeholder="Masalan: 300 (ixtiyoriy)"><br><br>

      <button type="submit">Narxni hisoblash</button>
    </form>

    {% if result %}
      <hr>
      <div class="result">
        <h3>Natija:</h3>
        <p><b>Model:</b> {{result.model}}</p>
        <p><b>Holat:</b> {{result.condition}}</p>
        <p><b>Taklif qilingan narx (sugest):</b> {{result.suggested_price}}</p>
        {% if result.user_price %}
          <p><b>Siz kiritgan narx:</b> ${{result.user_price}}</p>
        {% endif %}
        <p><b>Izoh:</b> {{result.info}}</p>
      </div>
    {% endif %}
  </body>
</html>
"""

DATA_FILE = "phones_data.txt"


def save_submission(entry: dict):
    """Yuborilgan ma'lumotni DATA_FILE ga qo'shadi (oddiy tekst formatida)."""
    line = f"Model: {entry['model']} | Holat: {entry['condition']} | Suggested: {entry['suggested_price']} | UserPrice: {entry.get('user_price')} | Info: {entry.get('info','-')}\n"
    with open(DATA_FILE, "a", encoding="utf-8") as f:
        f.write(line)


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        model = request.form.get('model')
        other_model = request.form.get('other_model', '').strip()
        if model == 'other' and other_model:
            model_name = other_model
            base_price = None
        else:
            model_name = model
            base_price = BASE_PRICES.get(model)

        condition = request.form.get('condition')
        info = request.form.get('info', '').strip() or '-'
        user_price_raw = request.form.get('user_price', '').strip()
        try:
            user_price = float(user_price_raw) if user_price_raw else None
        except ValueError:
            user_price = None

        if base_price is not None:
            discount = CONDITION_DISCOUNTS.get(condition, 0.30)
            suggested = int(round(base_price * (1 - discount)))
            suggested_display = f"${suggested}"
        else:
            suggested_display = "Bazada yo'q — iltimos o'zingiz narx kiriting"

        result = {
            'model': model_name,
            'condition': condition,
            'info': info,
            'suggested_price': suggested_display,
            'user_price': user_price
        }

        # Saqlab qo'yamiz
        try:
            save_submission({
                'model': model_name,
                'condition': condition,
                'suggested_price': suggested_display,
                'user_price': user_price,
                'info': info
            })
        except Exception as e:
            # Agar faylga yozishda xato bo'lsa — ishlashni davom ettiramiz, lekin log qilamiz
            print('Data save error:', e)

    return render_template_string(TEMPLATE, base_keys=BASE_PRICES.keys(), conditions=CONDITION_DISCOUNTS.keys(), result=result)


if __name__ == '__main__':
    # Flask serverni ishga tushirish
    # Terminalda: pip install flask
    # va: python mobilcheek.py
    app.run(debug=True)
