from flask import Flask, render_template, request, jsonify
from layered_search_manager_refactored import LayeredSearchManager
from country_info import CountryInfoManager

app = Flask(__name__)

# 初始化分层搜索管理器
search_manager = LayeredSearchManager()

@app.route('/')
def home():
    return render_template('index_advanced.html')

@app.route('/search', methods=['POST'])
def search():
    country = request.form.get('country', '')
    topic = request.form.get('topic', '')
    
    country_info_manager = CountryInfoManager()
    country_info = country_info_manager.get_country_info(country)
    
    start_year = request.form.get('start_year', '')
    end_year = request.form.get('end_year', '')
    committee = request.form.get('committee', '')
    sort_by = request.form.get('sort_by', 'relevance')
    sort_order = request.form.get('sort_order', 'desc')
    
    # 使用分层搜索管理器进行搜索
    search_result = search_manager.search(country, topic, max_results=50)
    
    raw_results = search_result['results']
    search_source = search_result['source']
    search_time = search_result['time']
    
    # 应用过滤器
    filtered_results = apply_filters(raw_results, start_year, end_year, committee)
    
    # 应用排序
    sorted_results = apply_sorting(filtered_results, sort_by, sort_order)
    
    # 分类结果
    classified_results = {
        'all_results': sorted_results,
        'by_committee': classify_by_committee(sorted_results),
        'by_year': classify_by_year(sorted_results)
    }
    
    print(f"DEBUG: Final results count = {len(classified_results['all_results'])}")
    
    return render_template('results_refactored.html', 
                          all_results=classified_results['all_results'],
                          by_committee=classified_results['by_committee'],
                          by_year=classified_results['by_year'],
                          country=country, 
                          topic=topic,
                          country_info=country_info,
                          start_year=start_year,
                          end_year=end_year,
                          committee=committee,
                          sort_by=sort_by,
                          sort_order=sort_order,
                          search_source=search_source,
                          search_time=search_time)

def apply_filters(results, start_year, end_year, committee):
    """应用高级过滤器到搜索结果"""
    filtered = results
    
    # 按年份范围过滤
    if start_year or end_year:
        filtered = []
        for res in filtered:
            year = res.get('year', '')
            if year and year.isdigit():
                year_int = int(year)
                if start_year and year_int < int(start_year):
                    continue
                if end_year and year_int > int(end_year):
                    continue
                filtered.append(res)
    
    # 按委员会过滤
    if committee:
        filtered = [res for res in filtered if res.get('source', '') == committee]
    
    return filtered

def classify_by_committee(results):
    """按委员会分类结果"""
    classified = {}
    for res in results:
        committee = res.get('source', 'Unknown')
        if committee not in classified:
            classified[committee] = []
        classified[committee].append(res)
    return classified

def classify_by_year(results):
    """按年份分类结果"""
    classified = {}
    for res in results:
        year = res.get('year', 'Unknown')
        if year not in classified:
            classified[year] = []
        classified[year].append(res)
    return classified

def apply_sorting(results, sort_by, sort_order):
    """应用排序到搜索结果"""
    if not results:
        return results
    
    reverse = (sort_order == 'desc')
    
    if sort_by == 'year':
        sorted_results = sorted(results, key=lambda x: x.get('year', '0'), reverse=reverse)
    elif sort_by == 'title':
        sorted_results = sorted(results, key=lambda x: x.get('title', ''), reverse=reverse)
    else:  # relevance (default)
        sorted_results = results
    
    print(f"DEBUG: Sorting applied. sort_by={sort_by}, sort_order={sort_order}")
    return sorted_results

@app.route('/api/cache_stats')
def cache_stats():
    """API端点：获取缓存统计信息"""
    stats = search_manager.get_cache_stats()
    return jsonify(stats)

@app.route('/api/cache/prewarm', methods=['POST'])
def prewarm_cache():
    """API端点：预热缓存"""
    search_manager.prewarm_cache(top_n=20)
    return jsonify({'success': True, 'message': 'Cache prewarmed'})

@app.route('/api/cache/clear', methods=['POST'])
def clear_cache():
    """API端点：清除缓存"""
    search_manager.clear_cache()
    return jsonify({'success': True, 'message': 'Cache cleared'})

@app.route('/api/hot_queries')
def hot_queries():
    """API端点：获取高频查询"""
    queries = search_manager.get_hot_queries(top_n=10)
    return jsonify({'queries': queries})

if __name__ == '__main__':
    # 应用启动时预热缓存
    print("MUN Hunter - 启动中...")
    print("正在预热缓存...")
    search_manager.prewarm_cache(top_n=20)
    print("缓存预热完成")
    
    print("服务器启动在 http://127.0.0.1:5001")
    app.run(debug=True, port=5001)
