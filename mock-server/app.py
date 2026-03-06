import json
import os
from flask import Flask, request, jsonify

app = Flask(__name__)

# Load data into memory on startup
DATA_FILE = os.path.join(os.path.dirname(__file__), 'data', 'customers.json')

def load_data():
    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

CUSTOMERS = load_data()

@app.route('/api/customers', methods=['GET'])
def get_customers():

    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', 10, type=int)

    start_index = (page - 1) * limit
    end_index = start_index + limit

    paginated_data = CUSTOMERS[start_index:end_index]

    response = {
        "data": paginated_data,
        "total": len(CUSTOMERS),
        "page": page,
        "limit": limit
    }

    return jsonify(response)

@app.route('/api/customers/<customer_id>', methods=['GET'])
def get_customer(customer_id):
    customer = next((c for c in CUSTOMERS if c["customer_id"] == customer_id), None)

    if customer:
        return jsonify(customer)
    else:
        return jsonify({"error": "Customer not found"}), 404

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
