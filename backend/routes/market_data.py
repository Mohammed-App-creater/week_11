from flask import Blueprint, jsonify, request
from backend.utils.data_loader import data_loader
import numpy as np

bp = Blueprint('market_data', __name__)

@bp.route('/api/prices', methods=['GET'])
def get_prices():
    try:
        df = data_loader.load_prices()
        if df.empty:
            return jsonify([])
        
        start_date = request.args.get('start_date')
        end_date = request.args.get('end_date')
        
        # Filter if params provided
        mask = np.ones(len(df), dtype=bool)
        if start_date:
            mask &= (df['Date'] >= start_date)
        if end_date:
            mask &= (df['Date'] <= end_date)
            
        filtered_df = df[mask]
        
        # Optimize for JSON response size - only send necessary fields
        # Rename for frontend consistency (camelCase or simple keys)
        result = filtered_df.rename(columns={'Date': 'date', 'Price': 'price'})
        
        # Convert date to string format for JSON
        result['date'] = result['date'].dt.strftime('%Y-%m-%d')
        
        return jsonify(result.to_dict(orient='records'))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/api/summary', methods=['GET'])
def get_summary():
    try:
        df = data_loader.load_prices()
        if df.empty:
            return jsonify({})
            
        change_point = data_loader.get_change_points()
        
        avg_price = df['Price'].mean()
        # Calculate volatility (annualized standard deviation of returns)
        returns = df['Price'].pct_change().dropna()
        volatility = returns.std() * np.sqrt(252) 
        
        latest_price = df['Price'].iloc[-1]
        
        return jsonify({
            "avg_price": round(avg_price, 2),
            "volatility": round(volatility, 4),
            "regime_count": 2, 
            "latest_price": latest_price,
            "data_start": df['Date'].min().strftime('%Y-%m-%d'),
            "data_end": df['Date'].max().strftime('%Y-%m-%d')
        })
    except Exception as e:
        print(f"Summary error: {e}")
        return jsonify({"error": "Failed to calculate summary"}), 500
