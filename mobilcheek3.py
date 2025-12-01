from flask import Flask, request, render_template_string

app = Flask(__name__)

# iPhone narxlar
iphone_prices = {
    "iPhone X": {"65-70": 70, "70-75": 80, "80-85": 90, "90-100": 100},
    "iPhone XS": {"65-70": 80, "70-75": 90, "80-85": 100, "90-100": 110},
    "iPhone XS Max": {"65-70": 120, "70-75": 130, "80-85": 150, "90-100": 160},
    "iPhone 11": {"65-70": 140, "70-75": 149, "80-85": 160, "90-100": 180},
    # ... qolgan modellaringiz
}

@app.route("/", methods=["GET","POST"])
def home():
    result = ""
    brand = ""
    model = ""
    battery = ""
    box = ""

    if request.method=="POST":
        brand = request.form.get("brand")
        model = request.form.get("model")
        battery = request.form.get("battery")
        box = request.form.get("box")

        if brand=="iPhone":
            if not model or not battery:
                result = "❗ Iltimos, model va batareya foizini tanlang."
            else:
                try:
                    price = iphone_prices[model][battery]
                    if box=="no":
                        price -= 35
                    result = f"""
                    📱 {model} ({battery}%) narxi: 💰 {price}$ <br><br>
                    Narxi belgilangandan so‘ng, agar sizga to‘g‘ri kelsa — <br>
                    Mobilcheek bilan bog‘laning! <br>
                    📞 Telegram: +998770474741
                    """
                except KeyError:
                    result = f"{model} uchun {battery}% ma'lumot topilmadi."
        elif brand in ["Xiaomi","Samsung","Boshqa"]:
            result = f"{brand} bo‘limi narxlari uchun Telegram orqali bog'laning: +998770474741"

    return render_template_string("""
    <html>
    <head>
        <title>MobilCheek</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            body { font-family: Arial; text-align:center; background:#f6f6f6; }
            .card { background:white; padding:20px; margin:20px auto; width:90%; max-width:450px; border-radius:15px; box-shadow:0 0 10px #aaa; }
            select, button { padding:10px; margin:5px; width:90%; border-radius:10px; font-size:16px; }
            button { background:#4CAF50; color:white; font-weight:bold; }
            .result { margin-top:20px; font-size:16px; }
            img.logo { width:120px; margin-bottom:15px; }
        </style>
    </head>
    <body>
        <div class="card">
            <img src="{{url_for('static', filename='logo.png')}}" class="logo">
            <h2>📱 MobilCheek</h2>
            <form method="post">
                <label>Brendni tanlang:</label><br>
                <select name="brand" onchange="this.form.submit()">
                    <option value="">--Tanlang--</option>
                    <option value="iPhone" {% if brand=='iPhone' %}selected{% endif %}>iPhone</option>
                    <option value="Xiaomi" {% if brand=='Xiaomi' %}selected{% endif %}>Xiaomi / Redmi</option>
                    <option value="Samsung" {% if brand=='Samsung' %}selected{% endif %}>Samsung</option>
                    <option value="Boshqa" {% if brand=='Boshqa' %}selected{% endif %}>Boshqa modellar</option>
                </select><br><br>

                {% if brand=="iPhone" %}
                <label>Modelni tanlang:</label><br>
                <select name="model" onchange="this.form.submit()">
                    <option value="">--Tanlang--</option>
                    {% for m in iphone_prices.keys() %}
                    <option value="{{m}}" {% if model==m %}selected{% endif %}>{{m}}</option>
                    {% endfor %}
                </select><br>

                <label>Batareya foizini tanlang:</label><br>
                <select name="battery">
                    <option value="">--Tanlang--</option>
                    {% if model %}
                        {% for b in iphone_prices[model].keys() %}
                        <option value="{{b}}" {% if battery==b %}selected{% endif %}>{{b}}%</option>
                        {% endfor %}
                    {% endif %}
                </select><br>

                <label>Karobka / hujjat:</label><br>
                <select name="box">
                    <option value="yes" {% if box=='yes' %}selected{% endif %}>Bor</option>
                    <option value="no" {% if box=='no' %}selected{% endif %}>Yo‘q (-35$)</option>
                </select><br><br>
                {% endif %}

                <button type="submit">Narxni ko‘rsatish</button>
            </form>

            <div class="result">{{result|safe}}</div>
        </div>
    </body>
    </html>
    """, iphone_prices=iphone_prices, result=result, brand=brand, model=model, battery=battery, box=box)

if __name__=="__main__":
    # Telefon va boshqa qurilmalardan ishlash uchun
    app.run(host="0.0.0.0", port=5000, debug=True)




