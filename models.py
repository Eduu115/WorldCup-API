from pydantic import BaseModel

class Partido(BaseModel):

    anyo:int
    fase: str|None = None # opcional
    equipolocal: str
    goleslocales: int|None = None # opcional
    golesvisitante: int|None = None # opcional
    equipovisitante: str
    estaequipoanfitrion: int|None = None  # opcional