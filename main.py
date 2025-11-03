from fastapi import FastAPI, Response, status
from typing import Annotated
from docs import tags_metadata
from futboldata import FutbolData
from models import Partido

app = FastAPI(
    title="FootBallWC API",
    version="0.1",
    contact={
        "name": "Eduardo Serrano",
        "url": "https://github.com/Eduu115",
    },
    license_info={
        "name": "Apache 2.0",
        "url": "https://www.apache.org/licenses/LICENSE-2.0.html",
    },
    openapi_tags=tags_metadata
)

# ENDPOINTS - - - - -
# --------------------------------- PARTIDOS -----------------------------------------
# GET
@app.get("/")
def read_root():
    return {"Hola": "En esta ruta no hay nada"}
@app.get("/partidos", tags=["Partidos"])
async def read_partidos(total:int=0, skip:int=0):
    return await FutbolData.get_partidos(total, skip)

@app.get("/todospartidos", tags=["Partidos"])
async def read_todospartidos():
    return await FutbolData.get_allIPartidos()

@app.get("/partidos/{id}", tags=["Partidos"])
async def read_partido(id:int, response:Response):
    if FutbolData.get_partido(id):
        return await FutbolData.get_partido(id)
    else:
        response.status_code = status.HTTP_404_NOT_FOUND
        return None

@app.get("/partidosequipo", tags=["Partidos"], status_code=status.HTTP_200_OK)
async def read_partidoequipo(equipo:str, response:Response):
    if FutbolData.get_partidosEquipo(equipo):
        return await FutbolData.get_partidosEquipo(equipo)
    else:
        status_code = status.HTTP_404_NOT_FOUND
        return None

# POST
@app.post("partidos", tags=["Partidos"], status_code=status.HTTP_201_CREATED)
async def create_partido(partido:Partido, response:Response):
    if partido is None:
        response.status_code=status.HTTP_400_BAD_REQUEST
        return {"Error": "partido nulo, error en la creacion, o parametro/s no valido/s"}
    if FutbolData.get_partido(partido.id):
        response.status_code=status.HTTP_409_CONFLICT
        return {"Error": "partido ya existente"}
    else:
        return await FutbolData.write_partido(partido)