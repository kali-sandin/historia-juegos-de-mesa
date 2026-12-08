# Historia de los juegos de mesa

Línea de tiempo interactiva y mapa con la evolución de juegos de mesa, cartas y familias de juegos.

Sitio original: <https://spaceballsvr.com/juegos/juegos.html>.

## Uso

Web estática, sin servidor de aplicaciones ni base de datos. Desde esta carpeta:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Abrir <http://127.0.0.1:8000/>.

- `index.html`: interfaz, estilos e interacción.
- `juegos.csv`: contenido y relaciones de la cronología.
- `img/` y `favicon.png`: recursos visuales.
- `scripts/check.py`: comprueba CSV, recursos y sintaxis JavaScript (Python 3 y Node.js).

Los 85 archivos web importados se han comparado por SHA-256 con el sitio publicado y coinciden byte a byte (8 de diciembre de 2026), incluidos HTML, CSV y todos los recursos. El HTML se renombró a `index.html` para servirlo como página de inicio; su contenido y los demás recursos se conservan sin modificaciones. Los borradores de edición XCF y la copia antigua del CSV no forman parte del paquete web.

## Comprobación

```sh
python3 scripts/check.py
```

No se incluyen credenciales, configuraciones de servidor ni datos de usuarios. Las imágenes y referencias de juegos pueden tener titulares y licencias propios; no se atribuye una licencia libre general a estos materiales.
