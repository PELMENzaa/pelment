from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from pathlib import Path

templates = Jinja2Templates(directory=Path(__file__).parent.parent / "templates")

def init_server() -> FastAPI:
    app = FastAPI()
    
    @app.get("/")
    async def index(request: Request):
        return templates.TemplateResponse(
            request=request, 
            name="index.html",
        )

    @app.get("/no-quit")
    async def no_quit(request: Request):
        return templates.TemplateResponse(
            request=request, 
            name="no_quit.html",
        )

    @app.get("/play-roblox")
    async def play_roblox(request: Request):
        return templates.TemplateResponse(
            request=request, 
            name="play_roblox.html",
        )

    @app.get("/learn-english")
    async def learn_english(request: Request):  
        return templates.TemplateResponse(
            request=request, 
            name="learn_english.html",
        )

    @app.get("/learn-english-no-quit")
    async def learn_english_no_quit(request: Request):  
        return templates.TemplateResponse(
            request=request, 
            name="learn_english_no_quit.html",
        )

    @app.get("/age-asking")
    async def age_asking(request: Request):  
        return templates.TemplateResponse(
            request=request, 
            name="age_asking.html",
        )

    @app.get("/go-play-roblox")
    async def go_play_roblox(request: Request, age: int):
        return templates.TemplateResponse(
                    request=request, 
                    name="go_play_roblox.html",
                    context={"age": age}
                )
    
    return app