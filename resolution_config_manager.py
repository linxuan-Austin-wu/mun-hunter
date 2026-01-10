import json
import os
from typing import List, Dict, Optional

class ResolutionConfigManager:
    """决议配置管理器"""
    
    def __init__(self, config_path='data/resolutions_config.json'):
        self.config_path = config_path
        self.config = None
        self._load_config()
        
        # 构建索引
        self._build_indexes()
    
    def _load_config(self):
        """加载配置文件"""
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    self.config = json.load(f)
                print(f"Loaded resolution config from {self.config_path}")
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error loading config: {e}")
                self.config = self._get_default_config()
        else:
            print(f"Config file not found, using default config")
            self.config = self._get_default_config()
    
    def _get_default_config(self):
        """获取默认配置"""
        return {
            "metadata": {
                "version": "1.0",
                "last_updated": "2026-01-07",
                "total_resolutions": 0,
                "categories": []
            },
            "hot_resolutions": {
                "description": "高频搜索的热点决议",
                "resolutions": []
            },
            "category_resolutions": {},
            "country_specific": {}
        }
    
    def _build_indexes(self):
        """构建索引以加速查询"""
        # 按国家索引
        self.country_index = {}
        # 按议题索引
        self.topic_index = {}
        # 按关键词索引
        self.keyword_index = {}
        
        # 索引热点决议
        for res in self.config.get('hot_resolutions', {}).get('resolutions', []):
            self._index_resolution(res)
        
        # 索引分类决议
        for category, data in self.config.get('category_resolutions', {}).items():
            for res in data.get('resolutions', []):
                res['category'] = category
                self._index_resolution(res)
        
        # 索引国家特定决议
        for country, data in self.config.get('country_specific', {}).items():
            for res in data.get('resolutions', []):
                res['country_specific'] = country
                self._index_resolution(res)
    
    def _index_resolution(self, resolution):
        """为单个决议建立索引"""
        # 按国家索引
        for country in resolution.get('countries', []):
            if country not in self.country_index:
                self.country_index[country] = []
            self.country_index[country].append(resolution)
        
        # 按议题索引
        for topic in resolution.get('topics', []):
            if topic not in self.topic_index:
                self.topic_index[topic] = []
            self.topic_index[topic].append(resolution)
        
        # 按关键词索引
        for keyword in resolution.get('keywords', []):
            if keyword not in self.keyword_index:
                self.keyword_index[keyword] = []
            self.keyword_index[keyword].append(resolution)
    
    def search_resolutions(self, country: Optional[str] = None, 
                         topic: Optional[str] = None,
                         max_results: int = 10) -> List[Dict]:
        """
        搜索决议
        
        Args:
            country: 国家名称
            topic: 议题名称
            max_results: 最大返回结果数
        
        Returns:
            匹配的决议列表
        """
        results = []
        seen_ids = set()
        
        # 策略1：精确匹配国家和议题
        if country and topic:
            # 检查国家特定决议
            if country.lower() in self.country_index:
                for res in self.country_index[country.lower()]:
                    if res['id'] not in seen_ids:
                        if self._matches_topic(res, topic):
                            results.append(self._format_resolution(res))
                            seen_ids.add(res['id'])
            
            # 检查议题索引
            if topic.lower() in self.topic_index:
                for res in self.topic_index[topic.lower()]:
                    if res['id'] not in seen_ids:
                        if self._matches_country(res, country):
                            results.append(self._format_resolution(res))
                            seen_ids.add(res['id'])
        
        # 策略2：仅匹配国家
        elif country:
            if country.lower() in self.country_index:
                for res in self.country_index[country.lower()]:
                    if res['id'] not in seen_ids:
                        results.append(self._format_resolution(res))
                        seen_ids.add(res['id'])
        
        # 策略3：仅匹配议题
        elif topic:
            if topic.lower() in self.topic_index:
                for res in self.topic_index[topic.lower()]:
                    if res['id'] not in seen_ids:
                        results.append(self._format_resolution(res))
                        seen_ids.add(res['id'])
        
        # 策略4：关键词匹配
        if not results and (country or topic):
            search_terms = []
            if country:
                search_terms.extend(country.lower().split())
            if topic:
                search_terms.extend(topic.lower().split())
            
            for term in search_terms:
                if term in self.keyword_index:
                    for res in self.keyword_index[term]:
                        if res['id'] not in seen_ids:
                            results.append(self._format_resolution(res))
                            seen_ids.add(res['id'])
        
        # 按优先级排序
        results.sort(key=lambda x: x.get('priority', 0), reverse=True)
        
        return results[:max_results]
    
    def _matches_country(self, resolution: Dict, country: str) -> bool:
        """检查决议是否匹配国家"""
        country_lower = country.lower()
        countries = [c.lower() for c in resolution.get('countries', [])]
        return country_lower in countries
    
    def _matches_topic(self, resolution: Dict, topic: str) -> bool:
        """检查决议是否匹配议题"""
        topic_lower = topic.lower()
        topics = [t.lower() for t in resolution.get('topics', [])]
        return topic_lower in topics
    
    def _format_resolution(self, resolution: Dict) -> Dict:
        """格式化决议数据"""
        return {
            'title': resolution.get('title', ''),
            'url': resolution.get('url', ''),
            'source': resolution.get('source', ''),
            'year': resolution.get('year', ''),
            'priority': resolution.get('priority', 0),
            'keywords': resolution.get('keywords', []),
            'countries': resolution.get('countries', []),
            'topics': resolution.get('topics', []),
            'id': resolution.get('id', '')
        }
    
    def get_hot_resolutions(self, limit: int = 10) -> List[Dict]:
        """获取热点决议"""
        hot_resolutions = self.config.get('hot_resolutions', {}).get('resolutions', [])
        return [self._format_resolution(res) for res in hot_resolutions[:limit]]
    
    def get_resolutions_by_category(self, category: str, limit: int = 10) -> List[Dict]:
        """按类别获取决议"""
        category_data = self.config.get('category_resolutions', {}).get(category, {})
        resolutions = category_data.get('resolutions', [])
        return [self._format_resolution(res) for res in resolutions[:limit]]
    
    def get_resolutions_by_country(self, country: str, limit: int = 10) -> List[Dict]:
        """按国家获取决议"""
        country_lower = country.lower()
        
        # 检查国家特定决议
        if country_lower in self.config.get('country_specific', {}):
            country_data = self.config['country_specific'][country_lower]
            resolutions = country_data.get('resolutions', [])
            return [self._format_resolution(res) for res in resolutions[:limit]]
        
        # 检查索引
        if country_lower in self.country_index:
            return [self._format_resolution(res) for res in self.country_index[country_lower][:limit]]
        
        return []
    
    def get_categories(self) -> List[str]:
        """获取所有类别"""
        return list(self.config.get('category_resolutions', {}).keys())
    
    def get_metadata(self) -> Dict:
        """获取元数据"""
        return self.config.get('metadata', {})
    
    def reload_config(self):
        """重新加载配置文件"""
        print("Reloading resolution config...")
        self._load_config()
        self._build_indexes()
        print("Config reloaded successfully")
    
    def add_resolution(self, category: str, resolution: Dict):
        """添加新决议到配置"""
        if category not in self.config['category_resolutions']:
            self.config['category_resolutions'][category] = {
                'description': f'{category}相关决议',
                'resolutions': []
            }
        
        self.config['category_resolutions'][category]['resolutions'].append(resolution)
        self._index_resolution(resolution)
        
        # 更新元数据
        self.config['metadata']['total_resolutions'] += 1
        self.config['metadata']['last_updated'] = '2026-01-07'
        
        # 保存配置
        self._save_config()
    
    def _save_config(self):
        """保存配置到文件"""
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
            print(f"Config saved to {self.config_path}")
        except IOError as e:
            print(f"Error saving config: {e}")