# Handle Http EXception better
from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException

app = Flask(__name__)

@app.errorhandler(HTTPException)
def handle_http_exception(e):
    return jsonify({
        "status": "error",
        "error": e.name,
        "message": e.description
    }), e.code

if __name__=="__main__":
    app.run(debug=True)
