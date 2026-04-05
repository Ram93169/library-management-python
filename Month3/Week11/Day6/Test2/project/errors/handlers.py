from flask import jsonify

def register_error_handler(app):

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({
            "error": "Not Found"
        }), 404
