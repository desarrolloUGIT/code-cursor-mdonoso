# SPEC-01: cierre seguro de solicitudes

## Objetivo

Permitir que un usuario autenticado cierre una solicitud propia, sin permitor cambios sobre solicitudes de otros usuarios.

## Alcance

Esta especificación cubre el detalle y cierre de solicitudes.

## Comportamiento esperado

1. Un usuario anónimo debe autenticarse antes de acceder al detalle o al cierre.
2. Un usuario autenticado solo puede consultar el detalle de solicitudes que le pertenecen.
3. Una solicitud ajena devuelve 404.
4. El cierre solo acepta peticiones POST.
5. Una petición GET al cierre realizada por un usuario auntenticado devuelve 405 y no modifica el estado.
6. Un POST autorizado cambia el estado a cerrada y persiste el cambio.
7. Un POST sobre una solicitud ajena devuelve 404 y no modifica su estado.
8. Un POST sin CSRF válido debe rechazarse.
9. Repetir el cierre mantiene la solicitud cerrada son volver a guardar el estado innecesariamente.

## Criterios de aceptación

| ID | Escenario | Resultado esperado |
|---|---|---|
| CA-01 | Anónimo accede al detalle | Redirección al login |
| CA-02 | Propietario consulta el detalle | Respuesta 200 |
| CA-03 | Usuario consulta detalle ajeno | Respuesta 404 |
| CA-04 | Propietario intenta cerrar por GET | Respuesta 405, estado sin cambios |
| CA-05 | Propietario cierra por POST válido | Estado cerrada y redirección |
| CA-06 | Usuario intenta cerrar solicitud ajena | Respuesta 404, estado sin cambios |
| CA-07 | POST sin CSRF válido | Respuesta 403, estado sin cambios |
| CA-08 | Repetir cierre autorizado | Permanece cerrada |

## Fuera de alcance

- Reabrir solicitudes
- Notificaciones por correo
- Permisos especiales para administradores
- Cambios de modelos
- Despliegue en producción

## Evidencias requeridas

- Archivo y función responsables
- Prueba relacionada con cada criterio
- Comando ejecutado y resultado
- Comprobaciones pendientes identificadas
