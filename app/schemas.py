from pydantic import BaseModel, Field, validator
from datetime import date, datetime
from typing import Optional

class VentaCarroBase(BaseModel):
    """Esquema base para Venta de Carros"""
    marca_auto: str = Field(..., min_length=2, max_length=100, description="Marca del auto")
    numero_serie: int = Field(..., gt=0, description="Número de serie del auto")
    año_modelo: date = Field(..., description="Año/modelo del auto")
    disponible: bool = Field(default=True, description="Si el auto está disponible")

    @validator('marca_auto')
    def validar_marca_auto(cls, v):
        """Validar que la marca no esté vacía y tenga formato válido"""
        if not v or not v.strip():
            raise ValueError('La marca del auto es obligatoria')
        return v.strip().title()

    @validator('año_modelo')
    def validar_año_modelo(cls, v):
        """Validar que el año esté en un rango válido"""
        año_actual = datetime.now().year
        if v.year < 1900 or v.year > año_actual + 1:
            raise ValueError(f'El año debe estar entre 1900 y {año_actual + 1}')
        return v

    @validator('numero_serie')
    def validar_numero_serie(cls, v):
        """Validar que el número de serie sea positivo"""
        if v <= 0:
            raise ValueError('El número de serie debe ser mayor a 0')
        return v

class VentaCarroCreate(VentaCarroBase):
    """Esquema para crear un nuevo carro"""
    pass

class VentaCarroUpdate(BaseModel):
    """Esquema para actualizar un carro existente"""
    marca_auto: Optional[str] = Field(None, min_length=2, max_length=100)
    numero_serie: Optional[int] = Field(None, gt=0)
    año_modelo: Optional[date] = None
    disponible: Optional[bool] = None

    @validator('marca_auto')
    def validar_marca_auto(cls, v):
        if v is not None and (not v or not v.strip()):
            raise ValueError('La marca del auto no puede estar vacía')
        return v.strip().title() if v else v

    @validator('año_modelo')
    def validar_año_modelo(cls, v):
        if v is not None:
            año_actual = datetime.now().year
            if v.year < 1900 or v.year > año_actual + 1:
                raise ValueError(f'El año debe estar entre 1900 y {año_actual + 1}')
        return v

    @validator('numero_serie')
    def validar_numero_serie(cls, v):
        if v is not None and v <= 0:
            raise ValueError('El número de serie debe ser mayor a 0')
        return v

class VentaCarroResponse(VentaCarroBase):
    """Esquema para la respuesta de un carro"""
    id: int
    fecha_creacion: datetime

    class Config:
        from_attributes = True

class VentaCarroList(BaseModel):
    """Esquema para la lista de carros con paginación mejorada"""
    items: list[VentaCarroResponse]
    total: int
    page: int
    size: int
    pages: int
    has_next: bool
    has_prev: bool

class VentaCarroFilters(BaseModel):
    """Esquema para filtros de búsqueda"""
    marca: Optional[str] = None
    disponible: Optional[bool] = None
    año_min: Optional[int] = None
    año_max: Optional[int] = None
    numero_serie: Optional[int] = None
