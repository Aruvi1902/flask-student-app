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

@app.route('/round/<int:number>')
def round(number):
 result = number ** 3
 return f'round is {result}'

@app.route('/greet/<name>/<int:age>')
def greet(name, age):
 return f'Hi {name}! You are {age} years old.'

if __name__=="__main__":
 app.run(debug=True)

    