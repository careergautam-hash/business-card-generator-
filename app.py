"""
🏪 BEGUSARAI SMALL BUSINESS CARD GENERATOR
Single-file Flask webtool. No database, no login, no API keys.

Local run:
    pip install flask
    python app.py

GitHub Codespaces / Render:
    Start command: gunicorn app:app
"""

import os
from flask import Flask, render_template_string

app = Flask(__name__)

CATEGORIES = {
    "kirana":     {"emoji": "🛒", "label": "किराना / Kirana Store"},
    "sweets":     {"emoji": "🍬", "label": "मिठाई दुकान / Sweet Shop"},
    "mobile":     {"emoji": "📱", "label": "मोबाइल रिपेयर / Mobile Repair"},
    "tailor":     {"emoji": "🧵", "label": "दर्जी / Tailor"},
    "coaching":   {"emoji": "📚", "label": "कोचिंग / Coaching"},
    "salon":      {"emoji": "💈", "label": "सैलून / Salon"},
    "restaurant": {"emoji": "🍽️", "label": "रेस्टोरेंट / Restaurant"},
    "medical":    {"emoji": "💊", "label": "मेडिकल / Medical Store"},
    "hardware":   {"emoji": "🔧", "label": "हार्डवेयर / Hardware"},
    "other":      {"emoji": "🏪", "label": "अन्य / Other"},
}

