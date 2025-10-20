from typing import Optional, Any, List
from .redis_client import redis_client
from ..database.models import VentaCarro
import json

class CacheService:
    """Servicio de cache para Venta de Carros"""
    
    # Tiempo de expiración del cache (en segundos)
    CACHE_EXPIRE = 3600  # 1 hora
    SHORT_CACHE_EXPIRE = 300  # 5 minutos
    
    @staticmethod
    def _get_carro_key(carro_id: int) -> str:
        """Generar clave de cache para un carro específico"""
        return f"carro:{carro_id}"
    
    @staticmethod
    def _get_carros_list_key(filters: dict) -> str:
        """Generar clave de cache para lista de carros con filtros"""
        filter_str = "_".join([f"{k}:{v}" for k, v in sorted(filters.items()) if v is not None])
        return f"carros_list:{filter_str}"
    
    @staticmethod
    def _get_carros_disponibles_key() -> str:
        """Generar clave de cache para carros disponibles"""
        return "carros_disponibles"
    
    @staticmethod
    async def get_carro(carro_id: int) -> Optional[dict]:
        """Obtener carro del cache"""
        key = CacheService._get_carro_key(carro_id)
        return await redis_client.get(key)
    
    @staticmethod
    async def set_carro(carro_id: int, carro_data: dict) -> bool:
        """Guardar carro en el cache"""
        key = CacheService._get_carro_key(carro_id)
        return await redis_client.set(key, carro_data, CacheService.CACHE_EXPIRE)
    
    @staticmethod
    async def delete_carro(carro_id: int) -> bool:
        """Eliminar carro del cache"""
        key = CacheService._get_carro_key(carro_id)
        return await redis_client.delete(key)
    
    @staticmethod
    async def get_carros_list(filters: dict) -> Optional[dict]:
        """Obtener lista de carros del cache"""
        key = CacheService._get_carros_list_key(filters)
        return await redis_client.get(key)
    
    @staticmethod
    async def set_carros_list(filters: dict, carros_data: dict) -> bool:
        """Guardar lista de carros en el cache"""
        key = CacheService._get_carros_list_key(filters)
        return await redis_client.set(key, carros_data, CacheService.SHORT_CACHE_EXPIRE)
    
    @staticmethod
    async def get_carros_disponibles() -> Optional[List[dict]]:
        """Obtener carros disponibles del cache"""
        key = CacheService._get_carros_disponibles_key()
        return await redis_client.get(key)
    
    @staticmethod
    async def set_carros_disponibles(carros_data: List[dict]) -> bool:
        """Guardar carros disponibles en el cache"""
        key = CacheService._get_carros_disponibles_key()
        return await redis_client.set(key, carros_data, CacheService.SHORT_CACHE_EXPIRE)
    
    @staticmethod
    async def invalidate_carros_cache() -> bool:
        """Invalidar todo el cache relacionado con carros"""
        try:
            # Eliminar todas las claves relacionadas con carros
            patterns = [
                "carro:*",
                "carros_list:*",
                "carros_disponibles"
            ]
            
            total_deleted = 0
            for pattern in patterns:
                deleted = await redis_client.delete_pattern(pattern)
                total_deleted += deleted
            
            return total_deleted > 0
        except Exception as e:
            print(f"Error invalidating cache: {e}")
            return False
    
    @staticmethod
    async def invalidate_carro_cache(carro_id: int) -> bool:
        """Invalidar cache específico de un carro"""
        try:
            # Eliminar cache del carro específico
            carro_key = CacheService._get_carro_key(carro_id)
            
            # Eliminar de cache de carros disponibles si existe
            disponibles_key = CacheService._get_carros_disponibles_key()
            
            # Eliminar de listas de carros (patrón más amplio)
            list_pattern = "carros_list:*"
            
            deleted = await redis_client.delete(carro_key)
            await redis_client.delete(disponibles_key)
            await redis_client.delete_pattern(list_pattern)
            
            return deleted
        except Exception as e:
            print(f"Error invalidating carro cache: {e}")
            return False
    
    @staticmethod
    def serialize_carro(carro: VentaCarro) -> dict:
        """Serializar un carro para el cache"""
        return {
            "id": carro.id,
            "marca_auto": carro.marca_auto,
            "numero_serie": carro.numero_serie,
            "año_modelo": carro.año_modelo.isoformat() if carro.año_modelo else None,
            "disponible": carro.disponible,
            "fecha_creacion": carro.fecha_creacion.isoformat() if carro.fecha_creacion else None,
            "deleted_at": carro.deleted_at.isoformat() if carro.deleted_at else None
        }
    
    @staticmethod
    def serialize_carros_list(carros: List[VentaCarro], total: int, page: int, size: int) -> dict:
        """Serializar lista de carros para el cache"""
        return {
            "items": [CacheService.serialize_carro(carro) for carro in carros],
            "total": total,
            "page": page,
            "size": len(carros),
            "pages": (total + size - 1) // size if size > 0 else 1,
            "has_next": page * size < total,
            "has_prev": page > 1
        }
