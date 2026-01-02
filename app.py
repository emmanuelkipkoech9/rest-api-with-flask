from logging import DEBUG

from flask import Flask, jsonify
app = Flask(__name__)
@app.route('/', methods=['GET'])
def index():
   return jsonify( {"name": "johnte"})
app.run(debug=True)
