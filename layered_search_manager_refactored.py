import requests
from bs4 import BeautifulSoup
import re
import urllib.parse
from typing import List, Dict, Optional, Tuple, Any
from abc import ABC, abstractmethod
from functools import lru_cache
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SynonymMapper:
    def __init__(self):
        self.country_synonyms = {
            "china": ["china", "chinese", "people's republic of china", "prc", "pr of china", "中", "中国"],
            "usa": ["usa", "united states", "united states of america", "american", "us"],
            "uk": ["uk", "united kingdom", "united kingdom of great britain and northern ireland", "british", "great britain"],
            "russia": ["russia", "russian", "russian federation", "rf"],
            "france": ["france", "french", "french republic"],
            "germany": ["germany", "german", "federal republic of germany", "frg"],
            "japan": ["japan", "japanese"],
            "india": ["india", "indian", "republic of india"],
            "brazil": ["brazil", "brazilian", "federative republic of brazil"],
            "canada": ["canada", "canadian"],
            "australia": ["australia", "australian", "commonwealth of australia"],
            "italy": ["italy", "italian", "italian republic"],
            "spain": ["spain", "spanish", "kingdom of spain"],
            "mexico": ["mexico", "mexican", "united mexican states"],
            "south korea": ["south korea", "korea", "republic of korea", "south korean", "rok"],
            "north korea": ["north korea", "democratic people's republic of korea", "north korean", "dprk"],
            "south africa": ["south africa", "south african", "republic of south africa"],
            "egypt": ["egypt", "egyptian", "arab republic of egypt"],
            "saudi arabia": ["saudi arabia", "saudi", "kingdom of saudi arabia", "ksa"],
            "iran": ["iran", "iranian", "islamic republic of iran"],
            "iraq": ["iraq", "iraqi", "republic of iraq"],
            "afghanistan": ["afghanistan", "afghan", "islamic emirate of afghanistan"],
            "pakistan": ["pakistan", "pakistani", "islamic republic of pakistan"],
            "bangladesh": ["bangladesh", "bangladeshi", "people's republic of bangladesh"],
            "vietnam": ["vietnam", "vietnamese", "socialist republic of vietnam"],
            "thailand": ["thailand", "thai", "kingdom of thailand"],
            "indonesia": ["indonesia", "indonesian", "republic of indonesia"],
            "philippines": ["philippines", "filipino", "republic of the philippines"],
            "argentina": ["argentina", "argentine", "republic of argentina"],
            "chile": ["chile", "chilean", "republic of chile"],
            "peru": ["peru", "peruvian", "republic of peru"],
            "colombia": ["colombia", "colombian", "republic of colombia"],
            "venezuela": ["venezuela", "venezuelan", "bolivarian republic of venezuela"],
            "nigeria": ["nigeria", "nigerian", "federal republic of nigeria"],
            "kenya": ["kenya", "kenyan", "republic of kenya"],
            "ethiopia": ["ethiopia", "ethiopian", "federal democratic republic of ethiopia"],
            "algeria": ["algeria", "algerian", "people's democratic republic of algeria"],
            "morocco": ["morocco", "moroccan", "kingdom of morocco"],
            "uae": ["uae", "united arab emirates", "emirates"],
            "qatar": ["qatar", "qatari", "state of qatar"],
            "kuwait": ["kuwait", "kuwaiti", "state of kuwait"],
            "sweden": ["sweden", "swedish", "kingdom of sweden"],
            "norway": ["norway", "norwegian", "kingdom of norway"],
            "denmark": ["denmark", "danish", "kingdom of denmark"],
            "finland": ["finland", "finnish", "republic of finland"],
            "switzerland": ["switzerland", "swiss", "swiss confederation"],
            "austria": ["austria", "austrian", "republic of austria"],
            "belgium": ["belgium", "belgian", "kingdom of belgium"],
            "portugal": ["portugal", "portuguese", "portuguese republic"],
            "netherlands": ["netherlands", "dutch", "kingdom of the netherlands"],
            "poland": ["poland", "polish", "republic of poland"],
            "romania": ["romania", "romanian", "romanian republic"],
            "czech republic": ["czech republic", "czech", "czechia"],
            "slovakia": ["slovakia", "slovak", "slovak republic"],
            "hungary": ["hungary", "hungarian", "republic of hungary"],
            "bulgaria": ["bulgaria", "bulgarian", "republic of bulgaria"],
            "greece": ["greece", "greek", "hellenic republic"],
            "turkey": ["turkey", "turkish", "republic of turkey"],
            "ukraine": ["ukraine", "ukrainian"],
            "syria": ["syria", "syrian", "syrian arab republic"],
            "belarus": ["belarus", "belarusian", "republic of belarus"],
            "serbia": ["serbia", "serbian", "republic of serbia"],
            "croatia": ["croatia", "croatian", "republic of croatia"],
            "slovenia": ["slovenia", "slovenian", "republic of slovenia"],
            "bosnia": ["bosnia", "bosnian", "bosnia and herzegovina"],
            "montenegro": ["montenegro", "montenegrin"],
            "albania": ["albania", "albanian", "republic of albania"],
            "macedonia": ["macedonia", "macedonian", "republic of north macedonia"],
            "kosovo": ["kosovo", "kosovan", "republic of kosovo"],
            "cyprus": ["cyprus", "cypriot", "republic of cyprus"],
            "iceland": ["iceland", "icelandic", "republic of iceland"],
            "luxembourg": ["luxembourg", "luxembourgish", "grand duchy of luxembourg"],
            "malta": ["malta", "maltese", "republic of malta"],
            "andorra": ["andorra", "andorran", "principality of andorra"],
            "monaco": ["monaco", "monégasque", "principality of monaco"],
            "san marino": ["san marino", "sammarinese", "republic of san marino"],
            "vatican": ["vatican", "vatican city", "holy see"],
            "liechtenstein": ["liechtenstein", "liechtensteinish", "principality of liechtenstein"],
            "latvia": ["latvia", "latvian", "republic of latvia"],
            "lithuania": ["lithuania", "lithuanian", "republic of lithuania"],
            "estonia": ["estonia", "estonian", "republic of estonia"],
            "georgia": ["georgia", "georgian", "republic of georgia"],
            "armenia": ["armenia", "armenian", "republic of armenia"],
            "azerbaijan": ["azerbaijan", "azerbaijani", "republic of azerbaijan"],
            "tajikistan": ["tajikistan", "tajik", "republic of tajikistan"],
            "uzbekistan": ["uzbekistan", "uzbek", "republic of uzbekistan"],
            "kazakhstan": ["kazakhstan", "kazakh", "republic of kazakhstan"],
            "kyrgyzstan": ["kyrgyzstan", "kyrgyz", "kyrgyz republic"],
            "turkmenistan": ["turkmenistan", "turkmen", "turkmenistan"],
            "mongolia": ["mongolia", "mongolian", "mongolia"],
            "nepal": ["nepal", "nepali", "federal democratic republic of nepal"],
            "bhutan": ["bhutan", "bhutanese", "kingdom of bhutan"],
            "sri lanka": ["sri lanka", "sri lankan", "democratic socialist republic of sri lanka"],
            "maldives": ["maldives", "maldivian", "republic of maldives"],
            "myanmar": ["myanmar", "burmese", "republic of the union of myanmar"],
            "laos": ["laos", "laotian", "lao people's democratic republic"],
            "cambodia": ["cambodia", "cambodian", "kingdom of cambodia"],
            "malaysia": ["malaysia", "malaysian", "malaysia"],
            "singapore": ["singapore", "singaporean", "republic of singapore"],
            "brunei": ["brunei", "bruneian", "brunei darussalam"],
            "east timor": ["east timor", "timorese", "democratic republic of timor-leste"],
            "papua new guinea": ["papua new guinea", "papua new guinean", "independent state of papua new guinea"],
            "fiji": ["fiji", "fijian", "republic of fiji"],
            "solomon islands": ["solomon islands", "solomon islander", "solomon islands"],
            "vanuatu": ["vanuatu", "ni-vanuatu", "republic of vanuatu"],
            "new zealand": ["new zealand", "new zealanders", "realm of new zealand"],
            "samoa": ["samoa", "samoan", "independent state of samoa"],
            "tuvalu": ["tuvalu", "tuvaluan", "tuvalu"],
            "kiribati": ["kiribati", "kiribati", "republic of kiribati"],
            "tonga": ["tonga", "tongan", "kingdom of tonga"],
            "palau": ["palau", "palauan", "republic of palau"],
            "marshall islands": ["marshall islands", "marshallese", "republic of the marshall islands"],
            "nauru": ["nauru", "nauruan", "republic of nauru"],
            "micronesia": ["micronesia", "micronesian", "federated states of micronesia"],
            "guam": ["guam", "guamanian", "guam"],
            "puerto rico": ["puerto rico", "puertorrican", "commonwealth of puerto rico"],
            "cuba": ["cuba", "cuban", "republic of cuba"],
            "haiti": ["haiti", "haitian", "republic of haiti"],
            "dominican republic": ["dominican republic", "dominican", "dominican republic"],
            "jamaica": ["jamaica", "jamaican", "jamaica"],
            "trinidad and tobago": ["trinidad and tobago", "trinidadian", "republic of trinidad and tobago"],
            "barbados": ["barbados", "barbadian", "barbados"],
            "belize": ["belize", "belizean", "belize"],
            "guatemala": ["guatemala", "guatemalan", "republic of guatemala"],
            "el salvador": ["el salvador", "salvadoran", "republic of el salvador"],
            "honduras": ["honduras", "honduran", "republic of honduras"],
            "nicaragua": ["nicaragua", "nicaraguan", "republic of nicaragua"],
            "costa rica": ["costa rica", "costarrican", "republic of costa rica"],
            "panama": ["panama", "panamanian", "republic of panama"],
            "grenada": ["grenada", "grenadian", "grenada"],
            "st lucia": ["st lucia", "saint lucia", "saint lucian"],
            "st vincent and the grenadines": ["st vincent and the grenadines", "saint vincentian"],
            "antigua and barbuda": ["antigua and barbuda", "antiguan", "barbudan"],
            "st kitts and nevis": ["st kitts and nevis", "kittitian", "nevisian"],
            "dominica": ["dominica", "dominican", "commonwealth of dominica"],
            "bahamas": ["bahamas", "bahamian", "commonwealth of the bahamas"],
            "guyana": ["guyana", "guyanese", "cooperative republic of guyana"],
            "suriname": ["suriname", "surinamese", "republic of suriname"],
            "french guiana": ["french guiana", "french guianese"],
            "equatorial guinea": ["equatorial guinea", "equatorial guinean", "republic of equatorial guinea"],
            "gabon": ["gabon", "gabonese", "gabonese republic"],
            "republic of the congo": ["republic of the congo", "congolese", "congo-brazzaville"],
            "democratic republic of the congo": ["democratic republic of the congo", "drc", "congo-kinshasa"],
            "cameroon": ["cameroon", "cameroonian", "republic of cameroon"],
            "chad": ["chad", "chadian", "republic of chad"],
            "central african republic": ["central african republic", "central african", "carl"],
            "south sudan": ["south sudan", "south sudanese", "republic of south sudan"],
            "sudan": ["sudan", "sudanese", "republic of the sudan"],
            "eritrea": ["eritrea", "eritrean", "state of eritrea"],
            "djibouti": ["djibouti", "djiboutian", "republic of djibouti"],
            "somalia": ["somalia", "somali", "federal republic of somalia"],
            "somaliland": ["somaliland", "somalilander", "republic of somaliland"],
            "kenya": ["kenya", "kenyan", "republic of kenya"],
            "uganda": ["uganda", "ugandan", "republic of uganda"],
            "tanzania": ["tanzania", "tanzanian", "united republic of tanzania"],
            "rwanda": ["rwanda", "rwandan", "republic of rwanda"],
            "burundi": ["burundi", "burundian", "republic of burundi"],
            "malawi": ["malawi", "malawian", "republic of malawi"],
            "zambia": ["zambia", "zambian", "republic of zambia"],
            "zimbabwe": ["zimbabwe", "zimbabwean", "republic of zimbabwe"],
            "botswana": ["botswana", "botswanan", "republic of botswana"],
            "namibia": ["namibia", "namibian", "republic of namibia"],
            "lesotho": ["lesotho", "mosotho", "kingdom of lesotho"],
            "swaziland": ["swaziland", "swazi", "kingdom of eswatini"],
            "angola": ["angola", "angolan", "republic of angola"],
            "mozambique": ["mozambique", "mozambican", "republic of mozambique"],
            "madagascar": ["madagascar", "malagasy", "republic of madagascar"],
            "mauritius": ["mauritius", "mauritian", "republic of mauritius"],
            "seychelles": ["seychelles", "seychellois", "republic of seychelles"],
            "comoros": ["comoros", "comorian", "union of the comoros"],
            "togo": ["togo", "togolese", "togolese republic"],
            "benin": ["benin", "beninese", "republic of benin"],
            "niger": ["niger", "nigerien", "republic of the niger"],
            "mali": ["mali", "malian", "republic of mali"],
            "guinea": ["guinea", "guinean", "republic of guinea"],
            "guinea-bissau": ["guinea-bissau", "bissau-guinean", "republic of guinea-bissau"],
            "senegal": ["senegal", "senegalese", "republic of senegal"],
            "gambia": ["gambia", "gambian", "republic of the gambia"],
            "cape verde": ["cape verde", "caboverdean", "republic of cabo verde"],
            "sierra leone": ["sierra leone", "sierra leonean", "republic of sierra leone"],
            "liberia": ["liberia", "liberian", "republic of liberia"],
            "ivory coast": ["ivory coast", "cote d'ivoire", "ivorian", "republic of côte d'ivoire"],
            "burkina faso": ["burkina faso", "burkinabé", "republic of burkina faso"],
        }
        
        self.topic_synonyms = {
            "economy": ["economy", "economic", "economics", "financial", "trade", "commerce", "business", "development"],
            "climate": ["climate", "climate change", "environment", "environmental", "global warming", "sustainability"],
            "security": ["security", "peace", "conflict", "war", "terrorism", "defense", "military"],
            "development": ["development", "sustainable development", "growth", "progress", "advancement"],
            "health": ["health", "medical", "healthcare", "pandemic", "disease", "virus"],
            "human rights": ["human rights", "rights", "freedom", "liberty", "justice"],
            "education": ["education", "learning", "school", "knowledge", "literacy"],
            "technology": ["technology", "tech", "digital", "innovation", "science", "research"],
            "migration": ["migration", "immigration", "refugee", "displacement", "asylum"],
            "energy": ["energy", "power", "renewable", "fossil fuel", "electricity"]
        }
    
    def normalize_country(self, country: str) -> Optional[str]:
        if not country:
            return None
        
        country_lower = country.lower().strip()
        
        for key, synonyms in self.country_synonyms.items():
            if country_lower in [s.lower() for s in synonyms]:
                return key
        
        return country_lower
    
    def normalize_topic(self, topic: str) -> Optional[str]:
        if not topic:
            return None
        
        topic_lower = topic.lower().strip()
        
        for key, synonyms in self.topic_synonyms.items():
            if topic_lower in [s.lower() for s in synonyms]:
                return key
        
        return topic_lower

