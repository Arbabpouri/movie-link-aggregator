from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from utils.dependencies import templates


router = APIRouter()


@router.get('/movie/{name}', response_class=HTMLResponse)
async def find_movie(request: Request, name: str):
    
    print(name.lower())
    a = ['breaking bad']
    
    if name not in a:
        template = "404.html"
    else:
        template = "movie_finded.html"
    
    
    return templates.TemplateResponse(
        request=request, name=template, context={"movie_name": name}
    )
