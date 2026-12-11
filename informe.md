# Informe — Barras y pastel: reporte para gerencia (Práctica 4a-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 10/12/2026

## Resumen ejecutivo

Se compararon las 5 sucursales y las 2 regiones de RetailAndina de dos formas: por días de venta registrados (280 días, 28/09 al 22/11/2026) y por volumen en dólares (USD 514 576). Sierra tiene 60 % de los días, pero solo 51.8 % de las ventas. Costa, con 2 sucursales, vende USD 2 212 por día, un 39 % más que Sierra (USD 1 588). El reporte permite a gerencia priorizar la inversión en Costa y revisar el rendimiento de Cuenca y Quito Sur.

## 1. Tablas de frecuencia

### Por región

| Región | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Sierra | 168 | 0.600 |
| Costa | 112 | 0.400 |
| **Total** | 280 | 1.000 |

### Por sucursal

| Sucursal | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Cuenca (Sierra) | 56 | 0.200 |
| Guayaquil Centro (Costa) | 56 | 0.200 |
| Guayaquil Norte (Costa) | 56 | 0.200 |
| Quito Norte (Sierra) | 56 | 0.200 |
| Quito Sur (Sierra) | 56 | 0.200 |
| **Total** | 280 | 1.000 |

Verificación: las frecuencias absolutas suman 168 + 112 = 280 por región y 5 × 56 = 280 por sucursal. Las relativas suman 0.6 + 0.4 = 1.0 y 5 × 0.2 = 1.0. Los scripts de Python y R lo comprueban.

Qué mide y qué no mide: la frecuencia de días cuenta cuántos días de venta registró cada categoría dentro del total de 280 días. Cada sucursal tiene 56 días (8 semanas × 7 días). Sierra suma más días solo porque tiene 3 sucursales y Costa 2. La frecuencia no mide cuánto se vendió: no dice nada de los dólares ni del rendimiento de cada región o sucursal.

## 2. Barras de días

### Días por región

![Días de venta por región](figuras/barras_dias_region.png)

Sierra tiene 168 días registrados y Costa 112, es decir, el 60 % y el 40 % de los 280 días. La diferencia viene del número de sucursales, no de las ventas. Reglas aplicadas: el título dice qué se muestra, el eje Y lleva la unidad ("Días registrados") y la escala arranca en cero (0–200), así la altura de las barras es proporcional al conteo.

### Días por sucursal

![Días de venta por sucursal](figuras/barras_dias_sucursal.png)

Las cinco barras tienen la misma longitud: cada sucursal registra 56 días (20 % de 280). El dato importante es que la muestra está balanceada, así que las diferencias de volumen entre sucursales no se deben a que unas tengan más días que otras. Las barras son horizontales para leer bien los nombres largos, el eje X dice "Días registrados" y la escala va de 0 a 60.

## 3. Días vs. volumen

Completa la tabla:

| Región | Días | % días | Ventas (USD) | % volumen | Venta media por día |
|---|---:|---:|---:|---:|---:|
| Sierra | 168 | 60.0 % | 266 792 | 51.8 % | 1 588.05 |
| Costa | 112 | 40.0 % | 247 784 | 48.2 % | 2 212.36 |
| **Total** | 280 | 100 % | 514 576 | 100 % | 1 837.77 |

Sierra tiene más días (168, el 60 % de los 280 días), pero Costa vende más por día: USD 2 212 frente a USD 1 588, unos USD 624 más por cada día registrado (+39 %). No coincide porque Sierra suma más días gracias a que tiene 3 sucursales contra 2 de Costa: tiene más "presencia", no tiendas más productivas. En dólares totales Sierra apenas supera a Costa (51.8 % contra 48.2 %). Contar días mide cobertura; dividir dólares entre días mide rendimiento.

## 4. Barras de volumen

### Volumen por región

![Ventas por región](figuras/barras_volumen_region.png)

En las 8 semanas se vendieron USD 514 576 en total: Sierra vende USD 266 792 y Costa USD 247 784. Las barras casi se igualan (51.8 % frente a 48.2 %), aunque Sierra tenía 60 % de los días. El eje Y está en "Ventas (USD)" con separador de miles y arranca en cero, para no exagerar la diferencia de USD 19 008.

### Volumen por sucursal

![Ventas por sucursal](figuras/barras_volumen_sucursal.png)

En dólares, Guayaquil Centro lidera con USD 130 917 y Cuenca cierra con USD 72 471: la primera vende 1.8 veces más que la última con los mismos 56 días. Las dos sucursales de Costa ocupan los dos primeros lugares. Las barras están ordenadas por magnitud para que el ranking se lea de un vistazo, y son horizontales porque los nombres de sucursal son largos y así se leen sin girarlos. El eje X está en "Ventas (USD)" desde cero.

## 5. Pasteles

### Pastel por región

![Proporción de días por región](figuras/pastel_dias_region.png)

Evaluación: con solo 2 categorías el pastel funciona y transmite rápido el mensaje de proporción, "Sierra concentra el 60 % de los 280 días y Costa el 40 %". Aun así, no aporta información nueva frente a las barras. Además hay que aclarar que está en días: si gerencia lo lee como ventas, sobrestima el peso de Sierra, que en dólares tiene solo 51.8 %.

### Pastel por sucursal

![Proporción de ventas por sucursal](figuras/pastel_volumen_sucursal.png)

Diagnóstico: con 5 categorías el ojo tiene que comparar ángulos y áreas, y eso no permite comparar bien. Guayaquil Centro (25.4 % de las ventas), Guayaquil Norte (22.7 %) y Quito Norte (21.1 %) parecen porciones del mismo tamaño, y sin las etiquetas no se sabe cuál es la mayor ni cuál es la segunda. Las porciones tampoco quedan ordenadas por tamaño y hay que ir a la leyenda para identificar cada color. Alternativa: las barras horizontales ordenadas por magnitud de la sección 4, que muestran el ranking y las diferencias en dólares de forma directa.

## 6. Interpretación para gerencia

Costa es la región que más vende por día: USD 2 212 por día registrado frente a USD 1 588 de Sierra (+39 %). No coincide con la región con más días (Sierra, 168 de 280 días) porque esos días reflejan que Sierra tiene 3 sucursales contra 2, no que venda más. En dólares totales las dos regiones casi empatan (51.8 % contra 48.2 % de USD 514 576). Gerencia debería evaluar a las sucursales por venta media diaria y no por días ni por total regional. Para crecer, conviene priorizar Costa. En Sierra hay que revisar Cuenca (USD 1 294/día) y Quito Sur (USD 1 532/día), que están bajo el promedio de la cadena (USD 1 838/día).

## Checklist antes de entregar

- [x] Las tablas cierran en 280 y 1.0.
- [x] Los títulos dicen qué se muestra.
- [x] Los ejes tienen unidades.
- [x] Las barras arrancan en cero.
- [x] Las barras de sucursal están ordenadas y son horizontales.
- [x] El pastel de región tiene una frase de evaluación.
- [x] El pastel de sucursal tiene un diagnóstico.
- [x] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [x] El código corre desde la raíz del repositorio.
- [x] Los gráficos están guardados en `figuras/`.
