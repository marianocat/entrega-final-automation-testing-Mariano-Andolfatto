import logging
import pathlib
from datetime import datetime

log_dir = pathlib.Path('logs')
log_dir.mkdir(exist_ok=True)

timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')

logger = logging.getLogger('talento_tech')
logger.setLevel(logging.INFO)
logger.propagate = False #para que lo que yo legueo en estos archivos no se propague al legger de pytest y se vea duplicado

# tambien podría dejar el logger hasta aca, y el resto ponerlo dentro de una funcion.
# y en conftest.py despues de verificar config.option.collectonly importo la funcion y la ejecuto.
# el armado del directorio quedaría en la funcion, y tambien saldría inmediatamente de la funcion si ya hubiera un handler.


# el if evita duplicar handlers si se vuelve a configurar este mismo logger (no lo aprovecho)
if not logger.handlers:
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    handler = logging.FileHandler(
        log_dir / f"suite_{timestamp}.log",
        encoding="utf-8",
        delay=True #para que no se cree el archivo hasta que se escriba algo (porque me generaba logs al descubrir los tests)
    )
    handler.setFormatter(logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s %(funcName)s – %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    ))
    logger.addHandler(handler)
