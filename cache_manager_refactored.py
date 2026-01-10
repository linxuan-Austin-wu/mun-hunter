import json
import os
import datetime
from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Any
from collections import OrderedDict
from functools import lru_cache
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class CacheStrategy(ABC):
    @abstractmethod
    def get(self, key: str) -> Optional[Any]:
        pass
    
    @abstractmethod
    def set(self, key: str, value: Any) -> bool:
        pass
    
    @abstractmethod
    def delete(self, key: str) -> bool:
        pass
    
    @abstractmethod
    def clear(self) -> bool:
        pass

class FileCache(CacheStrategy):
    def __init__(self, cache_dir: str, filename: str, max_age_days: int = 30):
        self.cache_dir = cache_dir
        self.cache_file = os.path.join(cache_dir, filename)
        self.max_age_days = max_age_days
        os.makedirs(cache_dir, exist_ok=True)
    
    def get(self, key: str) -> Optional[Any]:
        try:
            cache_data = self._load_cache()
            if key in cache_data:
                entry = cache_data[key]
                if self._is_valid(entry):
                    return entry.get('value')
        except Exception as e:
            logger.error(f"Error reading cache: {e}")
        return None
    
    def set(self, key: str, value: Any) -> bool:
        try:
            cache_data = self._load_cache()
            cache_data[key] = {
                'value': value,
                'timestamp': datetime.datetime.now().isoformat()
            }
            self._save_cache(cache_data)
            return True
        except Exception as e:
            logger.error(f"Error writing cache: {e}")
            return False
    
    def delete(self, key: str) -> bool:
        try:
            cache_data = self._load_cache()
            if key in cache_data:
                del cache_data[key]
                self._save_cache(cache_data)
                return True
            return False
        except Exception as e:
            logger.error(f"Error deleting from cache: {e}")
            return False
    
    def clear(self) -> bool:
        try:
            if os.path.exists(self.cache_file):
                os.remove(self.cache_file)
            return True
        except Exception as e:
            logger.error(f"Error clearing cache: {e}")
            return False
    
    def _load_cache(self) -> Dict[str, Any]:
        if not os.path.exists(self.cache_file):
            return {}
        try:
            with open(self.cache_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError) as e:
            logger.error(f"Error loading cache file: {e}")
            return {}
    
    def _save_cache(self, cache_data: Dict[str, Any]) -> bool:
        try:
            with open(self.cache_file, 'w', encoding='utf-8') as f:
                json.dump(cache_data, f, ensure_ascii=False, indent=2)
            return True
        except IOError as e:
            logger.error(f"Error saving cache file: {e}")
            return False
    
    def _is_valid(self, entry: Dict[str, Any]) -> bool:
        if not isinstance(entry, dict) or 'timestamp' not in entry:
            return False
        try:
            entry_time = datetime.datetime.fromisoformat(entry['timestamp'])
            age_days = (datetime.datetime.now() - entry_time).days
            return age_days <= self.max_age_days
        except (ValueError, TypeError):
            return False

class MemoryCache(CacheStrategy):
    def __init__(self, capacity: int = 100):
        self.capacity = capacity
        self.cache: OrderedDict[str, Any] = OrderedDict()
    
    def get(self, key: str) -> Optional[Any]:
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        return None
    
    def set(self, key: str, value: Any) -> bool:
        if key in self.cache:
            self.cache.move_to_end(key)
        else:
            if len(self.cache) >= self.capacity:
                self.cache.popitem(last=False)
        self.cache[key] = value
        return True
    
    def delete(self, key: str) -> bool:
        if key in self.cache:
            del self.cache[key]
            return True
        return False
    
    def clear(self) -> bool:
        self.cache.clear()
        return True

class CacheManager:
    def __init__(self, cache_dir: str = 'cache'):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)
        
        self.resolution_cache = FileCache(cache_dir, 'resolutions.json', max_age_days=30)
        self.query_cache = FileCache(cache_dir, 'query_cache.json', max_age_days=1)
        self.memory_cache = MemoryCache(capacity=50)
    
    def get_cached_resolutions(self, country: Optional[str] = None, 
                           topic: Optional[str] = None) -> List[Dict]:
        cache_key = self._generate_cache_key(country, topic)
        
        cached = self.memory_cache.get(cache_key)
        if cached:
            return cached
        
        cached = self.query_cache.get(cache_key)
        if cached:
            self.memory_cache.set(cache_key, cached)
            return cached
        
        cached = self.resolution_cache.get('resolutions')
        if cached:
            filtered = self._filter_by_country_and_topic(cached, country, topic)
            self.memory_cache.set(cache_key, filtered)
            self.query_cache.set(cache_key, filtered)
            return filtered
        
        return []
    
    def add_resolutions_to_cache(self, resolutions: List[Dict]) -> bool:
        try:
            cache_data = self.resolution_cache._load_cache()
            cache_data['resolutions'] = resolutions
            cache_data['last_updated'] = datetime.datetime.now().isoformat()
            return self.resolution_cache._save_cache(cache_data)
        except Exception as e:
            logger.error(f"Error adding resolutions to cache: {e}")
            return False
    
    def is_cache_valid(self) -> bool:
        cache_data = self.resolution_cache._load_cache()
        if not cache_data.get('resolutions'):
            return False
        
        last_updated = cache_data.get('last_updated')
        if not last_updated:
            return False
        
        try:
            last_updated_time = datetime.datetime.fromisoformat(last_updated)
            age_days = (datetime.datetime.now() - last_updated_time).days
            return age_days <= 30
        except (ValueError, TypeError):
            return False
    
    def preload_cache(self) -> bool:
        try:
            from un_scraper import UNScraper
            from search_engine import SearchEngine
            
            scraper = UNScraper()
            search_engine = SearchEngine(scraper)
            
            hot_queries = [
                ('China', 'economy'),
                ('USA', 'climate'),
                ('Russia', 'security'),
                ('Ukraine', 'conflict'),
                ('India', 'development')
            ]
            
            all_resolutions = []
            for country, topic in hot_queries:
                results = search_engine.search(country, topic)
                all_resolutions.extend(results)
            
            if all_resolutions:
                return self.add_resolutions_to_cache(all_resolutions)
            return False
        except Exception as e:
            logger.error(f"Error preloading cache: {e}")
            return False
    
    def clear_cache(self) -> bool:
        success = True
        success &= self.resolution_cache.clear()
        success &= self.query_cache.clear()
        success &= self.memory_cache.clear()
        return success
    
    def get_cache_stats(self) -> Dict[str, Any]:
        return {
            'resolution_cache_size': len(self.resolution_cache._load_cache()),
            'query_cache_size': len(self.query_cache._load_cache()),
            'memory_cache_size': len(self.memory_cache.cache),
            'cache_valid': self.is_cache_valid()
        }
    
    def _generate_cache_key(self, country: Optional[str], topic: Optional[str]) -> str:
        return f"{country or 'None'}_{topic or 'None'}"
    
    def _filter_by_country_and_topic(self, resolutions: List[Dict], 
                                   country: Optional[str], 
                                   topic: Optional[str]) -> List[Dict]:
        if not country and not topic:
            return resolutions
        
        filtered = []
        for res in resolutions:
            title_lower = res.get('title', '').lower()
            
            country_match = not country or country.lower() in title_lower
            topic_match = not topic or topic.lower() in title_lower
            
            if country_match or topic_match:
                filtered.append(res)
        
        return filtered