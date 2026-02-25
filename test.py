from flask import*

# Create/instatiate flask app
app=Flask (__name__)

# Routing
@app.route("/api/home")
def home():
    return jsonify({"message":"Welcome to HOME API"})

@app.route("/api/products")
def products():
    return jsonify({"message":"Welcome to PRODUCTS API"})

@app.route("/api/calc",methods=["POST"])
def calc():
    number1=request.form["number1"]
    number2=request.form["number2"]
    sum=int(number1)+int(number2)
    return jsonify({"answer":sum})

if __name__=='__main__':
    app.run(debug=True) 