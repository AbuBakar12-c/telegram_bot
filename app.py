from flask import Flask, request, jsonify
import random

app = Flask(__name__)

# Dummy ML model prediction for pricing
def pricing_model(data):
    # Simulate a pricing model (for demonstration purposes)
    price = random.randint(250, 500)  # Random pricing between $250 and $500
    confidence = round(random.uniform(0.7, 1.0), 3)  # Random confidence, 3 decimals
    rules = ["BMW Lost Key (2014-2018) +$25", "Montreal Urban surcharge +$22"]
    breakdown = {
        "base_price": 303,
        "surcharge": 47
    }
    return price, confidence, breakdown, rules


@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json(silent=True) or {}
    # Call the pricing model
    price, confidence, breakdown, rules = pricing_model(data)

    # Respond with prediction
    return jsonify({
        "price": price,
        "confidence": confidence,
        "breakdown": breakdown,
        "rules": rules
    }), 200


# ✅ Feedback endpoint (only added, nothing else changed)
@app.route('/feedback', methods=['POST'])
def feedback():
    """
    Allows editing or approving a predicted price.
    """
    data = request.get_json(silent=True) or {}

    if "price" not in data:
        return jsonify({"error": "Missing 'price' field"}), 400

    updated_price = data["price"]
    rationale = data.get("rationale", "No rationale provided")

    # You can later save this to your database
    response = {
        "message": "Feedback received successfully",
        "approved_price": updated_price,
        "rationale": rationale
    }

    return jsonify(response), 200


if __name__ == '__main__':
    # Port 80 often requires root permissions — better use 5000 unless you run as root
    app.run(host="0.0.0.0", port=50, debug=True)
