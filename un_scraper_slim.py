import requests
from bs4 import BeautifulSoup
import re

class UNScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }
    
    def _extract_keywords(self, title):
        if not title:
            return []
        
        stop_words = set([
            "a", "an", "the", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with", "by",
            "about", "against", "between", "into", "through", "during", "before", "after", "above", "below",
            "from", "up", "down", "out", "off", "over", "under", "again", "further", "then", "once",
            "here", "there", "when", "where", "why", "how", "all", "any", "both", "each", "few",
            "more", "most", "other", "some", "such", "no", "nor", "not", "only", "own", "same",
            "so", "than", "too", "very", "can", "will", "just", "don", "should", "now", "resolution",
            "regarding", "concerning", "about", "on", "for", "of", "in", "to", "with", "by", "at"
        ])
        
        words = re.findall(r'\b[a-zA-Z]+\b', title.lower())
        keywords = list(set(word for word in words if len(word) > 2 and word not in stop_words))
        
        return keywords
    
    def _is_relevant(self, resolution, country, topic):
        if not (country or topic):
            return True
        
        title_lower = resolution['title'].lower()
        keywords = resolution.get('keywords', [])
        keywords_lower = ' '.join(keywords).lower()
        country_lower = country.lower() if country else ""
        topic_lower = topic.lower() if topic else ""
        
        country_synonyms = {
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
            "niger": ["niger", "nigerien", "republic of niger"],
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
        
        has_country = False
        if country_lower:
            synonyms = country_synonyms.get(country_lower, [country_lower])
            for synonym in synonyms:
                if synonym in title_lower:
                    has_country = True
                    break
                if synonym in keywords_lower:
                    has_country = True
                    break
        
        has_topic = False
        if topic_lower:
            if topic_lower in title_lower:
                has_topic = True
            elif topic_lower in keywords_lower:
                has_topic = True
            elif len(topic_lower.split()) > 1:
                topic_words = set(topic_lower.split())
                title_words = set(title_lower.split())
                if topic_words.issubset(title_words):
                    has_topic = True
        
        if country and topic:
            return has_country or has_topic
        elif country:
            return has_country
        else:
            return has_topic
    
    def _extract_year(self, title, url):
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
    
    def _search_committee(self, committee, country, topic):
        import urllib.parse
        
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
                        if len(unique_links) >= 10:
                            break
                
                for link in unique_links:
                    title = link.text.strip()
                    href = link.get('href')
                    if not href:
                        continue
                    
                    if not href.startswith('http'):
                        href = f"https://www.un.org{href}"
                    
                    year = self._extract_year(title, href)
                    keywords = self._extract_keywords(title)
                    
                    source = 'Security Council' if 'securitycouncil' in href else 'General Assembly'
                    if 'ecosoc' in href:
                        source = 'Economic and Social Council'
                    
                    resolutions.append({
                        'title': title,
                        'url': href,
                        'content': '',
                        'keywords': keywords,
                        'source': source,
                        'year': year
                    })
                
                relevant_resolutions = [res for res in resolutions if self._is_relevant(res, country, topic)]
                if relevant_resolutions:
                    return relevant_resolutions
                    
            except Exception as e:
                continue
        
        return resolutions
    
    def get_security_council_resolutions(self, country, topic):
        return self._search_committee('security_council', country, topic)
    
    def get_general_assembly_resolutions(self, country, topic):
        return self._search_committee('general_assembly', country, topic)
    
    def get_economic_social_council_resolutions(self, country, topic):
        return self._search_committee('economic_social_council', country, topic)