class KeywordExtractor:
    STOP_WORDS = set([
        "a", "an", "the", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with", "by",
        "about", "against", "between", "into", "through", "during", "before", "after", "above", "below",
        "from", "up", "down", "out", "off", "over", "under", "again", "further", "then", "once",
        "here", "there", "when", "where", "why", "how", "all", "any", "both", "each", "few",
        "more", "most", "other", "some", "such", "no", "nor", "not", "only", "own", "same",
        "so", "than", "too", "very", "can", "will", "just", "don", "should", "now", "resolution",
        "regarding", "concerning", "about", "on", "for", "of", "in", "to", "with", "by", "at"
    ])
    
    @classmethod
    def extract(cls, title: str) -> List[str]:
        if not title:
            return []
        
        words = re.findall(r'\b[a-zA-Z]+\b', title.lower())
        keywords = list(set(word for word in words if len(word) > 2 and word not in cls.STOP_WORDS))
        
        return keywords

class ResolutionParser:
    @staticmethod
    def extract_year(title: str, url: str) -> str:
        year_match = re.search(r'(\d{4})', title)
        if year_match:
            return year_match.group(1)
        
        ga_match = re.search(r'a/RES/(\d{2})/', url)
        if ga_match:
            session = int(ga_match.group(1))
            return str(1945 + session)
        
        url_year_match = re.search(r'(\d{4})', url)
        if url_year_match:
            return url_year_match.group(1)
        
        return 'Unknown'
    
    @staticmethod
    def extract_source(url: str) -> str:
        if 'securitycouncil' in url:
            return 'Security Council'
        elif 'ecosoc' in url:
            return 'Economic and Social Council'
        else:
            return 'General Assembly'

