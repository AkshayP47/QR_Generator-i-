# QR-Gen

Simple QR code generator with a Flask backend and a minimal static frontend.

Quick start

1. Install Python dependencies and run the backend:

```bash
cd qr-gen/backend
python -m venv venv
venv\Scripts\activate   # on Windows
pip install -r requirements.txt
python app.py
```

2. Open the frontend: open `qr-gen/client/index.html` in your browser.

API

- POST `/api/qr` -> JSON {text, size, box_size, fill_color, back_color} returns `{ data_url: "data:image/png;base64,..." }`
