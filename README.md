# Cliente API JSONPlaceholder (Consola Python)

Aplicación de consola en Python organizada en capas (`auxiliares`, `negocio` y `presentacion`) para consultar y gestionar recursos desde la API pública de [JSONPlaceholder](https://jsonplaceholder.typicode.com/).

## Módulos disponibles
A través del menú principal (`menu_api.py`) se accede a los siguientes módulos con operaciones CRUD y salida formateada mediante `PrettyTable`:

- **todos**
- **posts**
- **comments**
- **albums**
- **photos**
- **users** (incluye manejo de campos anidados como `address` y `company`)

## Estructura del proyecto

```text
.
├── auxiliares/
│   ├── menus.py
│   └── urls.py
├── negocio/
│   ├── negocio_albums.py
│   ├── negocio_comments.py
│   ├── negocio_photos.py
│   ├── negocio_posts.py
│   ├── negocio_todos.py
│   └── negocio_users.py
├── presentacion/
│   ├── menu_api.py
│   ├── presentacion_album.py
│   ├── presentacion_comments.py
│   ├── presentacion_photos.py
│   ├── presentacion_posts.py
│   ├── presentacion_todos.py
│   └── presentacion_users.py
└── main.py
