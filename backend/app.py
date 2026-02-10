from flask import Flask
from flask_cors import CORS
from backend.routes import market_data, events

def create_app():
    app = Flask(__name__)
    CORS(app) # Enable Cross-Origin Resource Sharing for React frontend

    # Register Blueprints
    app.register_blueprint(market_data.bp)
    app.register_blueprint(events.bp)

    @app.route('/api/status')
    def status():
        return {"status": "ok", "service": "Brent Oil Analytics API"}

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
