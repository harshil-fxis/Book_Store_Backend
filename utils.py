from datetime import datetime, timedelta
from jose import jwt, JWTError
from fastapi import HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer
from db import get_db
from model.user_model import User
from model.purchase_model import Purchase
from sqlalchemy.orm import Session
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
SECRETE_KEY = 'your_secrete_key_12345'
ALGORITHM = 'HS256'
REFRESH_TOKEN_EXPIRE_DAY = 7

def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=15))
    to_encode.update({'exp': expire})
    return jwt.encode(to_encode, SECRETE_KEY, algorithm=ALGORITHM)

def create_refresh_token(data: dict, expires_data: timedelta = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_data or timedelta(days=REFRESH_TOKEN_EXPIRE_DAY))
    to_encode.update({'exp': expire})
    return jwt.encode(to_encode, SECRETE_KEY, algorithm=ALGORITHM)


def verify_access_token(token: str, credentials_exception):
    try:
        playload = jwt.decode(token, SECRETE_KEY, algorithms=[ALGORITHM])
        email: str = playload.get("sub")
        if email is None:
            raise credentials_exception
        return email
    except JWTError:
        raise credentials_exception
    

    
    
#User  
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail= 'could not valid credential',
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRETE_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        role: str = payload.get("role")
    except JWTError:
        raise credentials_exception
    
    # user_id = verify_access_token(token, credentials_exception)
    
    # user = db.query(User).filter(User.user_id == int(user_id)).first()
    # if not user:
    #     raise credentials_exception

    if user_id is None or role != "user":
        raise credentials_exception

    user = db.query(User).filter(User.user_id == int(user_id)).first()
    if user is None:
        raise credentials_exception
    return user


#Admin
def get_current_admin(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(token, SECRETE_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        role: str = payload.get("role")

        if user_id is None or role != "admin":
            raise credentials_exception

        admin = db.query(User).filter(User.user_id == int(user_id), User.role == "admin").first()
        if admin is None:
            raise credentials_exception

        return admin

    except JWTError:  # Correct exception for python-jose
        raise credentials_exception
    except jwt.ExpiredSignatureError:  # Optional: more descriptive
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
        
        
      
      
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

def generate_invoice_pdf(purchase):
    filename = f"invoice_{purchase.purchase_id}.pdf"
    c = canvas.Canvas(filename, pagesize=A4)
    
    # Title
    c.setFont("Helvetica-Bold", 18)
    c.drawString(200, 740, "Purchase Invoice")
    c.line(100, 715, 500, 715)

    # User Info (optional)
    c.setFont("Helvetica", 12)
    c.drawString(50, 800, f"BILL NO: {purchase.purchase_id}")
    date_text = f"DATE: {purchase.purchased_at.strftime('%Y-%m-%d')}"
    c.drawRightString(550, 800, date_text)

    # Customer Info
    c.setFont("Helvetica-Bold", 13)
    y = 700
    c.drawString(100, y, "Customer Name:")
    customer_name = purchase.user.name if purchase.user and hasattr(purchase.user, "name") else "Unknown User"
    c.setFont("Helvetica", 13)
    c.drawRightString(495, y, customer_name)
    c.line(100, y-10, 500, y-10)
    y -= 30


    # Payment ID
    c.setFont("Helvetica-Bold", 13)
    c.drawString(100, y, "Payment ID:")
    c.setFont("Helvetica", 13)
    c.drawRightString(495, y, str(purchase.payment_id))
    c.line(100, y-10, 500, y-10)
    y -= 30

    # Payment Type
    c.setFont("Helvetica-Bold", 13)
    c.drawString(100, y, "Payment Type:")
    purchase_type = purchase.payment.payment_method if purchase.payment and hasattr(purchase.payment, "payment_method") else "Unknown"
    c.setFont("Helvetica", 13)
    c.drawRightString(495, y, purchase_type)
    c.line(100, y-10, 500, y-10)
    y -= 50
    
    
    

    # Table Header
    c.setFont("Helvetica-Bold", 15)
    y = 550
    c.drawString(100, y, "Book Name")
    c.drawString(290, y, "Qty")
    c.drawString(360, y, "Price")
    c.drawString(443, y, "Total")

    c.line(100, y-10, 500, y-10)
    y -= 30

    # Table Rows (purchase items)
    c.setFont("Helvetica", 11)
    for item in purchase.items:
        total_item_price = item.quantity * item.price
        c.drawString(100, y, item.book.title)
        c.drawString(300, y, str(item.quantity))
        c.drawString(370, y, f"{item.price}")
        c.drawString(450, y, f"{total_item_price}")
        y -= 20

        # Add a new page if it goes below
        if y < 100:
            c.showPage()
            y = 800

    # Total Summary
    c.line(100, y-0, 500, y-0)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(350, y-30, "Total Price   :")
    c.drawString(450, y-30, f"${purchase.total_price}")

    c.showPage()
    c.save()
    return filename

      
      
      
conf = ConnectionConfig(
    MAIL_USERNAME="harshivaja62@gmail.com",
    MAIL_PASSWORD="harshil47",
    MAIL_FROM="harshivaja46@gmail.com",
    MAIL_PORT=587,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_TLS=True,
    MAIL_SSL=False
) 
      
async def send_invoice_email(to_email, pdf_path):
     message = MessageSchema(
         subject="Your Payment Invoice",
         recipients=[to_email],
         body="hank you for your purchase. Your invoice is attached.",
         attachments=[pdf_path],
         subtype="plain"
     )     
     fm = FastMail(conf)
     await fm.send_message(message)
      
      
      
        

        
        
# def get_admin_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
#     credentials_exception = HTTPException(
#         status_code=status.HTTP_401_UNAUTHORIZED,
#         detail="Not authorized to perform this action",
#         headers={"WWW-Authenticate": "Bearer"},
#     )

#     try:
#         payload = jwt.decode(token, SECRETE_KEY, algorithms=[ALGORITHM])
#         user_id: str = payload.get("sub")
#         role: str = payload.get("role")
#     except JWTError:
#         raise credentials_exception

#     if user_id is None or role != "admin":
#         raise credentials_exception

#     admin = db.query(User).filter(User.user_id == int(user_id), User.role == "admin").first()
#     if admin is None:
#         raise credentials_exception

#     return admin