import httpx
from bs4 import BeautifulSoup
from utils.functions import best_fuzzy_match

class LookApo:


    def __init__(self, target: str):

        self.__username = ""
        self.__password = ""
        self.__token = None
        self.__authorization = None

        self.__clean_target = target.strip()
        self.__time_out = 15.0
        self.__headers = {

        }


    async def __search_movie(self) -> str | None:

        try:

            url = f"https://www.lookapo.fun/api/app/explore/search?search={self.__clean_target}&page=1&type=0&property=&rating_system=0&release_status=0&order=0&sort=desc"

            async with httpx.AsyncClient(follow_redirects=True, timeout=self.__time_out) as session:

                search_response = await session.get(url=url)

                if search_response.status_code != 200:
                    return None
                
                response_data = search_response.json()
                response_data = response_data.get('data', None)

                if not response_data:
                    return None
                
                best_choose = None
                movie_id_and_title = []

                for data in response_data:

                    movie_id = data.get('id', None)
                    title = data.get('title_english', None)

                    if movie_id and title:
                
                        movie_id_and_title.append((movie_id, title))
                    
                if not movie_id_and_title:
                    return None
                
                best_title = best_fuzzy_match(self.__clean_target, list(map(lambda data: data[1], movie_id_and_title)))

                for movie_id, title in movie_id_and_title:
                    if title == best_title:
                        best_choose = movie_id
                        break

                return f"https://www.lookapo.fun/api/app/titles/{best_choose}" if best_choose else None
    
        except:
            return None

    async def __get_token(self) -> str | None:
        
        try:
            
            payload = {
                'username': self.__username,
                'password': self.__password
            }
            
            url = "https://www.lookapo.fun/api/app/account/signin"

            self.__token = None
            self.__authorization = None

            async with httpx.AsyncClient() as session:

                get_token_response = await session.post(
                    url=url,
                    data=payload,
                )

                if get_token_response.status_code != 200:
                    return None
                
                response_data = get_token_response.json()
                response_data = response_data.get('data', None)

                if not response_data:
                    self.__token = None
                    return None
                
                auth = response_data.get('auth', None)
                token = response_data.get('token', None)
                user_id = response_data.get('user_id', None)

                if auth and token and user_id:
                    self.__token = token
                    self.__authorization = user_id

                    self.__headers["Token"] = token
                    self.__headers["Authorization"] = user_id

                    return self.__token
                
                return None

        except:
            return None

    async def movie_urls(self) -> dict:
    
        try:
            
            movie = {}            
            movie_url = await self.__search_movie()
            
            if not movie_url:
                return movie
                        
            async with httpx.AsyncClient(follow_redirects=True, timeout=self.__time_out) as session:

                for i in range(3):

                    
                    get_token = await self.__get_token()
                    if not get_token:
                        continue

                    headers = {
                        "Token": self.__token,
                        "Authorization": self.__authorization
                    }

                    get_movie_info = await session.get(movie_url, headers=headers)

                    if get_movie_info.status_code != 200:
                        return movie
                    
                    response_data = get_movie_info.json()
                    response_data = response_data.get('links', None)

                    if not response_data or not isinstance(response_data, list):
                        return movie

                    for data in response_data:

                        try:
                            
                            movie_season_number = data.get('season_number', None)
                            movie_episod_numper = data.get('episode_number', None)
                            movie_quality = data.get('quality', None)
                            movie_download_link = data.get('download_link', None)

                            if movie_quality and movie_download_link:

                                movie_season_number = str(movie_season_number) if movie_season_number else "1"
                                movie_episod_numper = str(movie_episod_numper) if movie_episod_numper else "1"
                                movie_quality = str(movie_quality)
                                movie_download_link = str(movie_download_link)
                                
                                movie[movie_season_number] = movie.get(movie_season_number, {})
                                movie[movie_season_number][movie_episod_numper] = movie[movie_season_number].get(movie_episod_numper, {})
                                movie[movie_season_number][movie_episod_numper][movie_quality] = movie[movie_season_number][movie_episod_numper].get(movie_quality, {})
                                movie[movie_season_number][movie_episod_numper][movie_quality] = movie_download_link
                                                     
                        except Exception as e:
                            print(e)
                            pass
                    
                    return movie

        except Exception as e:
            print(e)
            return {}
