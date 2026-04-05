from sqlalchemy import Column, Integer, String, Boolean, Numeric, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from db import Base

class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)
    portal_id = Column(String(100), unique=True, index=True, nullable=False)
    url = Column(Text, nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    price_usd = Column(Numeric(10, 2))
    location_string = Column(String(255))
    neighborhood = Column(String(100))
    size_m2 = Column(Integer)
    image_url = Column(Text)

    
    # Heuristics filters
    needs_renovation = Column(Boolean, default=False)
    is_direct_owner = Column(Boolean, default=False)
    
    date_published = Column(DateTime)
    days_on_market = Column(Integer)
    
    # Contact info
    contact_name = Column(String(150))
    contact_phone = Column(String(50))
    
    # "Nuevo", "Contactado", "En Negociación", "Descartado"
    status = Column(String(50), default="Nuevo")
    
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())

class RenovationEstimate(Base):
    __tablename__ = "renovation_estimates"
    
    id = Column(Integer, primary_key=True, index=True)
    property_id = Column(Integer, ForeignKey("properties.id"))
    estimated_cost_usd = Column(Numeric(10, 2))
    estimated_resale_value_usd = Column(Numeric(10, 2))
    gross_profit_usd = Column(Numeric(10, 2))
    created_at = Column(DateTime, server_default=func.now())
