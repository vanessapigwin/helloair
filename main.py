import air
from fastapi import FastAPI, Request

app = air.Air()
api = FastAPI()

# JinjaRenderer makes using Jinja templates a breeze
jinja = air.JinjaRenderer(directory="templates")


@app.get("/")
def index(request: Request):
    return jinja(request, name="home.html")


@api.get("/")
def api_root():
    return {"message": "My Awesome Startup is powered by FastAPI"}


# Mount your API just like before
app.mount("/api", api)
