from fastapi import APIRouter, Request, status
from fastapi.responses import HTMLResponse
from utils.dependencies import templates
from scrapers.upko import UpkoScraper
from scrapers.lookapo import LookApo

router = APIRouter()


@router.get('/movie/{name}', response_class=HTMLResponse)
async def find_movie(request: Request, name: str):
    
    if movie_find := await LookApo(target=name).movie_urls():

        return templates.TemplateResponse(
            request=request, name="movie_finded.html", context={'movie_name': name.capitalize(), 'seasons': movie_find}, status_code=status.HTTP_200_OK,
        )
    
    elif movie_find := await UpkoScraper(target=name).extract_movie_url():

        return templates.TemplateResponse(
            request=request, name="movie_finded.html", context={'movie_name': name.capitalize(), 'seasons': movie_find}, status_code=status.HTTP_200_OK,
        )
    
    else:
    
        return templates.TemplateResponse(
            request=request, name="404.html", status_code=status.HTTP_404_NOT_FOUND,
        )
    