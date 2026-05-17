from flask import Flask,request,render_template
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from src.pipeline.testing_pipeline import PredictionPipeline


application=Flask(__name__)

app=application

# Create route for home

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict",methods=['GET','POST'])
def predict_data():
    if request.method=='GET':
        return render_template("home.html")
    else:
        try:
            prediction_obj=PredictionPipeline(
                Age=int(request.form.get("age")),
                Gender=request.form.get("gender"),
                Tenure=int(request.form.get("tenure")),
                CreditScore=int(request.form.get("CreditScore")),
                IsActiveMember=int(request.form.get("IsActiveMember")),
                Geography=request.form.get("Geography"),
                NumOfProducts=request.form.get("NumOfProducts"),
            )
        except (TypeError,ValueError) as e:
            return render_template("home.html", results="Invalid input values. Please check your entries.")

        prediction = prediction_obj.predict()

        if prediction[0] == 1:
            result = "Customer is likely to churn"
        else:
            result = "Customer is not likely to churn"
        return render_template("home.html", results=result)
    
if __name__=="__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
    