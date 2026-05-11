from flask import Flask

app=Flask(__name__)


@app.route("/")
def home(): 
 return "Hello Flask!"

@app.route("/about")
def about():
 return "This is about page"

@app.route("/contact")
def contact():
 return "This is contact page"


@app.route("/student /<name>")
def student(name):
 return f"Hello{name},Welcome to flask"


@app.route('/square/<int:number>') 
def square(number): 
    result = number * number 
    return f'Square is {result}' 


if_name_=="_main_"
app.run(debug=True)

    