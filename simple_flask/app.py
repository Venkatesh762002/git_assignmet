from flask import Flask,jsonify
import os
import json
DATA_FILE="data.json"

app = Flask(__name__)

@app.route('/api')
def api():
    try:
        if not os.path.exists(DATA_FILE):
            return jsonify({"error":"file not found"})

        with open(DATA_FILE,"r") as f:
            data=json.load(f)
        return jsonify(data)

    except Exception as e:
            return jsonify({"error":str(e)}),500    


if __name__ == '__main__':
    app.run(debug=True)
