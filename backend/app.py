from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from urllib.parse import quote_plus

app = Flask(__name__)
CORS(app)

# ✅ Step 1: Encode your password safely
username = "Vikash"
password = quote_plus("Vikash1372004/@")  # safely encode special chars

# ✅ Step 2: MongoDB Atlas connection string
connection_string = f"mongodb+srv://{username}:{password}@cluster0.1deppjp.mongodb.net/?retryWrites=true&w=majority"

# ✅ Step 3: Connect to MongoDB Atlas
client = MongoClient(connection_string)
db = client["feedbackDB"]
feedback_collection = db["feedbacks"]

# ✅ Step 4: Flask routes
@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():
    data = request.json
    name = data.get("name")
    feedback = data.get("feedback")

    if not name or not feedback:
        return jsonify({"error": "Missing data"}), 400

    feedback_collection.insert_one({"name": name, "feedback": feedback})
    return jsonify({"message": "Feedback saved successfully!"}), 200


@app.route('/get-feedback', methods=['GET'])
def get_feedback():
    data = list(feedback_collection.find({}, {"_id": 0}))
    return jsonify(data)


if __name__ == '__main__':
    app.run(debug=True)
