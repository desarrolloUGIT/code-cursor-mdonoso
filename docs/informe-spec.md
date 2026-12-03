# Informe de validación

## Spec revisada

`docs/specs/cierre-seguro.md` (SPEC-01).

Objetivo: un usuario autenticado puede cerrar una solicitud propia y no puede cambiar solicitudes de otro usuario. El alcance es el detalle y el cierre.

Los identificadores CA-01 a CA-08 de esta spec no son los de `docs/requerimiento.md`.

## Entorno y ejecución

- Python 3.12.10 y Django 5.2.20, entorno `.venv` ya instalado.
- `DJANGO_SECRET_KEY` se definió solo en el proceso de la prueba. No se leyó `.env` ni se muestra su valor.
- Base de pruebas en memoria. No se modificó `db.sqlite3`.

Comando:

```text
.\.venv\Scripts\python.exe manage.py test solicitudes.tests -v 2
```

Resultado observado: 14 pruebas, 11 en ok, 3 fallos. `System check identified no issues (0 silenced).`

Una ejecución anterior marcó CA-07 en fallo porque el cliente de prueba no tenía activa la comprobación CSRF. Esa configuración no ejercita el middleware. Se corrigió la prueba, se volvió a ejecutar el comando y el 403 quedó observado. El resultado de esta sección es el de la segunda ejecución.

## Matriz

| Criterio | Código | Prueba | Estado | Evidencia |
|---|---|---|---|---|
| CA-01 Anónimo al detalle redirige al login | `login_required` en `solicitudes.views.detalle` | `test_ca01_anonimo_detalle_redirige_a_login` | Verificado | ok. Redirección a `/accounts/login/?next=` del detalle. |
| Comportamiento 1, anónimo al cierre | `login_required` en `solicitudes.views.cerrar` | `test_anonimo_cierre_redirige_a_login` | Verificado | ok en GET y POST. El estado de la solicitud propia siguió `abierta`. |
| CA-02 Propietario consulta su detalle | `solicitudes.views.detalle` | `test_ca02_propietario_consulta_detalle` | Verificado | ok. Respuesta 200 y el cuerpo contiene el título propio. |
| CA-03 Detalle ajeno responde 404 | `solicitudes.views.detalle` busca por `pk` sin `solicitudes.selectors.solicitudes_autorizadas` | `test_ca03_detalle_ajeno_devuelve_404` | Incumplido | `AssertionError: 200 != 404`. Ana obtuvo el detalle de la solicitud de Bruno. |
| CA-04 GET al cierre responde 405 y no cambia el estado | `solicitudes.views.cerrar` no restringe el método; asigna `CERRADA`, llama `save` y redirige | `test_ca04_get_cierre_devuelve_405_sin_cambiar_estado` | Incumplido | `AssertionError: 302 != 405`. La aserción del estado no se ejecutó. |
| CA-05 POST propio cierra y redirige | `solicitudes.views.cerrar` | `test_ca05_post_autorizado_cierra_y_redirige` | Verificado | ok. Respuesta 302 y estado `cerrada` al releer la fila. |
| CA-06 POST ajeno responde 404 sin cambiar el estado | `get_object_or_404(solicitudes_autorizadas(...), pk=pk)` en `cerrar` | `test_ca06_post_ajeno_devuelve_404_sin_cambiar_estado` | Verificado | ok. Respuesta 404 y la fila ajena siguió `abierta`. |
| CA-07 POST sin CSRF responde 403 sin cambiar el estado | `django.middleware.csrf.CsrfViewMiddleware` en `config.settings.MIDDLEWARE` | `test_ca07_post_sin_csrf_devuelve_403_sin_cambiar_estado` | Verificado | ok con `Client(enforce_csrf_checks=True)`. Respuesta 403 y estado `abierta`. |
| CA-08 Repetir el cierre deja la solicitud cerrada | `solicitudes.views.cerrar` | `test_ca08_repetir_cierre_permanece_cerrada` | Verificado | ok. Respuesta 302 y la fila siguió `cerrada`. |
| Comportamiento 9: no guardar de nuevo si ya está cerrada | `cerrar` siempre ejecuta `save(update_fields=["estado"])` | `test_ca08_repetir_cierre_no_guarda_de_nuevo` | Incumplido | Se observó `UPDATE "solicitudes_solicitud" SET "estado" = 'cerrada'`. |

## Hallazgos

Confirmado. `detalle` autentica y no autoriza por propietario. CA-03 respondió 200. El comentario del propio código lo señala como defecto docente. Corrección mínima: resolver la solicitud con `solicitudes_autorizadas(request.user)`. Comprobación: la prueba CA-03 debe pasar.

Confirmado. `cerrar` acepta GET y, en ese camino, respondió 302 en lugar de 405. CA-04 incumplido. Corrección mínima: limitar la vista a POST (`require_POST` o equivalente) antes de tocar el estado. Comprobación: la prueba CA-04 debe llegar a la aserción de estado y pasar.

Confirmado. Repetir el cierre de una solicitud ya cerrada vuelve a ejecutar `UPDATE` sobre `solicitudes_solicitud`. El comportamiento 9 queda incumplido. La fila, aun así, permanece cerrada: eso es lo que exige la fila CA-08 de la tabla y esa parte sí pasó. Corrección mínima: no llamar `save` cuando el estado ya es `cerrada`. Comprobación: `test_ca08_repetir_cierre_no_guarda_de_nuevo`.

CA-05, CA-06 y CA-07 se ejecutaron y coinciden con la spec. No se describen como pendientes.

Hipótesis, no medida en la fila: el 302 de CA-04 ocurre en `cerrar` después de `save`. La prueba no leyó el estado porque falló antes. No se afirma que la fila haya cambiado.

## Pendientes

- Ajustar `detalle` y `cerrar` para CA-03, CA-04 y el comportamiento 9. Esta validación no modifica código de aplicación.
- Volver a ejecutar `manage.py test solicitudes.tests` después de ese ajuste. Hoy el comando termina con 3 fallos.
- CA-05 comprueba que hay redirección (302). La spec no fija el destino; no se exigió una URL concreta.
- La spec dice «sin permitor», «auntenticado» y «son volver». No se reescribió.

## Conclusión

De los ocho criterios de la tabla, seis quedaron verificados con la prueba ejecutada: CA-01, CA-02, CA-05, CA-06, CA-07 y CA-08. CA-03 y CA-04 están incumplidos. El comportamiento 9, asociado a repetir el cierre, también está incumplido: la solicitud sigue cerrada, pero se vuelve a guardar. El acceso anónimo al cierre, en GET y en POST, redirige al login y no cambia el estado.
