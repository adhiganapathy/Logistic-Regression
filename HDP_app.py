from flask import Flask,render_template,request
import pickle
import json
app= Flask(__name__)


@app.route("/home",methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/Predictheartdisease",methods=["POST"])
def predict():
        PatientName=request.form.get("PatientName")
        age=int(request.form.get("age"))
        sex=int(request.form.get("sex"))
        chest_pain_type=int(request.form.get("chest_pain_type"))
        resting_blood_pressure=int(request.form.get("resting_blood_pressure"))
        serum_cholestoral=int(request.form.get("serum_cholestoral"))
        Fasting_Blood_Sugar=int(request.form.get("Fasting_Blood_Sugar"))
        Resting_ECG=int(request.form.get("Resting_ECG"))
        max_heart_rate=int(request.form.get("max_heart_rate"))
        exercise_induced_angina=int(request.form.get("exercise_induced_angina"))
        oldpeak=float(request.form.get("oldpeak"))
        slope=int(request.form.get("slope"))
        ca=int(request.form.get("ca"))
        thal=int(request.form.get("thal"))
        user_input=(age,sex,chest_pain_type,resting_blood_pressure,serum_cholestoral,Fasting_Blood_Sugar,Resting_ECG,max_heart_rate,exercise_induced_angina,oldpeak,slope,ca,thal)
        picklefilepath=r"C:\Users\Adhi Ganapathy\Documents\Python_ws\Logistic Regression 27072025\Logistic_regression.pkl"
        with open(picklefilepath,'rb') as File:
             load_model = pickle.load(File)
        result =load_model.predict([user_input])[0]
        color=""
        if(result==1):
             result=" has a heart disease, needs to be taken care"
             color="red"
        else:
            result="doesn't have a heart disease, he will live forever"
            color="green"
       
        return render_template("predict.html",result=result,PatientName=PatientName,color=color) 
if __name__=="__main__":    
    app.run(port="8090")

        