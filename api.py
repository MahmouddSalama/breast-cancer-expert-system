from flask import Flask, request, jsonify
from model import BreastCancerExpertSystem

app = Flask(__name__)


expert_system = BreastCancerExpertSystem()


@app.route('/get_prediction', methods=['POST'])
def get_prediction():
    data = request.get_json()
    print("data",data)
    answers = data.get('answers', {})
    prediction = expert_system.evaluate(answers)
    return jsonify({"prediction": prediction})

if __name__ == "__main__":
    app.run(debug=True)
