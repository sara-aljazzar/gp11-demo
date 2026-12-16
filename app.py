
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello! My Docker Demo App is Running Successfully."

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
   app.run(host="0.0.0.0", port=8080)  # nosec B104
