from flask import Flask, request, jsonify
from flask_cors import CORS
import qrcode
from PIL import Image
import io, base64

app = Flask(__name__, static_folder='../client', static_url_path='')
CORS(app)
from flask import send_from_directory

@app.route('/')
def serve_frontend():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/api/qr', methods=['POST'])
def generate_qr():
    data = request.get_json() or {}
    text = data.get('text', '')
    if not text:
        return jsonify({'error': 'text is required'}), 400

    box_size = int(data.get('box_size', 10))
    border = int(data.get('border', 4))
    fill_color = data.get('fill_color', '#000000')
    back_color = data.get('back_color', '#ffffff')
    size = data.get('size')

    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=box_size,
        border=border,
    )
    qr.add_data(text)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color).convert('RGB')

    if size:
        try:
            s = int(size)
            img = img.resize((s, s), Image.NEAREST)
        except Exception:
            pass

    buffered = io.BytesIO()
    img.save(buffered, format='PNG')
    b64 = base64.b64encode(buffered.getvalue()).decode()
    return jsonify({'data_url': f'data:image/png;base64,{b64}'})


import os

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)