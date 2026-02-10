from flask import Blueprint, jsonify
from backend.utils.data_loader import data_loader

bp = Blueprint('events', __name__)

@bp.route('/api/events', methods=['GET'])
def get_events():
    try:
        df = data_loader.load_events()
        if df.empty:
            return jsonify([])
            
        # Convert to dict
        result = df.copy()
        result['event_date'] = result['event_date'].dt.strftime('%Y-%m-%d')
        return jsonify(result.to_dict(orient='records'))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/api/change-points', methods=['GET'])
def get_change_points():
    try:
        # Get detected change point(s)
        # Using list format to support multiple points in future
        result = [data_loader.get_change_points()]
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
