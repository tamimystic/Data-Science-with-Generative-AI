from flask import Flask,render_template,request,redirect,url_for,jsonify

app=Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/demo",methods=["GET"])
def demo():
    return "hello demo"

#@app.route("/result/<int:score>")
#def result(score):
#    if score>=50:
#        return f"This person passed and score is {score}"
#    if score<50:
#        return f"This person failed and score is {score}"
    
@app.route("/calculate",methods=["POST","GET"])
def calculate():
    if request.method=="GET":
        return render_template("form.html")
    else:
        maths=float(request.form["maths"])
        science=float(request.form["science"])
        history=float(request.form["history"])

        avg=(maths+science+history)/3

        if avg>=50:
            result="PASS"
        else:
            result="FAIL"
        
        return render_template("result.html",average=round(avg,2),result=result)
    
# For Postman Testing    
@app.route("/api/calculate", methods=["POST"])
def api_calculate():
    data = request.get_json()

    maths = float(data["maths"])
    science = float(data["science"])
    history = float(data["history"])

    average = (maths + science + history) / 3

    if average >= 50:
        status = "PASS"
    else:
        status = "FAIL"

    return jsonify({
        "average": round(average, 2),
        "result": status
    })


if __name__=="__main__":
    app.run(host="localhost",port=5000,debug=True)