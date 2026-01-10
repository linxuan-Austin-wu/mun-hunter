import json
import os
import time
from collections import OrderedDict
from collections import defaultdict
from datetime import datetime, timedelta

class LRUCache:
    """LRU缓存实现"""
    
    def __init__(self, capacity=100):
        self.capacity = capacity
        self.cache = OrderedDict()
        self.access_count = defaultdict(int)
        self.access_time = {}
    
    def get(self, key):
        """获取缓存项"""
        if key not in self.cache:
            return None
        self.cache.move_to_end(key)
        self.access_count[key] += 1
        self.access_time[key] = time.time()
        return self.cache[key]
    
    def put(self, key, value):
        """添加或更新缓存项"""
        if key in self.cache:
            self.cache.move_to_end(key)
        else:
            if len(self.cache) >= self.capacity:
                self.cache.popitem(last=False)
        self.cache[key] = value
        self.access_count[key] += 1
        self.access_time[key] = time.time()
    
    def remove(self, key):
        """删除缓存项"""
        if key in self.cache:
            del self.cache[key]
            del self.access_count[key]
            if key in self.access_time:
                del self.access_time[key]
    
    def clear(self):
        """清空缓存"""
        self.cache.clear()
        self.access_count.clear()
        self.access_time.clear()
    
    def get_hot_keys(self, top_n=10):
        """获取访问频率最高的键"""
        return sorted(self.access_count.items(), 
                     key=lambda x: x[1], reverse=True)[:top_n]
    
    def get_size(self):
        """获取缓存大小"""
        return len(self.cache)


