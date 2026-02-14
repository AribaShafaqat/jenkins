from flask import Flask
import os

app = Flask(__name__)

@app.after_request
def add_header(r):
    r.headers['Cache-Control'] = 'no-store'
    return r

@app.route('/')
def index():
    msg = os.environ.get("APP_MESSAGE", "Hello from Flask + Jenkins CI/CD! v22")
    return f"<h1>{msg}</h1>"
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False, use_reloader=False)
