from flask import Flask
from flask import request

My_data = [{"name":"Austin", "message": "Hello :)", "likes": 2}]
# constutor and saving it as app like object init
app = Flask(__name__)
# decorator
# coming to the route "/" wiil poin them to this 
@app.route("/hello", methods=["GET"])
def Hello_world():
    print("hello")
    # this is for CORS (Cross orign Resource Sharing) The star means any origin
    return "<p>Hello World</p>" , 200,{"Access-Control-Allow_Origin": "*"}

@app.route("/messages", methods=["GET"])
def get_messages():
    return My_data,200,{"Access-Control-Allow_Origin": "*"}

@app.route("messages", methods=["POST"])
def create_message():
    print(request.form)
    # since i want to add likes i will need to see how to do a update method and send one more thing for up or down
    d = {"name":request.form['name'],
         "message": request.form['message'],
         "likes": request.form['likes']}
    My_data.append(d)
    return "Created",201,{"Access-Control-Allow_Origin": "*"}

# so we dont have to run flask --app app.py run
def main():
    app.run()