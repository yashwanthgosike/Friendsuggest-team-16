from flask import Flask
from flask_cors import CORS
from app.routes import api

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})
app.register_blueprint(api, url_prefix="/api")

@app.get("/")
def root():
    return {"name": "FriendSuggest API", "health": "/api/health"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
