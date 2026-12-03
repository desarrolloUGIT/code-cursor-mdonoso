# Contrato del laboratorio

Datos ficticios. Solo ejecutar el inicio vulnerable en 127.0.0.1.

| ID | Criterio |
|---|---|
| CA-01 | Un anónimo debe autenticarse para acceder a listado, detalle o cierre. |
| CA-02 | El listado solo muestra solicitudes del usuario y pagina de 10 en 10. |
| CA-03 | Estado y fechas son opcionales; se validan exclusivamente en el formulario. |
| CA-04 | Desde <= hasta; fechas inclusivas; filtros combinados con AND. |
| CA-05 | Filtros inválidos muestran errores y ningún resultado. |
| CA-06 | No se puede ver ni cerrar una solicitud de otro propietario (404). |
| CA-07 | GET no cambia estado; un cierre solo acepta POST. |
| CA-08 | Un POST sin token CSRF válido es rechazado. |
| CA-09 | Un cierre autorizado persiste; repetirlo no genera cambios adicionales. |
| CA-10 | Entradas de descripción se muestran escapadas; no se ejecutan como HTML. |
| CA-11 | La paginación conserva filtros y reemplaza page sin duplicarlo. |
| CA-12 | La clave de Django procede del entorno; el repositorio no incluye claves locales. |

Matriz: crear docs/matriz.md con criterio, prueba, resultado real y pendiente.
No confundir comprobaciones locales con autorización para desplegar en producción.
