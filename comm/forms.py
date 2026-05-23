from comm import app
from flask_wtf import FlaskForm
from wtforms import StringField,IntegerField,PasswordField,SubmitField,FileField
from wtforms.validators import EqualTo,length,Email,DataRequired,ValidationError
from comm.models import User

class Register(FlaskForm):
  username=StringField(label="username : ",validators=[length(min=3,max=60),DataRequired()])
  email=StringField(label="email : ",validators=[length(min=4,max=60),Email(),DataRequired()])
  password=PasswordField(label="password : ",validators=[DataRequired(),length(min=6)])
  password1=PasswordField(label='confirm password : ',validators=[EqualTo('password',message="your first entered password do not match the confitm passsword"),DataRequired()])
  phone_no=IntegerField(label="phone number ; ",validators=[DataRequired()])
  submit=SubmitField(label="signup here")
  
  def validate_username(self,incoming):
    a=User.query.filter_by(username=incoming.data).first()
    if a:
      raise ValidationError("The username Already exixts please enter another username")
    
  def validate_email(self,incoming):
    a=User.query.filter_by(email=incoming.data).first()
    if a:
      raise ValidationError("The email already exists please enter another email here")
    
class Login(FlaskForm):
  username=StringField(label="username  : ",validators=[length(min=3,max=20),DataRequired()])
  password=PasswordField(label="password  : ",validators=[DataRequired(),length(min=6)])
  submit=SubmitField(label="login here")
  
  def validate_username(self,incoming):
    a=User.query.filter_by(username=incoming.data).first()
    if a is None:
      raise ValidationError("the username that you have entered do not exist")
    
 
class AddProduct(FlaskForm):
  name=StringField(label="name  : ",validators=[length(max=100),DataRequired()])
  price=IntegerField(label="price : ",validators=[DataRequired()])
  description=StringField(label="description : ",validators=[length(max=250),DataRequired()])
  photo=FileField(label="photo  : ",validators=[DataRequired()])
  submit=SubmitField(label="submit data")