from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # allows React to talk to Flask

@app.route('/api/hello')
def hello():
    return jsonify({"message": "Virtual World API running!"})

if __name__ == '__main__':
    app.run(debug=True)  # runs on http://localhost:5000