class SmartCacheManager:
    """智能缓存管理器"""
    
    def __init__(self, cache_dir='cache'):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)
        
        # L1缓存：热点查询（内存）
        self.l1_cache = LRUCache(capacity=50)
        
        # L2缓存：查询结果（文件）
        self.query_cache_file = os.path.join(cache_dir, 'query_cache.json')
        self.max_query_cache_age = 1  # 1天
        self.max_query_cache_size = 200
        
        # 搜索统计
        self.stats_file = os.path.join(cache_dir, 'search_stats.json')
        self.search_stats = self._load_search_stats()
        
        # 缓存统计
        self.cache_stats = {
            'l1_hits': 0,
            'l2_hits': 0,
            'l3_hits': 0,
            'misses': 0,
            'total_queries': 0
        }
    
    def _load_search_stats(self):
        """加载搜索统计数据"""
        if os.path.exists(self.stats_file):
            try:
                with open(self.stats_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                pass
        return {
            'query_count': {},
            'last_updated': datetime.now().isoformat()
        }
    
    def _save_search_stats(self):
        """保存搜索统计数据"""
        try:
            with open(self.stats_file, 'w', encoding='utf-8') as f:
                json.dump(self.search_stats, f, ensure_ascii=False, indent=2)
        except IOError as e:
            print(f"Error saving search stats: {e}")
    
    def _load_query_cache(self):
        """加载查询缓存"""
        if os.path.exists(self.query_cache_file):
            try:
                with open(self.query_cache_file, 'r', encoding='utf-8') as f:
                    query_cache = json.load(f)
                
                # 清理过期条目
                current_time = datetime.now()
                valid_cache = {}
                
                for key, entry in query_cache.items():
                    if isinstance(entry, dict) and 'timestamp' in entry and 'results' in entry:
                        try:
                            entry_time = datetime.fromisoformat(entry['timestamp'])
                            if (current_time - entry_time).days <= self.max_query_cache_age:
                                valid_cache[key] = entry
                        except ValueError:
                            continue
                
                if len(valid_cache) != len(query_cache):
                    self._save_query_cache(valid_cache)
                
                return valid_cache
            except (json.JSONDecodeError, IOError):
                pass
        return {}
    
    def _save_query_cache(self, query_cache):
        """保存查询缓存"""
        try:
            with open(self.query_cache_file, 'w', encoding='utf-8') as f:
                json.dump(query_cache, f, ensure_ascii=False, indent=2)
        except IOError as e:
            print(f"Error saving query cache: {e}")
    
    def generate_query_key(self, country, topic):
        """生成查询键"""
        return f"{country or 'None'}_{topic or 'None'}"
    
    def get_l1(self, country, topic):
        """从L1缓存获取"""
        query_key = self.generate_query_key(country, topic)
        result = self.l1_cache.get(query_key)
        
        if result:
            self.cache_stats['l1_hits'] += 1
            self._update_query_stats(query_key, country, topic)
            return result
        
        return None
    
    def put_l1(self, country, topic, results):
        """存入L1缓存"""
        query_key = self.generate_query_key(country, topic)
        self.l1_cache.put(query_key, results)
    
    def get_l2(self, country, topic):
        """从L2缓存获取"""
        query_key = self.generate_query_key(country, topic)
        query_cache = self._load_query_cache()
        
        if query_key in query_cache:
            entry = query_cache[query_key]
            self.cache_stats['l2_hits'] += 1
            self._update_query_stats(query_key, country, topic)
            
            # 同时存入L1缓存
            self.put_l1(country, topic, entry['results'])
            
            return entry['results']
        
        return None
    
    def put_l2(self, country, topic, results):
        """存入L2缓存"""
        query_key = self.generate_query_key(country, topic)
        query_cache = self._load_query_cache()
        
        # 限制缓存大小
        if len(query_cache) >= self.max_query_cache_size:
            # 删除最旧的条目
            oldest_key = min(query_cache.keys(), 
                           key=lambda k: query_cache[k].get('timestamp', ''))
            del query_cache[oldest_key]
        
        query_cache[query_key] = {
            'results': results,
            'timestamp': datetime.now().isoformat(),
            'country': country,
            'topic': topic
        }
        
        self._save_query_cache(query_cache)
    
    def _update_query_stats(self, query_key, country, topic):
        """更新查询统计"""
        if query_key not in self.search_stats['query_count']:
            self.search_stats['query_count'][query_key] = {
                'count': 0,
                'country': country,
                'topic': topic,
                'last_accessed': datetime.now().isoformat()
            }
        
        self.search_stats['query_count'][query_key]['count'] += 1
        self.search_stats['query_count'][query_key]['last_accessed'] = datetime.now().isoformat()
        self.search_stats['last_updated'] = datetime.now().isoformat()
        
        # 每10次查询保存一次统计
        if self.search_stats['query_count'][query_key]['count'] % 10 == 0:
            self._save_search_stats()
    
    def get_hot_queries(self, top_n=10):
        """获取高频查询"""
        queries = [(key, data['count'], data['country'], data['topic']) 
                  for key, data in self.search_stats['query_count'].items()]
        return sorted(queries, key=lambda x: x[1], reverse=True)[:top_n]
    
    def prewarm_cache(self, resolution_config_manager, top_n=20):
        """预热缓存"""
        hot_queries = self.get_hot_queries(top_n)
        
        for query_key, count, country, topic in hot_queries:
            # 检查L1缓存是否已存在
            if not self.l1_cache.get(query_key):
                # 从配置管理器获取预定义决议
                results = resolution_config_manager.search_resolutions(country, topic)
                if results:
                    self.put_l1(country, topic, results)
                    print(f"Prewarmed cache for: {query_key} (count: {count})")
    
    def get_cache_stats(self):
        """获取缓存统计"""
        self.cache_stats['total_queries'] = (
            self.cache_stats['l1_hits'] + 
            self.cache_stats['l2_hits'] + 
            self.cache_stats['l3_hits'] + 
            self.cache_stats['misses']
        )
        
        if self.cache_stats['total_queries'] > 0:
            self.cache_stats['hit_rate'] = (
                (self.cache_stats['l1_hits'] + self.cache_stats['l2_hits']) / 
                self.cache_stats['total_queries'] * 100
            )
        else:
            self.cache_stats['hit_rate'] = 0
        
        return self.cache_stats
    
    def clear_all_cache(self):
        """清空所有缓存"""
        self.l1_cache.clear()
        
        if os.path.exists(self.query_cache_file):
            os.remove(self.query_cache_file)
        
        self.cache_stats = {
            'l1_hits': 0,
            'l2_hits': 0,
            'l3_hits': 0,
            'misses': 0,
            'total_queries': 0
        }
        
        print("All caches cleared")