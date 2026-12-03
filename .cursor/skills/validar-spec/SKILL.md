---
name: validar-spec
description: Comprueba una especificación contra código y pruebas y genera un informe de evidencias.
---

# Validar una especificación

## Objetivo

Comprobar una spec indicada por el usuario y documentar qué criterios tienen evidencia y cuáles quedan pendientes.

## Entrada

Ruta del archivo de especificación.

Si el usuario no la proporciona, solicitarla. No elegir una spec por suposición.

## Procedimiento

1. Leer la spec e identificar sus criterios de aceptación.
2. Localizar el código relacionado con cada criterio.
3. Localizar las pruebas existentes.
4. Antes de ejecutar, identificar el entorno y el comando de pruebas del proyecto.
5. Ejecutar las pruebas pertinentes si el entorno está preparado y los permisos disponibles lo permiten.
6. Si falta configuración, informar el bloqueo. No instalar dependencias ni cambiar configuración por iniciativa propia.
7. Comparar los resultados con los criterios.
8. Crear o actualizar docs/informe-spec.md.

## Clasificación

Para cada criterio utilizar:

- Verificado: existe evidencia suficiente y la comprobación correspondiente se ejecutó correctamente.
- Parcial: hay evidencia, pero no cubre todo el criterio.
- Incumplido: una comprobación demuestra una contradicción.
- Pendiente: no existe evidencia suficiente o no pudo comprobarse.

Encontrar una función no basta para marcar un criterio como verificado.

## Restricciones

- No modificar código de aplicación.
- No modificar pruebas.
- No cambiar la spec para hacerla coincidir con el código.
- No leer ni mostrar secretos.
- No modificar bases de datos de desarrollo.
- Las pruebas deben utilizar el mecanismo de base de datos de pruebas.
- No realizar commits, push, publicaciones ni despliegues.
- No afirmar resultados que no se hayan observado.

## Formato del informe

# Informe de validación

## Spec revisada

Ruta y objetivo.

## Entorno y ejecución

Comandos ejecutados, resultados y bloqueos.

## Matriz

Criterio, código relacionado, prueba, estado y evidencia.

## Hallazgos

Problemas confirmados y comprobaciones propuestas.

## Pendientes

Qué falta para completar la validación.

## Conclusión

Resumen limitado al alcance realmente comprobado.
