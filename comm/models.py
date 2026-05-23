from comm import db
from comm import bcrypt
from comm import login_manager
from flask_login import UserMixin
from datetime import datetime

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(db.Model,UserMixin):
  id=db.Column(db.Integer(),primary_key=True)
  username=db.Column(db.String(length=30),nullable=False,unique=True)
  email=db.Column(db.String(length=30),nullable=False,unique=True)
  password_hash=db.Column(db.String(length=200),nullable=False)
  phone_no=db.Column(db.String(length=20),nullable=False,unique=True)
  profile_photo = db.Column(db.String(length=100),default="product_photos/download.jpeg")
  purchases=db.relationship('Purchase',backref='customers',lazy=True)
  
  def __repr__(self):
    return f"user{self.username}"
  
  @property
  def password(self):
    return self.password
  
  @password.setter
  def password(self,incoming):
    self.password_hash=bcrypt.generate_password_hash(incoming).decode("utf-8")
    
  def check_password_correction(self,incoming):
    return bcrypt.check_password_hash(self.password_hash,incoming)
  
  
class Product(db.Model):
  id=db.Column(db.Integer(),primary_key=True)
  name=db.Column(db.String(length=30),nullable=False)
  price=db.Column(db.Integer(),nullable=False)
  description=db.Column(db.String(length=250),nullable=False,unique=True,default="no description")
  photo=db.Column(db.String(length=50),nullable=False,unique=True)
  purchases = db.relationship('Purchase',backref='product',lazy=True)
  
class Purchase(db.Model):
  id=db.Column(db.Integer(),primary_key=True)
  user_id=db.Column(db.Integer(),db.ForeignKey('user.id'))
  product_id=db.Column(db.Integer(),db.ForeignKey('product.id'))
  quantity=db.Column(db.Integer(),nullable=False,default=1)
  order_date=db.Column(db.DateTime(),nullable=False,default=datetime.utcnow)
  payment_status=db.Column(db.String(),nullable=False,default="COD")
    