import json
import os

class CountryInfoManager:
    def __init__(self):
        self.data_file = os.path.join(os.path.dirname(__file__), 'data', 'countries.json')
        self.countries = self._load_countries()
    
    def _load_countries(self):
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"警告: 国家信息文件未找到: {self.data_file}")
            return {}
        except json.JSONDecodeError as e:
            print(f"错误: 国家信息文件格式错误: {e}")
            return {}
    
    def get_country_info(self, country_name):
        if not country_name:
            return None
        
        country_key = country_name.lower().strip()
        return self.countries.get(country_key)
    
    def get_official_website(self, country_name):
        info = self.get_country_info(country_name)
        return info.get('official_website') if info else None
    
    def get_un_mission(self, country_name):
        info = self.get_country_info(country_name)
        return info.get('un_mission') if info else None
    
    def get_country_description(self, country_name):
        info = self.get_country_info(country_name)
        return info.get('description') if info else None
    
    def get_all_countries(self):
        return list(self.countries.keys())
    
    def search_countries(self, query):
        if not query:
            return []
        
        query = query.lower()
        results = []
        
        for key, info in self.countries.items():
            if (query in key or 
                query in info.get('name', '').lower() or
                query in info.get('official_name', '').lower()):
                results.append({
                    'key': key,
                    'name': info.get('name'),
                    'official_name': info.get('official_name')
                })
        
        return results[:10]