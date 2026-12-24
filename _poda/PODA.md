# Poda de duplicados exactos — rama `poda-duplicados-2026-12-24`

Autor: Andrés Germán García (`Germán García, Andrés`).
Fecha: 24 de diciembre de 2026. Rama creada desde `main`
(`18bc9d7d27c7cfed1eec6e329d154500f468d1a6`). `main` no se toca en esta poda.

## Auditoría: local y remota no coinciden, manda la remota

- Auditoría local previa: 2,002 archivos, 787 contenidos únicos SHA-256,
  408 grupos duplicados, 1,215 copias extra
  (`MANIFEST_SHA256_canonico.txt`, copia local podada).
- Árbol remoto real de esta rama al auditar: **2,008 archivos, 834 contenidos
  únicos (blob Git), 384 grupos duplicados, 1,174 copias extra**. Hay 6
  archivos remotos que no están en la copia local auditada (p. ej.
  `CITATION.cff`, `catalogo/autoria_pdf.csv`, `Educacion/SEP-IA-Demo-Piloto/`)
  y la normalización de autoría en PDF cambió contenidos: 90 rutas de la
  lista local de borrado ya no eran duplicadas seguras en el remoto.
- Por eso la poda aplicable es la recalculada sobre el árbol remoto:
  conservar 834 rutas (`CONSERVAR_canonico_remoto.txt`, con blob SHA) y
  eliminar 1,174 (`ELIMINAR_duplicados_exactos.txt`). Las 787 rutas canónicas
  locales se conservan todas; se conservan además 47 contenidos únicos que
  solo existen en el remoto.

## Regla

- Solo duplicados **exactos** (mismo blob): una copia canónica por contenido,
  prefiriendo la ruta del manifiesto local, sin `(1)`, con menos segmentos
  `_contenido` y menor profundidad.
- Versiones cercanas, corregidas o anteriores **no** son duplicados exactos y
  se conservan. Ningún contenido único se pierde.

## Anidaciones profundas

Profundidad máxima: 10 componentes de ruta antes y después de podar (la poda
quita copias, no aplana). Quedan 71 archivos canónicos con 7 o más
componentes y 85 rutas con dos o más segmentos `_contenido`, concentradas en
`Fisica_Astronomia_Cuantica_Relativista/Evidencia_auditoria_HRG_evaporacion_residuo_2026-10-18_contenido/`
(80 de 85): paquetes extraídos anidados. Esos archivos únicos **no se mueven**
en esta poda, porque moverlos rompería referencias internas y procedencia;
quedan documentados aquí y localizables por `CONSERVAR_canonico_remoto.txt`.
Aplanarlos exige una decisión aparte, paquete por paquete.

## Estado

Ver el historial de commits de esta rama. Esta carpeta deja manifiesto, lista
exacta de conservación y de borrado y la regla, para completar o auditar la
poda sin reauditar.
