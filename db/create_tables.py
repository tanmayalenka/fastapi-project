from app.database import Base, engine

# Register all models
from app.models import Product, User


def create_tables():

    print("Creating database tables...")

    print("Registered tables:", Base.metadata.tables.keys())

    Base.metadata.create_all(bind=engine)

    print("Database tables created successfully!")


if __name__ == "__main__":
    create_tables()
