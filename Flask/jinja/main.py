from flask import Flask, render_template
import random
import datetime as dt
import requests

app = Flask(__name__)


@app.route('/')
def home():
    random_num= random.randint(1, 10)
    year = dt.datetime.now().year
    
    return render_template("index.html", num=random_num, date=year)

@app.route("/guess/<name>")
def guess(name):
    gender_url = f"https://api.genderize.io?name={name}"
    gender_response = requests.get(gender_url)

    age_url = f"https://api.agify.io?name={name}"
    age_response = requests.get(age_url)

    if gender_response.status_code == 200:
        gender_data = gender_response.json()
        gender = gender_data["gender"]
        print(f"Response: {gender_data}")
    else:
        print(f"Error: {gender_response.status_code}")

    if age_response.status_code == 200:
        age_data = age_response.json()
        age = age_data["age"]
        print(f"Response: {age_data}")
    else:
        print(f"Error: {age_response.status_code}")

    return render_template("guess.html", name=name, gender=gender, years=age)

@app.route("/blog/<num>")
def get_blog(num):
    print(num)
    
    blog_url = "https://api.npoint.io/c790b4d5cab58020d391"
    response = requests.get(blog_url)
    data = response.json()
    
    return render_template("blog.html", posts=data)


if __name__ == "__main__":
    app.run(debug=True)

