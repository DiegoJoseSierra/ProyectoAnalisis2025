from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from ...database.db import get_db
from ...database.crud import VentaCarroCRUD
from ...schemas import (
    VentaCarroCreate, 
    VentaCarroUpdate, 
    VentaCarroResponse, 
    VentaCarroList
)

router = APIRouter()

@router.post("/", response_model=VentaCarroResponse, status_code=201)
def crear_carro(carro: VentaCarroCreate, db: Session = Depends(get_db)):
    """
    Crear un nuevo carro en el sistema
    
    - **marca_auto**: Marca del auto (obligatorio)
    - **numero_serie**: Número de serie único (obligatorio)
    - **año_modelo**: Año/modelo del auto (obligatorio)
    - **disponible**: Si el auto está disponible (por defecto True)
    
    Reglas de negocio aplicadas:
    - Campos obligatorios validados
    - Número de serie único
    - Estado por defecto (disponible = True)
    - Fecha de creación automática
    """
    try:
        return VentaCarroCRUD.create_carro(db=db, carro=carro)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error interno del servidor")

@router.get("/", response_model=VentaCarroList)
def obtener_carros(
    skip: int = Query(0, ge=0, description="Número de registros a omitir"),
    limit: int = Query(100, ge=1, le=1000, description="Número máximo de registros"),
    disponible: Optional[bool] = Query(None, description="Filtrar por disponibilidad"),
    marca: Optional[str] = Query(None, description="Filtrar por marca"),
    año_min: Optional[int] = Query(None, ge=1900, description="Año mínimo"),
    año_max: Optional[int] = Query(None, ge=1900, description="Año máximo"),
    db: Session = Depends(get_db)
):
    """
    Obtener todos los carros con filtros opcionales
    
    Parámetros de consulta:
    - **skip**: Número de registros a omitir (para paginación)
    - **limit**: Número máximo de registros a retornar (máximo 1000)
    - **disponible**: Filtrar por disponibilidad (true/false)
    - **marca**: Filtrar por marca (búsqueda parcial)
    - **año_min**: Año mínimo de los carros
    - **año_max**: Año máximo de los carros
    """
    try:
        carros = VentaCarroCRUD.get_carros(
            db=db,
            skip=skip,
            limit=limit,
            disponible=disponible,
            marca=marca,
            año_min=año_min,
            año_max=año_max
        )
        
        total = VentaCarroCRUD.count_carros(
            db=db,
            disponible=disponible,
            marca=marca,
            año_min=año_min,
            año_max=año_max
        )
        
        return VentaCarroList(
            items=carros,
            total=total,
            page=skip // limit + 1 if limit > 0 else 1,
            size=len(carros)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error interno del servidor")

@router.get("/{carro_id}", response_model=VentaCarroResponse)
def obtener_carro_por_id(carro_id: int, db: Session = Depends(get_db)):
    """
    Obtener un carro específico por su ID
    
    - **carro_id**: ID único del carro
    """
    carro = VentaCarroCRUD.get_carro(db=db, carro_id=carro_id)
    if not carro:
        raise HTTPException(status_code=404, detail="Carro no encontrado")
    return carro

@router.put("/{carro_id}", response_model=VentaCarroResponse)
def actualizar_carro(
    carro_id: int, 
    carro_update: VentaCarroUpdate, 
    db: Session = Depends(get_db)
):
    """
    Actualizar un carro existente
    
    - **carro_id**: ID único del carro a actualizar
    - **carro_update**: Datos a actualizar (solo campos proporcionados)
    
    Reglas de negocio aplicadas:
    - Validación de número de serie único
    - Solo actualizar campos proporcionados
    - Validación de rangos válidos
    """
    try:
        carro_actualizado = VentaCarroCRUD.update_carro(
            db=db, 
            carro_id=carro_id, 
            carro_update=carro_update
        )
        if not carro_actualizado:
            raise HTTPException(status_code=404, detail="Carro no encontrado")
        return carro_actualizado
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error interno del servidor")

@router.delete("/{carro_id}", status_code=204)
def eliminar_carro(carro_id: int, db: Session = Depends(get_db)):
    """
    Eliminar un carro del sistema
    
    - **carro_id**: ID único del carro a eliminar
    
    Reglas de negocio aplicadas:
    - Verificar que el carro existe antes de eliminar
    """
    eliminado = VentaCarroCRUD.delete_carro(db=db, carro_id=carro_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Carro no encontrado")

# Endpoints adicionales opcionales

@router.get("/disponibles/", response_model=List[VentaCarroResponse])
def obtener_carros_disponibles(db: Session = Depends(get_db)):
    """
    Obtener todos los carros disponibles
    
    Endpoint adicional para obtener únicamente los carros que están disponibles
    """
    try:
        return VentaCarroCRUD.get_carros_disponibles(db=db)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error interno del servidor")

@router.patch("/{carro_id}/marcar-no-disponible", response_model=VentaCarroResponse)
def marcar_carro_no_disponible(carro_id: int, db: Session = Depends(get_db)):
    """
    Marcar un carro como no disponible
    
    - **carro_id**: ID único del carro a marcar como no disponible
    
    Endpoint adicional para cambiar el estado de disponibilidad
    """
    try:
        carro = VentaCarroCRUD.marcar_carro_no_disponible(db=db, carro_id=carro_id)
        if not carro:
            raise HTTPException(status_code=404, detail="Carro no encontrado")
        return carro
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error interno del servidor")

@router.get("/numero-serie/{numero_serie}", response_model=VentaCarroResponse)
def obtener_carro_por_numero_serie(numero_serie: int, db: Session = Depends(get_db)):
    """
    Obtener un carro por su número de serie
    
    - **numero_serie**: Número de serie del carro
    
    Endpoint adicional para búsqueda por número de serie
    """
    carro = VentaCarroCRUD.get_carro_by_numero_serie(db=db, numero_serie=numero_serie)
    if not carro:
        raise HTTPException(status_code=404, detail="Carro no encontrado")
    return carro
