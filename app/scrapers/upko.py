import httpx
from bs4 import BeautifulSoup
from utils.functions import best_fuzzy_match


class UpkoScraper:
    
    def __init__(self, target: str):
        
        self.target = target
        
        self.__clean_target = self.target.strip()
        self.__search_url = f"https://upko.ir/?s={self.__clean_target}"
        
        self.__time_out = 15.0
             
    async def __search_movie(self) -> str | None:
        
        try:
            
            async with httpx.AsyncClient(timeout=self.__time_out) as session:
                
                search_response = await session.get(self.__search_url)
                
                if search_response.status_code != 200:
                    return None
                
                soup = BeautifulSoup(search_response.content, 'html.parser')
                movies_box = soup.find('div', attrs={'class': 'container after_fe2'})
                movies_finded = movies_box.find_all('div', attrs={'class': 'film_cat film_cat2'})
                
                movies_title_url= {}

                for movie in movies_finded:
                    
                    title = movie.get('data-title', None)
                    url = movie.get('data-link', None)
                    
                    if not title and not url:
                        continue
                    
                    movies_title_url[title] = url
                
                best_movie = best_fuzzy_match(self.target, movies_title_url.keys())
                if not best_movie:
                    return None
                
                self.target = best_movie
                return movies_title_url.get(best_movie, None)
                        
        except Exception as e:
            print('error in __search_movie from UpkoScraper :', e)
            return None
        
    async def extract_movie_url(self) -> dict:
        
        try:
            
            movies = {}
            
            movie_url = await self.__search_movie()
            
            if not movie_url:
                return movies
            
            async with httpx.AsyncClient(timeout=self.__time_out) as session:
                
                get_movie_page = await session.get(movie_url)
                
                if get_movie_page.status_code != 200:
                    return movies
                
                soup = BeautifulSoup(get_movie_page.content, 'html.parser')
                box = soup.find('div', attrs={'class': 'accordion', 'id': 'accordionFlushExample'})
                seasons = box.find_all('div', attrs={'class': 'accordion-item'})
                
                movies = {}
                
                for season_num, seasons in enumerate(seasons, 1):
                    
                    movies[str(season_num)] = {}
                    episodes = seasons.find_all('div', attrs={'class': 'download_item serial-item clearfix'})
                    if not episodes:
                        continue
                    
                    for episod_num, episode in enumerate(episodes, 1):
                        
                        movies[str(season_num)][str(episod_num)] = {}
                        qualitys = episode.find_all('a', attrs={'target': '_blank', 'data-bs-toggle': 'tooltip'})
                        if not qualitys:
                            continue
                        
                        for quality in qualitys:
                            
                            url = quality.get('href', None)
                            if not url:
                                continue
                            
                            quality_text = quality.get_text()
                            if "480p" in quality_text:
                                quality_text = "480p"
                            elif "720p" in quality_text:
                                quality_text = "720p"
                            elif "1080p" in quality_text:
                                quality_text = "1080p"
                            elif "1440p" in quality_text:
                                quality_text = "1440p"
                            elif "2160p " in quality_text:
                                quality_text = "2160p "
                            elif "4320p " in quality_text:
                                quality_text = "4320p "
                            elif "پخش آنلاین" in quality_text:
                                continue
                            else:
                                quality_text = "720p"
                            
                            movies[str(season_num)][str(episod_num)][quality_text] = url

            return movies

        except Exception as e:
            print('error in extract_movie_url from UpkoScraper :', e)
            return movies
