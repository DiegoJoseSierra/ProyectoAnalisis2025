from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from .models import VentaCarro, AuditoriaCarro
from ..schemas import VentaCarroCreate, VentaCarroUpdate
from typing import List, Optional, Dict, Any
from datetime import date, datetime
import json

class VentaCarroCRUD:
    """Clase para operaciones CRUD de Venta de Carros"""

    @staticmethod
    def _crear_registro_auditoria(
        db: Session, 
        carro_id: int, 
        accion: str, 
        campo_modificado: str = None,
        valor_anterior: str = None,
        valor_nuevo: str = None,
        usuario: str = "sistema"
    ):
        """Crear registro de auditoría"""
        auditoria = AuditoriaCarro(
            carro_id=carro_id,
            accion=accion,
            campo_modificado=campo_modificado,
            valor_anterior=valor_anterior,
            valor_nuevo=valor_nuevo,
            usuario=usuario
        )
        db.add(auditoria)
        db.commit()

    @staticmethod
    def _filtrar_no_eliminados(query):
        """Filtrar registros no eliminados (Soft Delete)"""
        return query.filter(VentaCarro.deleted_at.is_(None))

    @staticmethod
    def create_carro(db: Session, carro: VentaCarroCreate) -> VentaCarro:
        """
        Crear un nuevo carro en la base de datos
        
        Reglas de negocio aplicadas:
        - Validación de campos obligatorios (ya validado en schemas)
        - Verificación de número de serie único
        - Estado por defecto (disponible = True)
        """
        # Verificar que el número de serie no esté duplicado (incluyendo eliminados)
        existing_carro = db.query(VentaCarro).filter(VentaCarro.numero_serie == carro.numero_serie).first()
        if existing_carro:
            raise ValueError(f"Ya existe un carro con el número de serie {carro.numero_serie}")
        
        db_carro = VentaCarro(
            marca_auto=carro.marca_auto,
            numero_serie=carro.numero_serie,
            año_modelo=carro.año_modelo,
            disponible=carro.disponible
        )
        db.add(db_carro)
        db.commit()
        db.refresh(db_carro)
        
        # Crear registro de auditoría
        VentaCarroCRUD._crear_registro_auditoria(
            db=db,
            carro_id=db_carro.id,
            accion="CREATE",
            valor_nuevo=f"Carro creado: {carro.marca_auto} - Serie: {carro.numero_serie}"
        )
        
        return db_carro

    @staticmethod
    def get_carro(db: Session, carro_id: int) -> Optional[VentaCarro]:
        """Obtener un carro por su ID (excluyendo eliminados)"""
        query = db.query(VentaCarro).filter(VentaCarro.id == carro_id)
        return VentaCarroCRUD._filtrar_no_eliminados(query).first()

    @staticmethod
    def get_carro_by_numero_serie(db: Session, numero_serie: int) -> Optional[VentaCarro]:
        """Obtener un carro por su número de serie (excluyendo eliminados)"""
        query = db.query(VentaCarro).filter(VentaCarro.numero_serie == numero_serie)
        return VentaCarroCRUD._filtrar_no_eliminados(query).first()

    @staticmethod
    def get_carros(
        db: Session, 
        skip: int = 0, 
        limit: int = 100,
        disponible: Optional[bool] = None,
        marca: Optional[str] = None,
        año_min: Optional[int] = None,
        año_max: Optional[int] = None
    ) -> List[VentaCarro]:
        """
        Obtener lista de carros con filtros opcionales
        
        Parámetros:
        - skip: Número de registros a omitir (para paginación)
        - limit: Número máximo de registros a retornar
        - disponible: Filtrar por disponibilidad
        - marca: Filtrar por marca (búsqueda parcial)
        - año_min: Año mínimo
        - año_max: Año máximo
        """
        query = db.query(VentaCarro)
        
        # Aplicar filtros
        if disponible is not None:
            query = query.filter(VentaCarro.disponible == disponible)
        
        if marca:
            query = query.filter(VentaCarro.marca_auto.ilike(f"%{marca}%"))
        
        if año_min:
            query = query.filter(VentaCarro.año_modelo >= date(año_min, 1, 1))
        
        if año_max:
            query = query.filter(VentaCarro.año_modelo <= date(año_max, 12, 31))
        
        # Aplicar Soft Delete
        query = VentaCarroCRUD._filtrar_no_eliminados(query)
        
        return query.offset(skip).limit(limit).all()

    @staticmethod
    def count_carros(
        db: Session,
        disponible: Optional[bool] = None,
        marca: Optional[str] = None,
        año_min: Optional[int] = None,
        año_max: Optional[int] = None
    ) -> int:
        """Contar el total de carros que coinciden con los filtros"""
        query = db.query(VentaCarro)
        
        # Aplicar los mismos filtros que en get_carros
        if disponible is not None:
            query = query.filter(VentaCarro.disponible == disponible)
        
        if marca:
            query = query.filter(VentaCarro.marca_auto.ilike(f"%{marca}%"))
        
        if año_min:
            query = query.filter(VentaCarro.año_modelo >= date(año_min, 1, 1))
        
        if año_max:
            query = query.filter(VentaCarro.año_modelo <= date(año_max, 12, 31))
        
        # Aplicar Soft Delete
        query = VentaCarroCRUD._filtrar_no_eliminados(query)
        
        return query.count()

    @staticmethod
    def update_carro(db: Session, carro_id: int, carro_update: VentaCarroUpdate) -> Optional[VentaCarro]:
        """
        Actualizar un carro existente
        
        Reglas de negocio aplicadas:
        - Validación de número de serie único si se está actualizando
        - Solo actualizar campos proporcionados
        """
        db_carro = db.query(VentaCarro).filter(VentaCarro.id == carro_id).first()
        if not db_carro:
            return None
        
        # Verificar número de serie único si se está actualizando
        if carro_update.numero_serie is not None:
            existing_carro = db.query(VentaCarro).filter(
                and_(
                    VentaCarro.numero_serie == carro_update.numero_serie,
                    VentaCarro.id != carro_id
                )
            ).first()
            if existing_carro:
                raise ValueError(f"Ya existe un carro con el número de serie {carro_update.numero_serie}")
        
        # Actualizar solo los campos proporcionados y registrar cambios
        update_data = carro_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            valor_anterior = getattr(db_carro, field)
            if valor_anterior != value:
                # Crear registro de auditoría para cada cambio
                VentaCarroCRUD._crear_registro_auditoria(
                    db=db,
                    carro_id=carro_id,
                    accion="UPDATE",
                    campo_modificado=field,
                    valor_anterior=str(valor_anterior),
                    valor_nuevo=str(value)
                )
                setattr(db_carro, field, value)
        
        db.commit()
        db.refresh(db_carro)
        return db_carro

    @staticmethod
    def delete_carro(db: Session, carro_id: int) -> bool:
        """
        Eliminar un carro de la base de datos (Soft Delete)
        
        Reglas de negocio aplicadas:
        - Verificar que el carro existe antes de eliminar
        - Soft Delete: marcar como eliminado en lugar de borrar físicamente
        """
        db_carro = db.query(VentaCarro).filter(VentaCarro.id == carro_id).first()
        if not db_carro or db_carro.deleted_at is not None:
            return False
        
        # Soft Delete: marcar fecha de eliminación
        db_carro.deleted_at = datetime.now()
        
        # Crear registro de auditoría
        VentaCarroCRUD._crear_registro_auditoria(
            db=db,
            carro_id=carro_id,
            accion="DELETE",
            valor_anterior=f"Carro activo: {db_carro.marca_auto} - Serie: {db_carro.numero_serie}",
            valor_nuevo="Carro eliminado (Soft Delete)"
        )
        
        db.commit()
        return True

    @staticmethod
    def get_carros_disponibles(db: Session) -> List[VentaCarro]:
        """Obtener todos los carros disponibles"""
        return db.query(VentaCarro).filter(VentaCarro.disponible == True).all()

    @staticmethod
    def marcar_carro_no_disponible(db: Session, carro_id: int) -> Optional[VentaCarro]:
        """Marcar un carro como no disponible"""
        db_carro = db.query(VentaCarro).filter(VentaCarro.id == carro_id).first()
        if not db_carro or db_carro.deleted_at is not None:
            return None
        
        valor_anterior = db_carro.disponible
        db_carro.disponible = False
        
        # Crear registro de auditoría
        VentaCarroCRUD._crear_registro_auditoria(
            db=db,
            carro_id=carro_id,
            accion="UPDATE",
            campo_modificado="disponible",
            valor_anterior=str(valor_anterior),
            valor_nuevo="False"
        )
        
        db.commit()
        db.refresh(db_carro)
        return db_carro

    # Métodos adicionales para Soft Delete y Auditoría
    
    @staticmethod
    def restore_carro(db: Session, carro_id: int) -> Optional[VentaCarro]:
        """Restaurar un carro eliminado (Soft Delete)"""
        db_carro = db.query(VentaCarro).filter(VentaCarro.id == carro_id).first()
        if not db_carro or db_carro.deleted_at is None:
            return None
        
        db_carro.deleted_at = None
        
        # Crear registro de auditoría
        VentaCarroCRUD._crear_registro_auditoria(
            db=db,
            carro_id=carro_id,
            accion="RESTORE",
            valor_anterior="Carro eliminado",
            valor_nuevo=f"Carro restaurado: {db_carro.marca_auto} - Serie: {db_carro.numero_serie}"
        )
        
        db.commit()
        db.refresh(db_carro)
        return db_carro

    @staticmethod
    def get_carros_eliminados(db: Session, skip: int = 0, limit: int = 100) -> List[VentaCarro]:
        """Obtener carros eliminados (Soft Delete)"""
        return db.query(VentaCarro).filter(
            VentaCarro.deleted_at.isnot(None)
        ).offset(skip).limit(limit).all()

    @staticmethod
    def get_historial_cambios(db: Session, carro_id: int) -> List[AuditoriaCarro]:
        """Obtener historial de cambios de un carro"""
        return db.query(AuditoriaCarro).filter(
            AuditoriaCarro.carro_id == carro_id
        ).order_by(AuditoriaCarro.fecha_cambio.desc()).all()

    @staticmethod
    def get_todos_cambios(db: Session, skip: int = 0, limit: int = 100) -> List[AuditoriaCarro]:
        """Obtener todos los cambios del sistema"""
        return db.query(AuditoriaCarro).order_by(
            AuditoriaCarro.fecha_cambio.desc()
        ).offset(skip).limit(limit).all()
