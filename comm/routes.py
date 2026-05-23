from comm import app,db,login_manager,mail
from flask import render_template,redirect,url_for,flash,request,redirect,session
from comm.models import User,Product,Purchase
from comm.forms import Register,Login,AddProduct
from flask_mail import Message
import random,os
from werkzeug.utils import secure_filename
from flask_login import login_user,logout_user,login_required,current_user

@app.route('/')
@app.route('/home')
def home_page():
  return render_template('home.html')

@app.route('/email',methods=['GET','POST'])

def email_page():
  if request.method == 'POST':
    entered_otp = request.form.get('otp')
    if int(entered_otp) == session.get('otp'):
      asd=User(username=session.get('username'),email=session.get('email'),password=session.get('password'),phone_no=session.get('phone_no'))
      db.session.add(asd)
      db.session.commit()
      login_user(asd)
      flash(f"success ! your account have been created succesgully here",category="success")
      return redirect(url_for("home_page"))
    else:
      flash(f"you have entered the wrong otp try again ",category="danger")

  return render_template('verify.html')
  
  
  
  
@app.route('/login',methods=['GET','POST'])
def login_page():
  form=Login()
  if form.validate_on_submit():
    asd=User.query.filter_by(username=form.username.data).first()
    if asd:
      if asd.check_password_correction(incoming=form.password.data):
        login_user(asd)
        flash(f"success ! you are loged in as : {asd.username}",category="success")
        return redirect(url_for("home_page"))
      else:
        flash(f"the username exists but you have entered the wrong password ",category="danger")
    
    
  if form.errors!={}:
    for i in form.errors.values():
      flash(f"{i[0]}",category='danger')
      
  return render_template('login.html',form=form)


@app.route('/signup',methods=['GET','POST'])
def signup_page():
  form=Register()
  
  if form.validate_on_submit():
   
    otp=random.randint(100000,999999)
    session['otp']=otp
    session['username']=form.username.data
    session['password']=form.password.data
    session['email']=form.email.data
    session['phone_no']=form.phone_no.data
    msg = Message(
      'Email Verification',
      sender='ranjankumarkr0066@gmail.com',
      recipients=[form.email.data]
    )
    msg.body = f'Your OTP is {otp}'
    mail.send(msg)
    return redirect(url_for("email_page"))
  
  if form.errors!={}:
    for i in form.errors.values():
      flash(f"{i[0]}",category='danger')
    
  return render_template('signup.html',form=form)

@app.route("/profile",methods=['GET','POST'])
def profile_page():
  if request.method=="POST":
    a=request.form.get('password')
    if a:
      ab=request.form.get("password_old")
      asd=User.query.filter_by(username=current_user.username).first()
      if asd.check_password_correction(incoming=ab):
        asd.password=a
        db.session.commit()
        flash(f"your password have been changed",category="success")
        return redirect(url_for("home_page"))
      else:
        flash(f"you have entered the wrong password to change the password enter the correct password first",category="danger")
    
    b=request.files.get("profile_image")
    if b:
      filename = secure_filename(b.filename)
      path = os.path.join(app.root_path,'static/profile_photos',filename)
      b.save(path)
      current_user.profile_photo=f"profile_photos/{filename}"
      db.session.commit()
      flash(f"ypur image have been uploaded succesfully",category="success")
      return redirect(url_for("home_page"))
  
  
  return render_template("profile.html")

@app.route('/logout')
def logout_page():
  logout_user()
  flash("You have been logged out",category='success')
  return redirect(url_for("login_page"))

@app.route('/add_product',methods=['POST','GET'])
@login_required
def add_product_page():
  form =AddProduct()
  if form.validate_on_submit():
    qwe=form.photo.data
    filename=secure_filename(qwe.filename)
    path=os.path.join(app.root_path,'static/product_photos',filename)
    qwe.save(path)
    asd=Product(name=form.name.data,price=form.price.data,description=form.description.data,photo=f"product_photos/{filename}")
    db.session.add(asd)
    db.session.commit()
    flash(f"your product have been added succesfully",category="success")
    return redirect(url_for("home_page"))
  
  return render_template('add_product.html',form=form)

@app.route("/products",methods=['POST','GET'])
def products_page():
  
  qwe=request.args.get("search")
  if qwe:
    products=Product.query.filter(Product.name.ilike(f"%{qwe}%")).all()
  else:
    products=Product.query.all()
    
  return render_template('products.html',pro=products)

@app.route("/buy/<int:pro_id>",methods=['GET','POST'])
@login_required
def buy_page(pro_id):
  product=Product.query.get_or_404(pro_id)
  if request.method=="POST":
    buy_now=request.form.get("confirm_order")
    payment=request.form.get("payment_method")
    quantity=request.form.get("quantity")
    if buy_now:
      qwe=Purchase(user_id=current_user.id,product_id=pro_id,quantity=quantity,payment_status=payment)
      db.session.add(qwe)
      db.session.commit()
      
      zas=int(product.price)* int(quantity)
    msg = Message(
      'Order Confirmation',
      sender='ranjankumarkr0066@gmail.com',
      recipients=[current_user.email]
    )
    msg.body = f"""

    Hello {current_user.username},

    Thank you for shopping with us 🛍️

    Your order has been successfully placed.

    ━━━━━━━━━━━━━━━━━━
    PRODUCT DETAILS
    ━━━━━━━━━━━━━━━━━━

    Product Name : {product.name}

    Price : ₹{zas}

    Quantity: {quantity}
    
    Description :{product.description}

    Payment Method: {payment}
    ━━━━━━━━━━━━━━━━━━

    We are preparing your order for delivery 🚚

    Thank you for choosing our store.
    We hope to see you again soon!

    """
    mail.send(msg)
    flash(f"Your order has been placed successfully here",category="success")
    return redirect(url_for("products_page"))
    
  return render_template("buy.html",product=product)