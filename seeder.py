from db import SessionLocal, Base, engine
from models import Property
from datetime import datetime

# Initialize database
Base.metadata.create_all(bind=engine)

def seed_db():
    db = SessionLocal()
    
    properties = [
        {
            "portal_id": "ML_12345",
            "url": "https://inmuebles.mercadolibre.com.ar/departamento-1",
            "title": "PH 2 Ambientes a Refaccionar - Dueño Directo - Urgente",
            "price_usd": 45000,
            "neighborhood": "Almagro",
            "size_m2": 45,
            "status": "Nuevo",
            "image_url": "https://images.unsplash.com/photo-1515263487990-61b07816b324?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
            "contact_phone": "5491123456789",
            "needs_renovation": True,
            "is_direct_owner": True,
            "date_published": datetime.now()
        },
        {
            "portal_id": "ZP_98765",
            "url": "https://www.zonaprop.com.ar/departamento-2",
            "title": "Depto 1 Ambiente Ideal Inversión u Obra - Sin Inmobiliaria",
            "price_usd": 38000,
            "neighborhood": "Balvanera",
            "size_m2": 32,
            "status": "Contactado",
            "image_url": "https://images.unsplash.com/photo-1502672260266-1c1ff2d6c411?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
            "contact_phone": "5491198765432",
            "needs_renovation": True,
            "is_direct_owner": True,
            "date_published": datetime.now()
        },
        {
            "portal_id": "FB_55555",
            "url": "https://www.facebook.com/marketplace/item/123",
            "title": "Dueño Vende 3 Ambientes Estado Original a modernizar",
            "price_usd": 59000,
            "neighborhood": "Caballito",
            "size_m2": 60,
            "status": "Nuevo",
            "image_url": "https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
            "contact_phone": "5491133334444",
            "needs_renovation": True,
            "is_direct_owner": True,
            "date_published": datetime.now()
        }
    ]

    for p_data in properties:
        # Check if exists
        existing = db.query(Property).filter(Property.portal_id == p_data["portal_id"]).first()
        if not existing:
            prop = Property(**p_data)
            db.add(prop)
    
    db.commit()
    db.close()
    print("Database seeded with sample Dueño Directo properties!")

if __name__ == "__main__":
    seed_db()
