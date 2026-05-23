from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask import render_template
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from flask_mail import Mail

app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///commerce.db'
app.config['SECRET_KEY']='c1234c17a96d2a9ebfae9369'

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'ranjankumarkr0066@gmail.com'
app.config['MAIL_PASSWORD'] = 'msab pcfj qtnv nxsc'

db=SQLAlchemy(app)
bcrypt=Bcrypt(app)
login_manager=LoginManager(app)
mail=Mail(app)

from comm import routes
