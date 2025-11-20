from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load model
model = joblib.load("marketing_response_model.pkl")

@app.route("/", methods=["GET", "POST"])
def home():
    prediction_text = None

    if request.method == "POST":
        gender = request.form["gender"]
        marital_status = request.form["marital_status"]
        occupation = request.form["occupation"]
        age = int(request.form["age"])
        income_inr = float(request.form["income_inr"])
        spending_score = int(request.form["spending_score"])
        campaign_contacts = int(request.form["campaign_contacts"])
        product_category = request.form["product_category"]
        preferred_channel = request.form["preferred_channel"]

        # Create input DataFrame
        input_df = pd.DataFrame({
            "Gender": [gender],
            "Marital_Status": [marital_status],
            "Occupation": [occupation],
            "Age": [age],
            "Income_INR": [income_inr],
            "Spending_Score": [spending_score],
            "Campaign_Contacts": [campaign_contacts],
            "Product_Category": [product_category],
            "Preferred_Channel": [preferred_channel],
        })

        result = model.predict(input_df)[0]
        probability = model.predict_proba(input_df)[0][1]

        if result == 1:
            prediction_text = f"✔️ Customer is likely to respond positively! (Confidence: {probability:.2f})"
        else:
            prediction_text = f"❌ Customer is unlikely to respond. (Confidence: {1-probability:.2f})"

    return render_template("index.html", prediction=prediction_text)

# if __name__ == "__main__":
#     app.run(host="0.0.0.0", port=5000, debug=True)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)


