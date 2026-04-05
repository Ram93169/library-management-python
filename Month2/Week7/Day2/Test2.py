# Request (Input from client)
# Query parameter example:
from flask import request

@app.route("/greet")
def greet():
    name = request.args.get("name", "Guest")
    return f"Hello {name}"
