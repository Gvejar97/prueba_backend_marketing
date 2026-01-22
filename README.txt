# Evaluación Unidad 2 - Gestión de Campañas (Caso 4)

Este proyecto desarrolla una solución para una agencia de marketing utilizando Django, permitiendo la gestión de campañas, acciones y tareas con acceso restringido por usuario.

## Usuarios de Prueba
Se han configurado los siguientes accesos para la corrección:

- **Administrador:** usuario `admin` | clave `Superclave123_`
- **Participante 1 (Con campaña):** usuario `Gabriel` | clave `Superclave124*`
- **Participante 2 (Sin campaña):** usuario `pedro` | clave `superclave321_`

*Nota: El usuario 'pedro' permite verificar que el sistema restringe la vista de datos si el participante no está asignado a la campaña.*

## Especificaciones Técnicas
- **Variables de Entorno:** Se incluye archivo `.env` para la configuración de la SECRET_KEY.
- **Base de Datos:** Se entrega archivo `db.sqlite3` con datos cargados.
- **Frontend:** Uso de Bootstrap para el diseño de plantillas.

## Instrucciones de Instalación
1. Clonar repositorio.
2. Instalar dependencias: `pip install -r requirements.txt`.
3. Ejecutar: `python manage.py runserver`.

## Base de Datos
Este proyecto utiliza **MySQL**. Para facilitar la corrección, se incluye el archivo `datos_prueba.json` con toda la información cargada (usuarios y campañas).

Para cargar los datos en una base de datos nueva, ejecute:
`python manage.py loaddata datos_prueba.json`