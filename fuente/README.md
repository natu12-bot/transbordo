# Código fuente de Transbordo

- `content.py` a `content4.py`: lecciones, preguntas y retos
- `tpl.html`: interfaz y simuladores
- `build.py`: ejecuta cada ejemplo, calcula los resultados esperados y arma la app
- `pruebas.py`: recorre lecciones, exámenes y retos en un navegador

Para reconstruir se necesitan Python 3.13, Node y las dependencias de `package.json`:

    npm install
    python3 icon.py
    python3 build.py

El resultado queda en `pwa/`. Copia su contenido a la raíz del repositorio y cambia `VERSION` en `sw.js`.
