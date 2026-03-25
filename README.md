# Sistema de Hospedaje

Proyecto web desarrollado con Django y Django REST Framework para la gestión básica de un sistema de hospedaje. Permite administrar habitaciones, huéspedes, reservas y pagos mediante una interfaz web conectada a una API REST protegida con token.

## Funcionalidades

- Registro e inicio de sesión de usuarios
- Autenticación con token
- Gestión de habitaciones
- Gestión de huéspedes
- Gestión de reservas
- Gestión de pagos
- Validación de solapamiento de reservas
- Interfaz web conectada a la API mediante `fetch`

## Tecnologías usadas

- Python
- Django
- Django REST Framework
- PostgreSQL
- HTML
- Bootstrap
- JavaScript

## Estructura general

- `hospedaje/`: aplicación principal
- `serializers.py`: serialización y validación de datos
- `views.py`: endpoints de la API
- `frontend_views.py`: vistas que renderizan las plantillas HTML
- `templates/`: interfaz del sistema
- `sistema_hospedaje/settings.py`: configuración del proyecto

## Instalación

1. Clonar el repositorio.
2. Crear y activar un entorno virtual.
3. Instalar dependencias con:

```bash
pip install -r requirements.txt
```

4. Configurar las variables de entorno en el archivo `.env`.
5. Ejecutar migraciones:

```bash
python manage.py migrate
```

6. Iniciar el servidor:

```bash
python manage.py runserver
```

## Variables de entorno

Este proyecto usa un archivo `.env` para la configuración de la base de datos:

- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`
- `DB_PORT`

## Uso de la API

Para iniciar sesión y obtener el token:

```http
POST /api/login/
```

Enviar en el cuerpo:

```json
{
  "username": "tu_usuario",
  "password": "tu_clave"
}
```

Respuesta esperada:

```json
{
  "token": "token_del_usuario",
  "user_id": 1,
  "username": "tu_usuario",
  "email": "correo@ejemplo.com"
}
```

Luego ese token debe enviarse en los endpoints protegidos usando el encabezado:

```http
Authorization: Token token_del_usuario
```

## Notas

- La API responde en formato JSON.
- Los endpoints protegidos devuelven `401 Unauthorized` cuando no se envía token.
- El frontend consume la API usando JavaScript.

## Autor

Proyecto académico de sistema de hospedaje desarrollado como práctica de gestión de reservas y consumo de API con Django.
