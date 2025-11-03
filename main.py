from fastapi import FastAPI, Response, status
from docs import tags_metadata
from futboldata import FutbolData
from models import Partido

partidos = FutbolData()

app = FastAPI(
    title="FootBallWC API",
    version="1.0.0",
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
async def read_partidos(total:int,skip:int):
    return await partidos.get_partidos( skip, total)

@app.get("/todospartidos", tags=["Partidos"])
async def read_todospartidos():
    return await partidos.get_allIPartidos()

@app.get("/partidos/{id}", tags=["Partidos"])
async def read_partido(id:int, response:Response):

    partido = await partidos.get_partido(id)

    if partido != []:
        return partido
    else:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {"Error": "Partido no existe"}

# El equipo debe estar en ingles por que el json con los partidos esta en ingles
@app.get("/partidosequipo", tags=["Partidos"], status_code=status.HTTP_200_OK)
async def read_partidoequipo(equipo:str, response:Response):
    partido = await  partidos.get_partidosEquipo(equipo)
    if partido:
        return partido
    else:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {"Error": "Partido no existe"}

# POST
@app.post("/partidos", tags=["Partidos"], status_code=status.HTTP_201_CREATED)
async def create_partido(partido:Partido, response:Response):
    if partido is None:
        response.status_code=status.HTTP_400_BAD_REQUEST
        return {"Error": "partido nulo, error en la creacion, o parametro/s no valido/s"}
    else:
        return await partidos.write_partido(partido)

# PUT
@app.put("/partidos/{id}", tags=["Partidos"], status_code=status.HTTP_200_OK)
async def update_partido(id:int, partido:Partido, response:Response):
    if partido == []:
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"Error": "Datos de actualizacion no validos"}
    else:
        if await partidos.get_partido(id) == []:
            # datos de partido introducidos bien pero el partido a actualizar no existe por la id
            response.status_code=status.HTTP_404_NOT_FOUND
            return {"Error": "Partido a actualizar no existe, comprueba la ID introducida"}
        else:
            return await partidos.update_partido(id, partido)

# DELETE
@app.delete("/partidos/{id}", tags=["Partidos"], status_code=status.HTTP_204_NO_CONTENT)
async def delete_partido(id:int, response:Response):
    if partidos.get_partido(id) == []:
        response.status_code=status.HTTP_404_NOT_FOUND
        return {"Error": "Partido a eliminar no existente"}
    else:
        return await partidos.delete_partido(id)