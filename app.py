from flask import Flask, jsonify, request
from flask_cors import CORS
from jobfeed.feed import load, search

app = Flask(__name__)
CORS(app)
JOBS = load()

@app.route("/jobs")
def jobs():
    city = request.args.get("city")
    q = request.args.get("q")
    fresher_only = request.args.get("fresher_only", "true").lower() != "false"
    return jsonify(search(JOBS, city=city, role_contains=q, fresher_only=fresher_only))

if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
