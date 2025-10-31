from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models import Base, User, Challenge, UserProgress, Product, Order
from werkzeug.security import generate_password_hash, check_password_hash
import os

DATABASE_URL = "sqlite:///./security_lab.db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def verify_flag(challenge_id: int, flag: str) -> bool:
    db = next(get_db())
    challenge = db.query(Challenge).filter(Challenge.id == challenge_id).first()
    return challenge and challenge.flag == flag

def update_user_progress(user_id: int, challenge_id: int):
    db = next(get_db())
    progress = UserProgress(
        user_id=user_id,
        challenge_id=challenge_id
    )
    db.add(progress)
    
    # Update user points
    challenge = db.query(Challenge).filter(Challenge.id == challenge_id).first()
    user = db.query(User).filter(User.id == user_id).first()
    user.points += challenge.points
    
    db.commit()

def get_filtered_challenges(difficulty: str = 'all', category: str = 'all'):
    db = next(get_db())
    query = db.query(Challenge)
    
    if difficulty != 'all':
        query = query.filter(Challenge.difficulty == difficulty)
    if category != 'all':
        query = query.filter(Challenge.category == category)
        
    return query.all()

def get_user_scores():
    db = next(get_db())
    return db.query(User).order_by(User.points.desc()).all()

def get_products_by_category(category=None):
    db = next(get_db())
    query = db.query(Product)
    
    if category:
        query = query.filter(Product.category == category)
    
    products = query.all()
    return [
        {
            'id': p.id,
            'name': p.name,
            'price': p.price,
            'description': p.description,
            'category': p.category,
            'stock': p.stock
        } for p in products
    ]

def get_user_profile(user_id):
    db = next(get_db())
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        return None
        
    return {
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'points': user.points,
        'completed_challenges': len(user.completed_challenges)
    }

def process_payment(data):
    db = next(get_db())
    try:
        # Create new order
        order = Order(
            user_id=data['user_id'],
            total=data['total'],
            status='pending',
            payment_info=data['payment_info'],
            shipping_address=data['shipping_address']
        )
        db.add(order)
        
        # Update product stock
        for item in data['items']:
            product = db.query(Product).filter(Product.id == item['id']).first()
            if product.stock < item['quantity']:
                raise ValueError(f"Insufficient stock for product {product.name}")
            product.stock -= item['quantity']
        
        db.commit()
        return {'success': True, 'order_id': order.id}
        
    except Exception as e:
        db.rollback()
        return {'success': False, 'error': str(e)}