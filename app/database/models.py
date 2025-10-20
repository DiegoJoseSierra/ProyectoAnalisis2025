from sqlalchemy import Column, Integer, String, Boolean, DateTime, Date, Text, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from .db import Base

class VentaCarro(Base):
    """
    Modelo para la entidad Venta de Carros
    
    Campos requeridos:
    - id: Identificador único (autoincremental)
    - marca_auto: Marca del auto (texto obligatorio)
    - numero_serie: Número de serie (número obligatorio)
    - año_modelo: Año/modelo del auto (fecha obligatorio)
    - disponible: Si el auto está disponible (booleano)
    - fecha_creacion: Fecha de creación automática
    - deleted_at: Fecha de eliminación (Soft Delete)
    """
    __tablename__ = "venta_carros"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    marca_auto = Column(String(100), nullable=False, index=True)
    numero_serie = Column(Integer, nullable=False, unique=True, index=True)
    año_modelo = Column(Date, nullable=False)
    disponible = Column(Boolean, default=True, nullable=False)
    fecha_creacion = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    deleted_at = Column(DateTime(timezone=True), nullable=True, default=None)
    
    # Relación con auditoría
    cambios = relationship("AuditoriaCarro", back_populates="carro")

class AuditoriaCarro(Base):
    """
    Modelo para auditoría de cambios en Venta de Carros
    
    Registra todos los cambios realizados en los carros
    """
    __tablename__ = "auditoria_carros"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    carro_id = Column(Integer, ForeignKey("venta_carros.id"), nullable=False)
    accion = Column(String(20), nullable=False)  # CREATE, UPDATE, DELETE, RESTORE
    campo_modificado = Column(String(50), nullable=True)
    valor_anterior = Column(Text, nullable=True)
    valor_nuevo = Column(Text, nullable=True)
    fecha_cambio = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    usuario = Column(String(100), nullable=True, default="sistema")
    
    # Relación con carro
    carro = relationship("VentaCarro", back_populates="cambios")
