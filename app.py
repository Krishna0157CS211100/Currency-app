import os
import logging
from flask import Flask, render_template, request, jsonify
from currency import Convert_currency, CURRENCIES

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)



app = Flask(__name__)

@app.route("/")
def index():
    try:
        currencies = sorted(CURRENCIES)  # sorts alphabetically for the dropdown
        return render_template("index.html", currencies=currencies)
    except Exception as e:
        logger.error(f"Error loading index:{e}")
        return "Something went wrong", 500

@app.route("/convert", methods=["POST"])
def convert():
    try:
        data = request.json

        if not data:
            return jsonify({"error":"No data received"}), 400
        base = request.json.get("base")
        amount = float(request.json.get("amount"))

        if not base or base not in CURRENCIES:
            return jsonify({"error":"Amount is required"}), 400

        if amount is None:
            return jsonify({"error":"Amount is required"}), 400
        amount = float(amount)
        if amount <= 0:
            return jsonify({"error":"Amount must be greater than zero"}), 400
        
        if amount > 1_000_000:
            return jsonify({"error": "Amount too large"}), 400
        
        result = Convert_currency(base, amount)

        if not result:
            return jsonify({"error":"Conversion failed, please try again"}), 500
        
        logger.info(f"Converted {amount} {base} successfully")
        return jsonify(result)

    except ValueError:
        return jsonify({"error":"Invalid amount entered"}), 400
    except Exception as e:
        logger.error(f"Unexpected error:{e}")
        return jsonify({"error":"Something went wrong"}), 500

if __name__ == "__main__":
    debug_mode = os.getenv("Flask_DEBUG", "false").lower() == "true"
    app.run(host="127.0.0.1", port=5000,debug=debug_mode)

    
   