class WebSearcher:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }
    
    def search_committee(self, committee: str, country: str, topic: str, 
                     max_results: int = 10) -> List[Dict[str, Any]]:
        search_term = f"{country} {topic}" if country and topic else (country or topic)
        encoded_params = urllib.parse.quote(f'"{search_term}"')
        
        search_urls = []
        if committee == 'security_council':
            search_urls.append(f"https://www.un.org/securitycouncil/en/documents?search={encoded_params}")
        elif committee == 'general_assembly':
            search_urls.append(f"https://www.un.org/en/ga/documents?search={encoded_params}")
            search_urls.append(f"https://digitallibrary.un.org/search?ln=en&p={encoded_params}&rg=10")
        elif committee == 'economic_social_council':
            search_urls.append(f"https://www.un.org/ecosoc/documents?search={encoded_params}")
        
        resolutions = []
        
        for search_url in search_urls:
            try:
                response = requests.get(search_url, headers=self.headers, timeout=3)
                response.raise_for_status()
                
                soup = BeautifulSoup(response.text, 'lxml')
                
                resolution_links = []
                selectors = [
                    'a[href*="S/RES/"]',
                    'a[href*="a/RES/"]',
                    'h4.search-result-title a',
                    'div.search-result-title a'
                ]
                
                for selector in selectors:
                    found_links = soup.select(selector)
                    if found_links:
                        resolution_links.extend(found_links)
                        break
                
                unique_links = []
                seen_urls = set()
                for link in resolution_links:
                    href = link.get('href')
                    if href and href not in seen_urls:
                        seen_urls.add(href)
                        unique_links.append(link)
                        if len(unique_links) >= max_results:
                            break
                
                for link in unique_links:
                    title = link.text.strip()
                    href = link.get('href')
                    if not href:
                        continue
                    
                    if not href.startswith('http'):
                        href = f"https://www.un.org{href}"
                    
                    year = ResolutionParser.extract_year(title, href)
                    keywords = KeywordExtractor.extract(title)
                    source = ResolutionParser.extract_source(href)
                    
                    resolutions.append({
                        'title': title,
                        'url': href,
                        'content': '',
                        'keywords': keywords,
                        'source': source,
                        'year': year
                    })
                
                if resolutions:
                    return resolutions
                    
            except Exception as e:
                logger.error(f"Error searching {search_url}: {e}")
                continue
        
        return resolutions

