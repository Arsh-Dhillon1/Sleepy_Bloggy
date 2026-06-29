from flask import Flask,render_template,url_for
from forms import RegistrationForm, LoginForm

app = Flask(__name__)


python_post_var = [
    {
        "author":"Arsh Dhillon",
        "title":"Bonzo, the dog",
        "content":"Bonzo is a very naughty dog",
        "posted":"23 June 2026"
    }
    ,
    {
        "author":"Bonzo",
        "title":"Arsh, the human",
        "content":"Arsh is a very naughty bro",
        "posted":"23 June 2026"
    }
]

@app.route("/")
@app.route("/home")
def home():
    return render_template('home.html', home_post_var = python_post_var,title="Bonzo")


@app.route("/about")
def about():
    return render_template('about.html')

@app.route('/register')
def register():
    form = RegistrationForm()
    return render_template('register.html', title ='Register', form=form)

@app.route(/login)
def login():
    form = LoginForm()
    return render_template('login.html', title = 'Login', form=form)

if(__name__ == '__main__'):
    app.run(debug=True)