HTML = r"""
<!DOCTYPE html>
<html lang="hi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>🏪 Begusarai Business Card</title>
<style>
  * { margin:0; padding:0; box-sizing:border-box; }
  body {
    min-height:100vh;
    background: linear-gradient(135deg, #fff7e6 0%, #ffe4c4 100%);
    font-family: 'Segoe UI', -apple-system, Roboto, sans-serif;
    padding:16px; color:#2a1a0a;
  }
  .wrap { max-width:520px; margin:0 auto; }
  .header { text-align:center; margin-bottom:22px; }
  .header h1 { font-size:1.6rem; color:#8b3a00; line-height:1.2; text-shadow:0 1px 0 #fff; }
  .header .sub { font-size:0.85rem; color:#a05a20; margin-top:4px; }
  .card {
    background:#fff; border-radius:22px; padding:24px 20px;
    box-shadow: 0 8px 30px rgba(139,58,0,0.12);
    border:1px solid #ffe0b3;
  }
  label { display:block; font-size:0.9rem; font-weight:700; color:#6b3a10; margin:14px 0 6px; }
  label:first-of-type { margin-top:0; }
  input, select {
    width:100%; padding:12px 14px; font-size:1rem;
    border:1.5px solid #e8c9a0; border-radius:12px;
    background:#fffdf8; color:#2a1a0a; outline:none; font-family:inherit;
  }
  input:focus, select:focus { border-color:#d97706; background:#fff; }
  .row { display:flex; gap:10px; }
  .row > div { flex:1; }
  .btn {
    width:100%; margin-top:22px; padding:16px; border:none;
    border-radius:14px; cursor:pointer; font-size:1.05rem;
    font-weight:800; color:#fff;
    background: linear-gradient(135deg,#d97706,#b45309);
    box-shadow: 0 6px 18px rgba(180,83,9,0.35);
    transition: transform .15s;
  }
  .btn:hover { transform: translateY(-2px); }
  .btn:active { transform: translateY(0); }
  .result { display:none; margin-top:20px; }
  .biz-card {
    background: linear-gradient(135deg,#8b3a00,#d97706);
    border-radius:20px; padding:24px; color:#fff;
    box-shadow: 0 12px 30px rgba(139,58,0,0.3);
    position:relative; overflow:hidden;
  }
  .biz-card::after {
    content:''; position:absolute; top:-40px; right:-40px;
    width:140px; height:140px; border-radius:50%;
    background:rgba(255,255,255,0.08);
  }
  .biz-cat { font-size:0.8rem; opacity:0.85; margin-bottom:6px; }
  .biz-name { font-size:1.6rem; font-weight:800; line-height:1.2; }
  .biz-tag { font-size:0.95rem; opacity:0.9; margin-top:6px; font-style:italic; }
  .biz-info { margin-top:18px; font-size:0.95rem; line-height:1.8; }
  .biz-info div { display:flex; align-items:center; gap:8px; }
  .biz-info .ico { font-size:1.1rem; }
  .biz-upi {
    margin-top:14px; background:rgba(255,255,255,0.15);
    padding:10px 14px; border-radius:10px; font-size:0.9rem;
    font-weight:700; letter-spacing:0.5px;
  }
  .actions { margin-top:18px; display:grid; gap:10px; }
  .action-btn {
    display:flex; align-items:center; justify-content:center; gap:8px;
    padding:14px; border-radius:12px; font-size:0.95rem; font-weight:700;
    text-decoration:none; border:none; cursor:pointer; font-family:inherit;
  }
  .wa { background:#25D366; color:#fff; }
  .map { background:#4285f4; color:#fff; }
  .print { background:#f3f4f6; color:#374151; }
  .again {
    width:100%; margin-top:12px; padding:14px; background:transparent;
    border:2px solid #b45309; color:#b45309; border-radius:12px;
    font-weight:700; font-size:0.95rem; cursor:pointer;
  }
  .toast {
    position:fixed; bottom:24px; left:50%; transform:translateX(-50%);
    background:#111; color:#fff; padding:12px 22px; border-radius:30px;
    font-size:0.9rem; opacity:0; transition:opacity .3s; pointer-events:none;
  }
  .toast.show { opacity:1; }
  @media print {
    body { background:#fff; padding:0; }
    .card, .header .sub, .actions, .again, .toast { display:none !important; }
    .result { display:block !important; margin:0; }
    .biz-card { box-shadow:none; border-radius:0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  }
</style>
</head>
<body>
<div class="wrap">
  <div class="header">
    <h1>🏪 अपना बिज़नेस कार्ड बनाएं</h1>
    <div class="sub">Begusarai Small Business · Digital Card Generator</div>
  </div>

  <div class="card" id="formCard">
    <label>दुकान का नाम / Business Name</label>
    <input id="name" placeholder="e.g. Sharma Kirana Store" maxlength="40">

    <label>श्रेणी / Category</label>
    <select id="category">
      <option value="">-- चुनें / Select --</option>
      {% for key, c in categories.items() %}
        <option value="{{ key }}">{{ c.emoji }} {{ c.label }}</option>
      {% endfor %}
    </select>

    <label>टैगलाइन / Tagline (optional)</label>
    <input id="tagline" placeholder="e.g. सही दाम, तेज़ सर्विस" maxlength="60">

    <label>मालिक का नाम / Owner Name</label>
    <input id="owner" placeholder="e.g. Ramesh Sharma" maxlength="30">

    <div class="row">
      <div>
        <label>मोबाइल / WhatsApp</label>
        <input id="phone" placeholder="9876543210" maxlength="13" inputmode="numeric">
      </div>
      <div>
        <label>UPI ID (optional)</label>
        <input id="upi" placeholder="shop@upi" maxlength="40">
      </div>
    </div>

    <label>पता / Address</label>
    <input id="address" placeholder="e.g. Station Road, Begusarai" maxlength="80">

    <button class="btn" onclick="generate()">कार्ड बनाएं ✨</button>
  </div>

  <div class="result" id="result">
    <div class="biz-card" id="bizCard">
      <div class="biz-cat" id="rCat"></div>
      <div class="biz-name" id="rName"></div>
      <div class="biz-tag" id="rTag"></div>
      <div class="biz-info">
        <div id="rOwnerLine"><span class="ico">👤</span><span id="rOwner"></span></div>
        <div id="rAddrLine"><span class="ico">📍</span><span id="rAddr"></span></div>
        <div id="rPhoneLine"><span class="ico">📞</span><span id="rPhone"></span></div>
      </div>
      <div class="biz-upi" id="rUpiBox">💳 UPI: <span id="rUpi"></span></div>
    </div>
    <div class="actions">
      <a class="action-btn wa" id="waBtn" target="_blank">💬 WhatsApp पर भेजें</a>
      <a class="action-btn map" id="mapBtn" target="_blank">🗺️ Google Maps पर देखें</a>
      <button class="action-btn print" onclick="window.print()">🖨️ प्रिंट / Poster</button>
    </div>
    <button class="again" onclick="resetForm()">⟳ नया कार्ड बनाएं</button>
  </div>
</div>

<div class="toast" id="toast"></div>

<script>
function toast(msg) {
  const t = document.getElementById('toast');
  t.textContent = msg; t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 2200);
}

function generate() {
  const name = document.getElementById('name').value.trim();
  const category = document.getElementById('category').value;
  const tagline = document.getElementById('tagline').value.trim();
  const owner = document.getElementById('owner').value.trim();
  const phone = document.getElementById('phone').value.trim().replace(/\D/g,'');
  const upi = document.getElementById('upi').value.trim();
  const address = document.getElementById('address').value.trim();

  if (!name) { toast('कृपया दुकान का नाम डालें'); return; }
  if (!category) { toast('कृपया श्रेणी चुनें'); return; }
  if (phone.length < 10) { toast('10 अंकों का मोबाइल नंबर डालें'); return; }

  const catLabel = document.querySelector('#category option[value="' + category + '"]').textContent.trim();
  document.getElementById('rCat').textContent = catLabel;
  document.getElementById('rName').textContent = name;
  document.getElementById('rTag').textContent = tagline ? '"' + tagline + '"' : '';

  document.getElementById('rOwnerLine').style.display = owner ? 'flex' : 'none';
  document.getElementById('rOwner').textContent = owner;
  document.getElementById('rAddrLine').style.display = address ? 'flex' : 'none';
  document.getElementById('rAddr').textContent = address;
  document.getElementById('rPhone').textContent = '+91 ' + phone;

  const upiBox = document.getElementById('rUpiBox');
  if (upi) { upiBox.style.display = 'block'; document.getElementById('rUpi').textContent = upi; }
  else { upiBox.style.display = 'none'; }

  const waText = 'नमस्ते! मैं ' + name + (owner ? ' (' + owner + ')' : '') + ' से बात कर रहा हूँ।\n' +
    (tagline ? '"' + tagline + '"\n' : '') +
    '📍 ' + (address || 'Begusarai') + '\n📞 +91 ' + phone;
  document.getElementById('waBtn').href = 'https://wa.me/91' + phone + '?text=' + encodeURIComponent(waText);

  const q = encodeURIComponent(name + ' ' + (address || 'Begusarai') + ' Begusarai Bihar');
  document.getElementById('mapBtn').href = 'https://www.google.com/maps/search/?api=1&query=' + q;

  document.getElementById('formCard').style.display = 'none';
  document.getElementById('result').style.display = 'block';
  window.scrollTo({top:0, behavior:'smooth'});
}

function resetForm() {
  document.getElementById('result').style.display = 'none';
  document.getElementById('formCard').style.display = 'block';
  window.scrollTo({top:0, behavior:'smooth'});
}
</script>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML, categories=CATEGORIES)


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
