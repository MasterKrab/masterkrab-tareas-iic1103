## Introducción

En tu primer día de trabajo como Ingeniero Aeroespacial se te presenta la tecnología de punta en aeronáutica: el radar _ete-search_, destacado por su capacidad de detectar cualquier objeto volador con ondas ultrasónicas musicales. Pese a que no te agrada escuchar las piezas músicales del radar igualmente decides continuar con el trabajo.

![Radar](https://i.postimg.cc/4NC0Fm6X/K-removebg-preview.png)

## Objetivo

Necesitas saber la cantidad máxima de aviones que puede detectar el radar mientras estén dentro de un cono de visión con un arco de **k grados** para poder medir el rendimiento del radar.

El cono de visión del radar naturalmente tiene un comportamiento circular, es decir, que el ángulo de _360°_ es igual a el ángulo de _0°_, por tanto, el rango de visión puede terminar en un ángulo menor al que empezó si pasa por los _360°_.

Debes definir la función `rendimiento(angulos, k)` que retorne un entero indicando la máxima cantidad de aviones que puede detectar para los ángulos enteros ordenados que se entregan.

## Ejemplos

### Ejemplo 1

#### Input

```py
angulos = [10, 40, 350, 355]
k = 30

print(rendimiento(angulos, k))
```

#### Output

```text
3
```

**Explicación:**

Si probamos colocar el cono en cada avión, la mejor opción es iniciar en `350`. Por la naturaleza circular, el rango cubre de 350° a 20°, atrapando a los aviones en `350`, `355` y `10`. La cantidad máxima detectada es **3**.

---

### Ejemplo 2

#### Input

```py
angulos = [0, 100, 200, 300]
k = 45

print(rendimiento(angulos, k))
```

#### Output

```text
1
```

**Explicación:**

La separación mínima entre cualquier par de aviones es de 60° (incluyendo el tramo circular de 300° a 0°). Como el cono solo mide 45°, es imposible abarcar más de un avión a la vez. El rendimiento máximo es **1**.

---

### Ejemplo 3

#### Input

```py
angulos = [15, 20, 25, 30, 80]
k = 15

print(rendimiento(angulos, k))
```

#### Output

```text
4
```

**Explicación:**

Colocando el cono a partir del avión en `15`, el rango de 15° cubre exactamente desde 15° hasta 30°. Esto permite capturar a los aviones en `15`, `20`, `25` y `30`. El máximo posible es **4**.
