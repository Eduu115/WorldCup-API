# ⚽ FootBallWC API

API REST desarrollada con FastAPI que proporciona acceso completo a datos históricos de los Mundiales de Fútbol hasta 2018, incluyendo todos los partidos, resultados y fases de cada torneo.

## 📋 Descripción

Esta API permite consultar, crear, actualizar y eliminar información sobre partidos de Copas del Mundo. Ideal para desarrolladores que necesiten integrar datos históricos de mundiales en sus aplicaciones, análisis estadísticos o proyectos educativos.

## 🚀 Características

- ✅ Datos completos de Mundiales hasta 2018
- ✅ Información detallada de todos los partidos y sus resultados
- ✅ Consulta por equipos específicos
- ✅ Operaciones CRUD completas
- ✅ Documentación interactiva automática con Swagger UI
- ✅ Validación de datos con Pydantic
- ✅ Respuestas con códigos de estado HTTP apropiados

## 🛠️ Tecnologías

- **Python 3.x**
- **FastAPI** - Framework web moderno y rápido
- **Uvicorn** - Servidor ASGI de alto rendimiento
- **Pydantic** - Validación de datos

## 📦 Instalación

1. **Clonar el repositorio**
```bash
git clone https://github.com/Eduu115/WorldCup-API.git
cd WorldCup-API
```

2. **Crear un entorno virtual**
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

## ▶️ Uso

**Iniciar el servidor:**
```bash
uvicorn main:app --reload
```

El servidor estará disponible en `http://localhost:8000`

**Documentación interactiva:**
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 📚 Endpoints

### Partidos

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/` | Ruta raíz |
| `GET` | `/partidos?skip={n}&total={n}` | Obtener partidos con paginación |
| `GET` | `/todospartidos` | Obtener todos los partidos |
| `GET` | `/partidos/{id}` | Obtener un partido específico por ID |
| `GET` | `/partidosequipo?equipo={nombre}` | Obtener partidos de un equipo específico |
| `POST` | `/partidos` | Crear un nuevo partido |
| `PUT` | `/partidos/{id}` | Actualizar un partido existente |
| `DELETE` | `/partidos/{id}` | Eliminar un partido |

### Ejemplos de uso

**Obtener todos los partidos:**
```bash
curl http://localhost:8000/todospartidos
```

**Obtener partidos con paginación:**
```bash
curl http://localhost:8000/partidos?skip=0&total=10
```

**Obtener partidos de un equipo (en inglés):**
```bash
curl http://localhost:8000/partidosequipo?equipo=Brazil
```

**Obtener un partido específico:**
```bash
curl http://localhost:8000/partidos/1
```

**Crear un nuevo partido:**
```bash
curl -X POST http://localhost:8000/partidos \
  -H "Content-Type: application/json" \
  -d '{"campo": "valor", ...}'
```

## 📝 Modelo de Datos

La API utiliza el modelo `Partido` para validar los datos. Consulta el archivo `models.py` para ver la estructura completa.

## ⚠️ Notas Importantes

- Los nombres de equipos deben estar en **inglés** (ej: "Brazil", "Germany", "Argentina")
- La API cubre datos históricos hasta el Mundial de **2018**
- Todos los endpoints devuelven respuestas en formato JSON

## 📄 Códigos de Estado HTTP

- `200 OK` - Solicitud exitosa
- `201 Created` - Recurso creado exitosamente
- `204 No Content` - Eliminación exitosa
- `400 Bad Request` - Datos inválidos
- `404 Not Found` - Recurso no encontrado

## 👤 Autor

**Eduardo Serrano**
- GitHub: [@Eduu115](https://github.com/Eduu115)

## 📄 Licencia

Este proyecto está bajo la Licencia Apache 2.0 - ver el archivo [LICENSE](https://www.apache.org/licenses/LICENSE-2.0.html) para más detalles.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Haz fork del proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📞 Soporte

Si encuentras algún problema o tienes sugerencias, por favor abre un [issue](https://github.com/Eduu115/WorldCup-API/issues) en GitHub.

---

⭐ Si este proyecto te resulta útil, considera darle una estrella en GitHub!
