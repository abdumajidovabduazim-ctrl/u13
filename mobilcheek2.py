from flask import Flask, request, render_template_string, url_for

app = Flask(__name__)

# iPhone modellari va narxlari (ideal holat)
iphone_prices = {
    "iPhone X": {"65-70": 70, "70-75": 80, "80-85": 90, "90-100": 100},
    "iPhone XS": {"65-70": 80, "70-75": 90, "80-85": 100, "90-100": 110},
    "iPhone XS Max": {"65-70": 120, "70-75": 130, "80-85": 150, "90-100": 160},
    "iPhone 11": {"65-70": 140, "70-75": 149, "80-85": 160, "90-100": 180},
    "iPhone 11 Pro": {"65-70": 149, "70-75": 159, "80-85": 170, "90-100": 180},
    "iPhone 11 Pro Max": {"65-70": 200, "70-75": 220, "80-85": 240, "90-100": 260},
    "iPhone 12": {"65-70": 149, "70-75": 159, "80-85": 169, "90-100": 175},
    "iPhone 12 Pro": {"65-70": 240, "70-75": 256, "80-85": 275, "90-100": 280},
    "iPhone 12 Pro Max": {"65-70": 280, "70-75": 300, "80-85": 320, "90-100": 330},
    "iPhone 13": {"70-75": 345, "80-85": 360, "90-100": 385},
    "iPhone 13 Pro": {"70-75": 400, "80-85": 450, "90-100": 470},
    "iPhone 13 Pro Max": {"70-75": 470, "80-85": 500, "90-100": 530},
    "iPhone 14": {"70-75": 395, "80-85": 420, "90-100": 440},
    "iPhone 14 Pro": {"70-75": 500, "80-85": 530, "90-100": 565},
    "iPhone 14 Pro Max": {"70-75": 600, "80-85": 640, "90-100": 660},
    "iPhone 15": {"70-75": 496, "80-85": 530, "90-100": 570},
    "iPhone 15 Pro": {"70-75": 600, "80-85": 630, "90-100": 660},
    "iPhone 15 Pro Max": {"70-75": 700, "80-85": 750, "90-100": 780},
    "iPhone 16": {"70-75": 600, "80-85": 650, "90-100": 700},
    "iPhone 16 Pro": {"80-90": 770, "90-100": 800},
    "iPhone 16 Pro Max": {"80-85": 900, "90-100": 970},
}

# Xiaomi, Samsung va Boshqa bo‘limlari (hali narxlar tayyor emas)
xiaomi_prices = {}
samsung_prices = {}
other_prices = {}

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    brand = request.form.get("brand", "")
    model = request.form.get("model", "")
    battery = request.form.get("battery", "")
    holat = request.form.get("holat", "ideal")

    # iPhone bo‘limida narx hisoblash
    if request.method == "POST" and brand == "iPhone":
        price = iphone_prices[model][battery]
        result = f"{model} ({battery}%) → 💰 {round(price, 2)} $"

    return render_template_string("""
    <html>
    <head>
        <title>MobilCheek - Telefon narx hisoblagich</title>
        <style>
            body {background:#f0f2f5; font-family: Arial, sans-serif; text-align:center; padding:40px;}
            h1 {color:#1a1a40;}
            form {background:white; display:inline-block; padding:30px; border-radius:15px; box-shadow:0 4px 10px rgba(0,0,0,0.2);}
            select, button {width:250px; padding:8px; margin:10px; border-radius:8px; border:1px solid #ccc;}
            button {background-color:#007bff; color:white; border:none; font-size:16px; cursor:pointer;}
            button:hover {background-color:#0056b3;}
            .result {margin-top:25px; font-size:20px; color:#222; font-weight:bold;}
            .contact {margin-top:20px; background:#ffffffcc; display:inline-block; padding:15px; border-radius:10px;}
            .brand-logo {width:150px; margin-bottom:20px;}
        </style>
    </head>
    <body>
        <img src="{{ url_for('static', filename='logo.png') }}" alt="MobilCheek Logo" class="brand-logo">
        <h1>📱 MobilCheek</h1>
        <h3>Telefon narxini aniqlang 🔋💰</h3>
        <form method="post">
            <label>Brend:</label><br>
            <select name="brand" onchange="this.form.submit()">
                <option value="">Tanlang</option>
                <option value="iPhone" {% if brand=='iPhone' %}selected{% endif %}>iPhone</option>
                <option value="Xiaomi" {% if brand=='Xiaomi' %}selected{% endif %}>Xiaomi / Redmi</option>
                <option value="Samsung" {% if brand=='Samsung' %}selected{% endif %}>Samsung</option>
                <option value="Boshqa" {% if brand=='Boshqa' %}selected{% endif %}>Boshqa modellar</option>
            </select><br>

            {% if brand == 'iPhone' %}
                <label>Model:</label><br>
                <select name="model">
                    {% for m in iphone_prices %}<option value="{{m}}">{{m}}</option>{% endfor %}
                </select><br>

                <label>Batareya foizi:</label><br>
                <select name="battery">
                    <option value="65-70">65–70%</option>
                    <option value="70-75">70–75%</option>
                    <option value="80-85">80–85%</option>
                    <option value="80-90">80–90%</option>
                    <option value="90-100">90–100%</option>
                </select><br>

                <label>Holat:</label><br>
                <select name="holat">
                    <option value="ideal">Ideal (aybsiz)</option>
                </select><br>
            {% endif %}

            <button type="submit">Hisobla</button>
        </form>

        {% if result %}
            <div class="result">{{ result }}</div>
            <div class="contact">
              <p>Agar narx sizga ma'qul bo'lsa, Telegram orqali bog'laning: <b>+998770474741</b></p>
            </div>
        {% elif brand == 'Xiaomi' %}
            <div class="contact">
              <p>Xiaomi / Redmi bo‘limi uchun aniq narxlar bilmoqchi bo‘lsangiz,</p>
              <p>Telegram orqali bog'laning: <b>+998770474741</b></p>
            </div>
        {% elif brand == 'Samsung' %}
            <div class="contact">
              <p>Samsung bo‘limi uchun aniq narxlar bilmoqchi bo‘lsangiz,</p>
              <p>Telegram orqali bog'laning: <b>+998770474741</b></p>
            </div>
        {% elif brand == 'Boshqa' %}
            <div class="contact">
              <p>Boshqa modellar bo‘limi uchun aniq narxlar bilmoqchi bo‘lsangiz,</p>
              <p>Telegram orqali bog'laning: <b>+998770474741</b></p>
            </div>
        {% endif %}

    </body>
    </html>
    """, iphone_prices=iphone_prices, brand=brand, result=result)

if __name__ == "__main__":
    app.run(debug=True)
