import os
from datetime import datetime, timezone
from flask import Flask,render_template,url_for,flash, redirect
from flask_sqlalchemy import SQLAlchemy
from forms import RegistrationForm, LoginForm

app = Flask(__name__)

app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev_fallback_key')

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'

db=SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(20), unique = True, nullable = False)
    email = db.Column(db.String(150), unique = True, nullable = False)
    profile_picture = db.Column(db.String(100), nullable = False, default = 'default.jpg')
    password = db.Column(db.String(60), nullable = False)
    posts = db.relationship('Post', backref = 'author', lazy = True)

    def __repr__(self):
        return f"User('{self.username}', '{self.email}', '{self.password}')"
    
class Post(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    title = db.Column(db.String(100), nullable = False)
    date_posted = db.Column(db.DateTime, nullable = False, default = lambda: datetime.now(timezone.utc))
    content = db.Column(db.Text, nullable = False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable = False)
    def __repr__(self):
        return f"Post('{self.title}', '{self.date_posted}')"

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
        "content":"Arsh is a very bad bro, he does not me unlimited access to treats :(",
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

@app.route('/register', methods=['GET','POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        flash(f'Account created for {form.username.data}!', 'success')
        return redirect(url_for('home'))
    return render_template('register.html', title ='Register', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        if(form.email.data == 'admin@arsh.com' and form.password.data == 'password'):
            flash('You have been successfully loggin in!', 'success')
            return redirect(url_for('home'))
        else:
            flash('Login Unsuccessful. Please check username and password','danger')
    return render_template('login.html', title = 'Login', form=form)

if(__name__ == '__main__'):
    app.run(debug=True)