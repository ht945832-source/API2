import threading
import time
import random
import hashlib
import os
from flask import Flask, jsonify, request, render_template_string
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Dữ liệu hệ thống Platinum V20
store = {
    "phien": "0",
    "cau": "",
    "dudoan": "WAIT",
    "rate": "0%",
    "hex_hash": "0x0000000000000000",
    "status": "READY"
}

# Giao diện Admin chuyên nghiệp
ADMIN_HTML = """
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ADMIN HOANGDZ - HEX ENGINE</title>
    <style>
        body { background: #000; color: #00ffcc; font-family: 'Segoe UI', sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
        .card { background: #0a0a0a; padding: 30px; border-radius: 15px; border: 2px solid #00ffcc; width: 350px; box-shadow: 0 0 20px #00ffcc; text-align: center; }
        h2 { margin-bottom: 20px; text-transform: uppercase; letter-spacing: 2px; }
        input { width: 100%; padding: 12px; margin: 10px 0; background: #111; border: 1px solid #00ffcc; color: #fff; border-radius: 5px; box-sizing: border-box; }
        button { width: 100%; padding: 15px; background: #00ffcc; color: #000; border: none; font-weight: bold; cursor: pointer; border-radius: 5px; transition: 0.3s; text-transform: uppercase; }
        button:hover { background: #fff; box-shadow: 0 0 15px #fff; }
        .footer { font-size: 10px; color: #444; margin-top: 15px; }
    </style>
</head>
<body>
    <div class="card">
        <h2>HEX CONTROL VIP</h2>
        <form action="/set-data" method="post">
            <input type="number" name="phien" placeholder="Mã Phiên (VD: 1234)" required>
            <input type="text" name="cau" placeholder="Chuỗi Cầu (VD: ttx)" required>
            <button type="submit">GIẢI MÃ HEX NGAY</button>
        </form>
        <div class="footer">ALGORITHM BY HOANGDZ - NO DELAY SYSTEM</div>
    </div>
</body>
</html>
"""

def hex_decoder(p, c):
    global store
    # 1. Thuật toán SHA-256 giải mã mã Hex của phiên và cầu
    raw_str = f"hoangdz_{p}_{c}_{time.time()}"
    hex_full = hashlib.sha256(raw_str.encode()).hexdigest().upper()
    
    # 2. Logic dự đoán dựa trên Hex (Ký tự cuối là chữ -> Tài, Số -> Xỉu)
    result = "TÀI" if hex_full[-1].isalpha() else "XỈU"
    
    # 3. Tính toán tỉ lệ thắng ngẫu nhiên từ 57% đến 88%
    win_rate = f"{random.randint(57, 88)}.{random.randint(10, 99)}%"
    
    # 4. Cập nhật dữ liệu ngay lập tức (Xóa bỏ sleep 25s)
    store.update({
        "phien": str(p),
        "cau": str(c).upper(),
        "dudoan": result,
        "rate": win_rate,
        "hex_hash": f"0x{hex_full[:16]}",
        "status": "COMPLETED"
    })
    
    # Chờ 40 giây (chu kỳ phiên) rồi mới cho phép dự đoán phiên tiếp theo
    time.sleep(40)
    store["phien"] = str(int(p) + 1)
    store["dudoan"] = "WAIT"
    store["rate"] = "0%"

@app.route('/')
def index(): 
    return render_template_string(ADMIN_HTML)

@app.route('/api/get-data')
def get_data(): 
    return jsonify(store)

@app.route('/set-data', methods=['POST'])
def set_data():
    p = request.form.get('phien')
    c = request.form.get('cau')
    if p and c:
        # Chạy giải mã trong luồng riêng để trả kết quả cho Admin ngay lập tức
        threading.Thread(target=hex_decoder, args=(p, c), daemon=True).start()
        return "<h1>ĐÃ GIẢI MÃ THÀNH CÔNG!</h1><script>setTimeout(()=>history.back(), 800)</script>"
    return "ERROR", 400

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)
