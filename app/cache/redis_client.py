import redis
import json
from typing import Optional, Any
import os
from datetime import timedelta

class RedisClient:
    """Cliente Redis para cache del sistema"""
    
    def __init__(self):
        self.redis_host = os.getenv("REDIS_HOST", "localhost")
        self.redis_port = int(os.getenv("REDIS_PORT", 6379))
        self.redis_db = int(os.getenv("REDIS_DB", 0))
        self.redis_password = os.getenv("REDIS_PASSWORD", None)
        
        self.client = redis.Redis(
            host=self.redis_host,
            port=self.redis_port,
            db=self.redis_db,
            password=self.redis_password,
            decode_responses=True
        )
    
    async def get(self, key: str) -> Optional[Any]:
        """Obtener valor del cache"""
        try:
            value = self.client.get(key)
            if value:
                return json.loads(value)
            return None
        except Exception as e:
            print(f"Error getting from cache: {e}")
            return None
    
    async def set(self, key: str, value: Any, expire: int = 3600) -> bool:
        """Guardar valor en el cache"""
        try:
            serialized_value = json.dumps(value, default=str)
            return self.client.setex(key, expire, serialized_value)
        except Exception as e:
            print(f"Error setting cache: {e}")
            return False
    
    async def delete(self, key: str) -> bool:
        """Eliminar valor del cache"""
        try:
            return bool(self.client.delete(key))
        except Exception as e:
            print(f"Error deleting from cache: {e}")
            return False
    
    async def delete_pattern(self, pattern: str) -> int:
        """Eliminar todas las claves que coincidan con el patrón"""
        try:
            keys = self.client.keys(pattern)
            if keys:
                return self.client.delete(*keys)
            return 0
        except Exception as e:
            print(f"Error deleting pattern from cache: {e}")
            return 0
    
    async def exists(self, key: str) -> bool:
        """Verificar si una clave existe en el cache"""
        try:
            return bool(self.client.exists(key))
        except Exception as e:
            print(f"Error checking cache existence: {e}")
            return False
    
    def ping(self) -> bool:
        """Verificar conexión con Redis"""
        try:
            return self.client.ping()
        except Exception as e:
            print(f"Redis connection error: {e}")
            return False

# Instancia global del cliente Redis
redis_client = RedisClient()