class LayeredSearchManager:
    def __init__(self):
        from smart_cache_manager import SmartCacheManager
        from resolution_config_manager import ResolutionConfigManager
        
        self.cache_manager = SmartCacheManager()
        self.config_manager = ResolutionConfigManager()
        self.synonym_mapper = SynonymMapper()
        self.keyword_extractor = KeywordExtractor()
        self.web_searcher = WebSearcher()
    
    def search(self, country: Optional[str] = None, 
              topic: Optional[str] = None,
              max_results: int = 10) -> Dict[str, Any]:
        import time
        start_time = time.time()
        
        country_normalized = self.synonym_mapper.normalize_country(country) if country else None
        topic_normalized = self.synonym_mapper.normalize_topic(topic) if topic else None
        
        l1_results = self.cache_manager.get_l1(country_normalized, topic_normalized)
        if l1_results:
            elapsed = time.time() - start_time
            logger.info(f"L1 Cache HIT: {elapsed:.3f}s, {len(l1_results)} results")
            return {
                'results': l1_results[:max_results],
                'source': 'L1_CACHE',
                'time': elapsed,
                'count': len(l1_results)
            }
        
        l2_results = self.config_manager.search_resolutions(
            country_normalized, 
            topic_normalized,
            max_results
        )
        
        if l2_results:
            self.cache_manager.put_l1(country_normalized, topic_normalized, l2_results)
            self.cache_manager.put_l2(country_normalized, topic_normalized, l2_results)
            
            elapsed = time.time() - start_time
            logger.info(f"L2 Config HIT: {elapsed:.3f}s, {len(l2_results)} results")
            return {
                'results': l2_results[:max_results],
                'source': 'L2_CONFIG',
                'time': elapsed,
                'count': len(l2_results)
            }
        
        l3_results = self._search_live(country_normalized, topic_normalized, max_results)
        
        if l3_results:
            self.cache_manager.put_l1(country_normalized, topic_normalized, l3_results)
            self.cache_manager.put_l2(country_normalized, topic_normalized, l3_results)
            
            elapsed = time.time() - start_time
            logger.info(f"L3 Live HIT: {elapsed:.3f}s, {len(l3_results)} results")
            return {
                'results': l3_results[:max_results],
                'source': 'L3_LIVE',
                'time': elapsed,
                'count': len(l3_results)
            }
        
        elapsed = time.time() - start_time
        hot_resolutions = self.config_manager.get_hot_resolutions(limit=5)
        
        logger.info(f"No results found: {elapsed:.3f}s")
        return {
            'results': hot_resolutions,
            'source': 'FALLBACK',
            'time': elapsed,
            'count': len(hot_resolutions),
            'message': 'No exact matches found. Showing related hot resolutions.'
        }
    
    def _search_live(self, country: Optional[str], 
                   topic: Optional[str],
                   max_results: int) -> List[Dict[str, Any]]:
        committees = ['security_council', 'general_assembly']
        all_results = []
        
        for committee in committees:
            results = self.web_searcher.search_committee(
                committee, country, topic, max_results
            )
            all_results.extend(results)
            
            if len(all_results) >= max_results:
                break
        
        return all_results
    
    def get_cache_stats(self) -> Dict[str, Any]:
        return self.cache_manager.get_cache_stats()
    
    def prewarm_cache(self, top_n: int = 20):
        logger.info("Starting cache prewarming...")
        self.cache_manager.prewarm_cache(self.config_manager, top_n)
        logger.info("Cache prewarming completed")
    
    def clear_cache(self):
        self.cache_manager.clear_all_cache()
    
    def get_hot_queries(self, top_n: int = 10):
        return self.cache_manager.get_hot_queries(top_n)