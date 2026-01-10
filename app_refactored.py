from flask import Flask, render_template, request, jsonify
from layered_search_manager import LayeredSearchManager
from country_info import CountryInfoManager
from typing import List, Dict, Optional, Any
from functools import wraps
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

class ResultProcessor:
    def __init__(self):
        self.search_manager = LayeredSearchManager()
        self.country_info_manager = CountryInfoManager()
    
    def process_search_request(self, country: str, topic: str, 
                         start_year: str, end_year: str,
                         committee: str, sort_by: str, sort_order: str) -> Dict[str, Any]:
        search_result = self.search_manager.search(country, topic, max_results=50)
        
        raw_results = search_result['results']
        filtered_results = self._apply_filters(raw_results, start_year, end_year, committee)
        sorted_results = self._apply_sorting(filtered_results, sort_by, sort_order)
        
        return {
            'all_results': sorted_results,
            'by_committee': self._classify_by_field(sorted_results, 'source'),
            'by_year': self._classify_by_field(sorted_results, 'year'),
            'country_info': self.country_info_manager.get_country_info(country),
            'search_source': search_result['source'],
            'search_time': search_result['time']
        }
    
    def _apply_filters(self, results: List[Dict], start_year: str, 
                     end_year: str, committee: str) -> List[Dict]:
        filtered = results
        
        if start_year or end_year:
            filtered = self._filter_by_year_range(filtered, start_year, end_year)
        
        if committee:
            filtered = self._filter_by_committee(filtered, committee)
        
        return filtered
    
    def _filter_by_year_range(self, results: List[Dict], 
                            start_year: str, end_year: str) -> List[Dict]:
        if not (start_year or end_year):
            return results
        
        filtered = []
        start_int = int(start_year) if start_year else None
        end_int = int(end_year) if end_year else None
        
        for res in results:
            year_str = res.get('year', '')
            if year_str and year_str.isdigit():
                year_int = int(year_str)
                if start_int and year_int < start_int:
                    continue
                if end_int and year_int > end_int:
                    continue
                filtered.append(res)
        
        return filtered
    
    def _filter_by_committee(self, results: List[Dict], committee: str) -> List[Dict]:
        if not committee:
            return results
        return [res for res in results if res.get('source', '') == committee]
    
    def _apply_sorting(self, results: List[Dict], 
                      sort_by: str, sort_order: str) -> List[Dict]:
        if not results:
            return results
        
        reverse = sort_order == 'desc'
        
        if sort_by == 'year':
            return sorted(results, key=lambda x: x.get('year', '0'), reverse=reverse)
        elif sort_by == 'title':
            return sorted(results, key=lambda x: x.get('title', ''), reverse=reverse)
        return results
    
    def _classify_by_field(self, results: List[Dict], field: str) -> Dict[str, List[Dict]]:
        classified = {}
        for res in results:
            key = res.get(field, 'Unknown')
            if key not in classified:
                classified[key] = []
            classified[key].append(res)
        return classified

class RequestValidator:
    @staticmethod
    def validate_search_params(params: Dict[str, str]) -> Dict[str, Any]:
        validated = {
            'country': params.get('country', '').strip(),
            'topic': params.get('topic', '').strip(),
            'start_year': RequestValidator._validate_year(params.get('start_year', '')),
            'end_year': RequestValidator._validate_year(params.get('end_year', '')),
            'committee': params.get('committee', '').strip(),
            'sort_by': params.get('sort_by', 'relevance').strip(),
            'sort_order': params.get('sort_order', 'desc').strip()
        }
        
        if validated['sort_by'] not in ['year', 'title', 'relevance']:
            validated['sort_by'] = 'relevance'
        
        if validated['sort_order'] not in ['asc', 'desc']:
            validated['sort_order'] = 'desc'
        
        return validated
    
    @staticmethod
    def _validate_year(year_str: str) -> str:
        if not year_str:
            return ''
        if year_str.isdigit():
            year_int = int(year_str)
            if 1945 <= year_int <= 2030:
                return str(year_int)
        return ''

def handle_errors(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except Exception as e:
            logger.error(f"Error in {f.__name__}: {str(e)}", exc_info=True)
            return jsonify({'error': str(e), 'success': False}), 500
    return wrapper

result_processor = ResultProcessor()

@app.route('/')
def home():
    return render_template('index_advanced.html')

@app.route('/search', methods=['POST'])
@handle_errors
def search():
    params = RequestValidator.validate_search_params(request.form)
    
    result_data = result_processor.process_search_request(
        country=params['country'],
        topic=params['topic'],
        start_year=params['start_year'],
        end_year=params['end_year'],
        committee=params['committee'],
        sort_by=params['sort_by'],
        sort_order=params['sort_order']
    )
    
    return render_template('results.html',
                          all_results=result_data['all_results'],
                          by_committee=result_data['by_committee'],
                          by_year=result_data['by_year'],
                          country=params['country'],
                          topic=params['topic'],
                          country_info=result_data['country_info'],
                          start_year=params['start_year'],
                          end_year=params['end_year'],
                          committee=params['committee'],
                          sort_by=params['sort_by'],
                          sort_order=params['sort_order'],
                          search_source=result_data['search_source'],
                          search_time=result_data['search_time'])

@app.route('/api/cache_stats')
@handle_errors
def cache_stats():
    stats = result_processor.search_manager.get_cache_stats()
    return jsonify(stats)

@app.route('/api/cache/prewarm', methods=['POST'])
@handle_errors
def prewarm_cache():
    result_processor.search_manager.prewarm_cache(top_n=20)
    return jsonify({'success': True, 'message': 'Cache prewarmed'})

@app.route('/api/cache/clear', methods=['POST'])
@handle_errors
def clear_cache():
    result_processor.search_manager.clear_cache()
    return jsonify({'success': True, 'message': 'Cache cleared'})

@app.route('/api/hot_queries')
@handle_errors
def hot_queries():
    queries = result_processor.search_manager.get_hot_queries(top_n=10)
    return jsonify({'queries': queries})

if __name__ == '__main__':
    logger.info("MUN Hunter - 启动中...")
    logger.info("正在预热缓存...")
    result_processor.search_manager.prewarm_cache(top_n=20)
    logger.info("缓存预热完成")
    logger.info("服务器启动在 http://127.0.0.1:5001")
    app.run(debug=True, port=5001)