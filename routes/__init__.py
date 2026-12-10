from .user import user_bp
from .product import product_bp
from .order import order_bp
from .loan import loan_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  product_bp,
  order_bp,
  loan_bp
]
