from backend.database import Base, engine
from backend.models import Product


Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")