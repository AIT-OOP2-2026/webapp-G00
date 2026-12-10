from .user import user_bp
from .equipment import equipment_bp
from .order import order_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  equipment_bp,
  order_bp
]
